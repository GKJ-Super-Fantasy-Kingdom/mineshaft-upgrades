using System.Collections.Generic;
using HarmonyLib;
using SuperFantasyKingdom;
using SuperFantasyKingdom.Buildings;

namespace MineshaftUpgrades
{
    // Uses the otherwise empty queue on the verified vein prefabs. The native upgrade slot
    // still owns track state. The queue travels inside the native checksum and backup.
    [HarmonyPatch(typeof(BuildingCity), nameof(BuildingCity.GetQueue), new System.Type[] { })]
    internal static class SaveMineTier
    {
        private static void Postfix(BuildingCity __instance, ref List<int> __result)
        {
            if (__result == null && __instance is BuildingVein mine && Mines.Kind(mine) != Site.None)
                __result = Mines.State(mine).Tier.Save();
        }
    }

    [HarmonyPatch(typeof(BuildingResource), nameof(BuildingResource.SetQueue), typeof(List<int>))]
    internal static class RestoreMineTier
    {
        private static void Postfix(BuildingResource __instance, List<int> queue)
        {
            if (!(__instance is BuildingVein mine) || Mines.Kind(mine) == Site.None)
                return;

            var state = Mines.State(mine);
            state.Tier.Restore(queue);
            state.Apply(mine);
        }
    }

    [HarmonyPatch(typeof(BuildingVein), nameof(BuildingVein.GetWorkTimeMultiplier), new System.Type[] { })]
    internal static class MineWorkDuration
    {
        private static void Postfix(BuildingVein __instance, ref float __result)
        {
            var kind = Mines.Kind(__instance);
            if (kind == Site.Stone || kind == Site.Gold)
                __result *= Tier.DurationFactor(Mines.State(__instance).Tier.Level);
        }
    }

    [HarmonyPatch(typeof(BuildingVeinGenerateMorning), "OnMorningStart", typeof(int))]
    internal static class OozeProduction
    {
        private static readonly Dictionary<BuildingVeinGenerateMorning, BuildingCity> Links =
            new Dictionary<BuildingVeinGenerateMorning, BuildingCity>();

        private static void Postfix(BuildingVeinGenerateMorning __instance, int obj)
        {
            if (Mines.Kind(__instance) != Site.Ooze || __instance.IsUpgraded())
                return;

            var storage = __instance.GetStorage();
            var tier = Mines.State(__instance).Tier;
            int available = storage.SpaceForResource(ResourceType.Wheat, real: false);
            int count = tier.ClaimMorningBonus(obj, available);
            for (int i = 0; i < count; i++)
            {
                var packet = __instance.GenerateResource(ResourceType.Wheat, __instance.transform.position, 1);
                if (packet != null)
                    JobManager.Instance.RegisterCarryJob(__instance, packet);
            }
        }

        internal static void Remember(BuildingVeinGenerateMorning pool, BuildingCity target)
        {
            if (target != null && Mines.Kind(pool) == Site.Ooze && target is BuildingGeneratingg &&
                target.GetBuildingType() == BuildingType.Mine && target.GetResource() == ResourceType.Wheat)
                Links[pool] = target;
        }

        internal static void Forget(BuildingVeinGenerateMorning pool) => Links.Remove(pool);
        internal static void Clear() => Links.Clear();

        internal static int LinkedLevel(BuildingGeneratingg target)
        {
            int best = 1;
            foreach (var link in Links)
            {
                var pool = link.Key;
                if (link.Value == target && pool != null && pool.isActiveAndEnabled &&
                    pool.IsUpgraded() && !pool.ShouldRemove())
                    best = System.Math.Max(best, Mines.State(pool).Tier.Level);
            }
            return best;
        }
    }

    [HarmonyPatch(typeof(BuildingVeinGenerateMorning), nameof(BuildingVeinGenerateMorning.Upgrade),
        typeof(int), typeof(bool))]
    internal static class LinkOozePool
    {
        private static void Postfix(BuildingVeinGenerateMorning __instance, BuildingCity ___m_Target) =>
            OozeProduction.Remember(__instance, ___m_Target);
    }

    [HarmonyPatch(typeof(BuildingVeinGenerateMorning), "OnDestroy", new System.Type[] { })]
    internal static class UnlinkOozePool
    {
        private static void Postfix(BuildingVeinGenerateMorning __instance) =>
            OozeProduction.Forget(__instance);
    }

    [HarmonyPatch(typeof(BuildingGeneratingg), nameof(BuildingGeneratingg.GetGenerationDuration),
        new System.Type[] { })]
    internal static class ConnectedOozeDuration
    {
        private static void Postfix(BuildingGeneratingg __instance, ref float __result)
        {
            if (__instance.GetBuildingType() == BuildingType.Mine &&
                __instance.GetResource() == ResourceType.Wheat)
                __result *= Tier.DurationFactor(OozeProduction.LinkedLevel(__instance));
        }
    }
}
