using System;
using System.Collections.Generic;
using System.Runtime.CompilerServices;
using BepInEx;
using HarmonyLib;
using SuperFantasyKingdom;
using SuperFantasyKingdom.Buildings;

namespace MineshaftUpgrades
{
    [BepInPlugin(Id, "Mineshaft Upgrades", "0.1.10")]
    public sealed class Plugin : BaseUnityPlugin
    {
        internal const string Id = "gkj.sfk.mineshaftupgrades";
        private Harmony harmony;

        internal static Plugin Instance { get; private set; }

        private void Awake()
        {
            const string testedGameVersion = "0.8.071";
            var runningGameVersion = UnityEngine.Application.version;
            if (!System.Version.TryParse(runningGameVersion, out var gameVersion) ||
                gameVersion > new System.Version(testedGameVersion))
            {
                Logger.LogWarning($"Super Fantasy Kingdom {runningGameVersion} is untested for this mod. " +
                    $"Last tested on {testedGameVersion}. If you encounter an issue while playing with this mod, report it at https://github.com/GKJ-Super-Fantasy-Kingdom/mineshaft-upgrades/issues");
            }

            try
            {
                MineArt.Load();
                harmony = new Harmony(Id);
                harmony.PatchAll(typeof(Plugin).Assembly);
                Instance = this;
                Logger.LogInfo("Mineshaft Upgrades ready.");
            }
            catch (Exception error)
            {
                harmony?.UnpatchSelf();
                MineArt.Unload();
                Logger.LogError(error);
            }
        }

        internal void Warn(Exception error) => Logger.LogWarning(error);

        private void OnDestroy()
        {
            Instance = null;
            harmony?.UnpatchSelf();
            OozeProduction.Clear();
            MineArt.Unload();
        }
    }

    internal enum Site
    {
        None,
        Stone,
        Gold,
        Ooze
    }

    internal static class Mines
    {
        internal const ResourceType Currency = ResourceType.Board;
        private static readonly ConditionalWeakTable<BuildingVein, MineState> States =
            new ConditionalWeakTable<BuildingVein, MineState>();

        internal static Site Kind(BuildingVein mine)
        {
            if (mine == null || RaceManager.Instance == null || mine.GetBuildingType() != BuildingType.Vein)
                return Site.None;

            string name = mine.name;
            if (name.EndsWith("(Clone)", StringComparison.Ordinal))
                name = name.Substring(0, name.Length - "(Clone)".Length).TrimEnd();

            switch (RaceManager.Instance.GetRace())
            {
                case Races.Human when mine.GetType() == typeof(BuildingVein):
                    if (name == "HumanStoneVein" && mine.GetResource() == ResourceType.Stone)
                        return Site.Stone;
                    if (name == "HumanGoldVein" && mine.GetResource() == ResourceType.Gold)
                        return Site.Gold;
                    break;
                case Races.Undead when mine.GetType() == typeof(BuildingVeinGenerateMorning):
                    if (name == "UndeadSewageVein" && mine.GetResource() == ResourceType.Wheat)
                        return Site.Ooze;
                    break;
            }
            return Site.None;
        }

        internal static MineState State(BuildingVein mine) =>
            States.GetValue(mine, _ => new MineState());

        internal static bool CanUse(BuildingVein mine) =>
            Plugin.Instance != null && mine != null && GameManager.Instance != null &&
            GameManager.Instance.IsGameLoaded() && mine.isActiveAndEnabled &&
            !mine.ShouldRemove() && Kind(mine) != Site.None;

        internal static int Spendable() => GetPaymentPackets(Tier.Price(Tier.MaxLevel - 1), out _).Count;

        internal static bool TryPurchase(BuildingVein mine, int quotedLevel)
        {
            if (!CanUse(mine) || quotedLevel < 1 || quotedLevel >= Tier.MaxLevel ||
                ResourceManager.Instance == null)
                return false;

            var state = State(mine);
            var packets = GetPaymentPackets(Tier.Price(quotedLevel), out var storage);
            if (!state.Tier.TryBuy(quotedLevel, packets.Count, price => Debit(storage, packets, price)))
                return false;

            state.Apply(mine);
            try
            {
                ResourceManager.Instance.ResourceAmountChanged(Currency);
            }
            catch (Exception error)
            {
                Plugin.Instance?.Warn(error);
            }
            return true;
        }

        private static List<ResourcePacket> GetPaymentPackets(int limit, out ResourceStorage storage)
        {
            var packets = new List<ResourcePacket>(limit);
            storage = null;
            if (RaceManager.Instance == null || CityManager.Instance == null)
                return packets;

            var sourceType = RaceManager.Instance.GetBuildingTypeToTakeFrom(Currency);
            if (sourceType == BuildingType.None)
                return packets;

            var source = CityManager.Instance.GetBuilding(sourceType);
            if (source == null)
                return packets;

            storage = source.GetStorage();
            if (storage == null || !storage.ShouldGenerateResourcePackets())
                return packets;

            // Match the native spend order, while preflighting the entire charge.
            var stock = storage.GetAllResourcePackets();
            for (int i = stock.Count - 1; i >= 0 && packets.Count < limit; i--)
            {
                var packet = stock[i];
                if (!packet.IsReserved() && packet.GetResourceType() == Currency && packet.GetAmount() == 1)
                    packets.Add(packet);
            }
            return packets;
        }

        private static bool Debit(ResourceStorage storage, List<ResourcePacket> packets, int price)
        {
            // The native castle's storage removal updates counts and packets without dispatching events.
            // Publish the resource event after the tier is committed, so listeners cannot repeat a charge.
            var removed = new List<ResourcePacket>(price);
            foreach (var packet in packets)
            {
                var taken = storage.TakeResourcePacket(packet.GetIdentifier());
                if (taken == null)
                {
                    foreach (var prior in removed)
                        storage.AddResourcePacket(prior);
                    return false;
                }
                removed.Add(taken);
            }
            return true;
        }
    }

    internal sealed class MineState
    {
        internal Tier Tier { get; } = new Tier();
        private int? nativeOozeCapacity;

        internal void Apply(BuildingVein mine)
        {
            var kind = Mines.Kind(mine);
            if (kind == Site.Ooze)
            {
                var storage = mine.GetStorage();
                if (storage != null)
                {
                    nativeOozeCapacity = nativeOozeCapacity ?? storage.GetStorageSpace(ResourceType.Wheat);
                    storage.SetStorageSpace(ResourceType.Wheat,
                        nativeOozeCapacity.Value + Tier.Level - 1);
                }
            }
            MineArt.Apply(mine, kind, Tier.Level);
        }
    }
}
