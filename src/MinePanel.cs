using System.Collections.Generic;
using HarmonyLib;
using SuperFantasyKingdom;
using SuperFantasyKingdom.Buildings;
using SuperFantasyKingdom.UI;
using TMPro;
using UnityEngine;
using UnityEngine.UI;

namespace MineshaftUpgrades
{
    [HarmonyPatch(typeof(UIOverlayVariable), nameof(UIOverlayVariable.Generate), typeof(Building),
        typeof(List<UIBuildingOverlayElement>), typeof(string))]
    internal static class AppendMineUpgrade
    {
        private static void Prefix(Building building, ref List<UIBuildingOverlayElement> elements)
        {
            if (!(building is BuildingVein mine) || !Mines.CanUse(mine))
                return;

            // Copy the prefab's list so the native track, warnings and descriptions stay intact.
            elements = new List<UIBuildingOverlayElement>(elements);
            elements.Insert(0, new MinePanel());
        }
    }

    internal sealed class MinePanel : UIBuildingOverlayElement
    {
        public override GameObject Draw(Building building)
        {
            var mine = (BuildingVein)building;
            var panel = Object.Instantiate(Resources.Load<GameObject>("UI/OverlayMessage"),
                GetOverlaySelection()).GetComponent<UIOverlayMessage>();

            panel.GetComponent<Image>().enabled = false;
            panel.GetComponent<ContentSizeFitter>().enabled = false;
            panel.GetComponent<VerticalLayoutGroup>().padding = new RectOffset();
            DrawTier(panel, mine);
            return null;
        }

        private static string Benefit(BuildingVein mine, int level)
        {
            int reduction = Tier.TimeReduction(level);
            if (Mines.Kind(mine) != Site.Ooze)
                return reduction == 0 ? "Standard extraction time" : $"{reduction}% less extraction time";

            string ooze = ResourceManager.Instance.GetResourcesTitle(ResourceType.Wheat);
            if (mine.IsUpgraded())
                return reduction == 0 ? "Standard connected production time" :
                    $"Connected cycle {reduction}% shorter";

            int bonus = Tier.Bonus(level);
            return bonus == 0 ? "Standard morning yield" :
                $"Morning {ooze} +{bonus}, storage +{bonus}";
        }

        private static void DrawTier(UIOverlayMessage panel, BuildingVein mine)
        {
            var tier = Mines.State(mine).Tier;
            int quoted = tier.Level;
            string status = $"Level {quoted}/{Tier.MaxLevel}";
            string current = Benefit(mine, quoted);
            var cancel = panel.transform.Find("Buttons/Cancel").GetComponent<Button>();
            panel.SetCancel("", () => OverlayManager.Instance.Cancel());

            if (quoted == Tier.MaxLevel)
            {
                panel.SetMessage($"<color=#FFF0D4>{status} (Max level)\n{current}</color>");
                panel.RemoveAccept();
                GamepadManager.Instance.SetGameObjectToSelect(cancel.gameObject, force: true);
                return;
            }

            int price = Tier.Price(quoted);
            string currency = ResourceManager.Instance.GetResourcesTitle(Mines.Currency);
            bool affordable = tier.CanBuy(quoted, Mines.Spendable());
            string lack = affordable ? "" : $"\nNot enough {currency}";
            panel.SetMessage($"<color=#FFF0D4>{status}\n{current}\n" +
                $"Next  {Benefit(mine, quoted + 1)}\nCost  {price} {currency}{lack}</color>");

            var buy = panel.SetAccept(new ResourceAmount(Mines.Currency, price), () =>
            {
                if (panel == null || !panel.gameObject.activeInHierarchy)
                    return;

                if (Mines.TryPurchase(mine, quoted))
                    OverlayManager.Instance.Confirm();
                else if (Mines.CanUse(mine))
                    DrawTier(panel, mine);
            }, checkCosts: false);

            buy.interactable = affordable;
            buy.transform.Find("Amount").GetComponent<TextMeshProUGUI>().color =
                affordable ? Color.white : Color.red;
            GamepadManager.Instance.SetGameObjectToSelect((affordable ? buy : cancel).gameObject, force: true);
        }
    }
}
