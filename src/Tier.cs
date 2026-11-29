using System;
using System.Collections.Generic;

namespace MineshaftUpgrades
{
    internal sealed class Tier
    {
        internal const int MaxLevel = 4;
        private const int QueueMarker = 0x4D535501;
        private static readonly int[] Prices = { 8, 16, 32, 0 };
        private static readonly int[] TimeReductions = { 0, 10, 25, 50 };

        internal int Level { get; private set; } = 1;
        private int lastBonusMorning = -1;

        internal static int Price(int level) => Prices[level - 1];
        internal static int Bonus(int level) => level - 1;
        internal static int TimeReduction(int level) => TimeReductions[level - 1];
        internal static float DurationFactor(int level) => (100 - TimeReduction(level)) / 100f;

        internal bool CanBuy(int quotedLevel, int spendable) =>
            quotedLevel == Level && Level < MaxLevel && spendable >= Price(Level);

        internal bool TryBuy(int quotedLevel, int spendable, Func<int, bool> debit)
        {
            if (!CanBuy(quotedLevel, spendable) || !debit(Price(Level)))
                return false;

            Level++;
            return true;
        }

        internal int ClaimMorningBonus(int day, int space)
        {
            if (day <= lastBonusMorning || Level == 1)
                return 0;

            lastBonusMorning = day;
            return Math.Max(0, Math.Min(Bonus(Level), space));
        }

        internal List<int> Save() => Level == 1 ? null :
            new List<int> { QueueMarker, Level, lastBonusMorning };

        internal void Restore(List<int> queue)
        {
            bool valid = queue != null && queue.Count == 3 && queue[0] == QueueMarker &&
                queue[1] >= 2 && queue[1] <= MaxLevel && queue[2] >= -1;
            Level = valid ? queue[1] : 1;
            lastBonusMorning = valid ? queue[2] : -1;
        }
    }
}
