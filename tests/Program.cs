using System;
using System.Collections.Generic;
using System.Text.Json;
using MineshaftUpgrades;

static void Check(bool value, string scenario)
{
    if (!value)
        throw new InvalidOperationException(scenario);
}

var timedBenefits = new[] { (0, 1f), (10, 0.9f), (25, 0.75f), (50, 0.5f) };
for (int level = 1; level <= Tier.MaxLevel; level++)
{
    var (percent, factor) = timedBenefits[level - 1];
    Check(Tier.TimeReduction(level) == percent &&
        Math.Abs(Tier.DurationFactor(level) - factor) < 0.0001f, $"Level {level} timed benefit");
    Check(Tier.Bonus(level) == level - 1, $"Level {level} Ooze yield and storage bonus");
}
Console.WriteLine("PASS: timed benefits at all four levels and the unconnected Ooze bonuses.");

foreach (string currency in new[] { "Boards", "Block" })
{
    var tier = new Tier();
    var other = new Tier();
    tier.Restore(new List<int>());
    Check(tier.Level == 1 && tier.Save() == null, "Legacy queue starts at level 1");
    int wallet = 56;
    int payments = 0;
    bool Debit(int price)
    {
        payments++;
        wallet -= price;
        return true;
    }

    Check(!tier.TryBuy(1, 7, Debit) && wallet == 56, "Insufficient funds do not spend");
    Check(!tier.TryBuy(2, 56, Debit) && wallet == 56, "Skipped level does not spend");
    Check(!tier.TryBuy(1, 56, _ => false) && tier.Level == 1, "Failed debit leaves tier intact");

    foreach (int price in new[] { 8, 16, 32 })
    {
        int quoted = tier.Level;
        int before = wallet;
        Check(Tier.Price(quoted) == price, "Separately quoted price");
        Check(tier.TryBuy(quoted, wallet, Debit), "Affordable purchase");
        Check(tier.Level == quoted + 1 && wallet == before - price, "One tier and one debit");
        Check(!tier.TryBuy(quoted, wallet, Debit), "Stale duplicate rejected");
        Check(!tier.TryBuy(tier.Level, price - 1, Debit) || tier.Level == 4,
            "No purchase using previous tier funds");
    }

    Check(wallet == 0 && payments == 3 && tier.Level == 4, "Paid 8 + 16 + 32 exactly once");
    Check(!tier.TryBuy(4, int.MaxValue, Debit), "Cap cannot be bypassed with funds");
    Check(other.Level == 1 && other.Save() == null, "Independent site");
    Check(tier.ClaimMorningBonus(9, 2) == 2, "Morning award respects free space");
    Check(tier.ClaimMorningBonus(9, 6) == 0, "Repeated morning awards nothing");

    string json = JsonSerializer.Serialize(tier.Save());
    var record = JsonSerializer.Deserialize<List<int>>(json);
    other.Restore(record);
    other.Restore(record);
    Check(other.Level == 4 && other.ClaimMorningBonus(9, 6) == 0, "Replayed queue restores once");
    Check(other.ClaimMorningBonus(10, 6) == 3, "Next morning awards max bonus");
    Check(other.ClaimMorningBonus(11, 0) == 0 && other.ClaimMorningBonus(11, 6) == 0,
        "A full morning cannot grant on retry");
    record[1] = 5;
    other.Restore(record);
    Check(other.Level == 1 && other.ClaimMorningBonus(10, 6) == 0, "Invalid record resets safely");
    other.Restore(new List<int> { 0x52435501, 3 });
    Check(other.Level == 1, "Resource Camp Upgrades tag stays independent");
    Console.WriteLine($"PASS: {currency} tier prices, short funds, duplicate clicks, cap, and queue replay.");
}
