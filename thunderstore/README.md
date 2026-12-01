# Mineshaft Upgrades

Improve Human Mineshafts and Undead Ooze Pools through three paid tiers.

## Features

- Buy three sequential upgrades for Human Stone and Gold Mineshafts and the Undead Ooze Pool. Each site starts at level 1.
- Level 1 uses the original game art. Human Mineshafts progress from a textured timber yard to a stepped-roof hoist house and a roofed pithead with ore sorting bins. Small stone or gold-bearing outcrops frame each paid tier. The Ooze Pool progresses from a lined basin with basic collection gear to a pumped basin and a filtration works around the native wheel.
- Working Human Mineshafts have a swinging lantern at level 2, a moving ore hoist at level 3, and a moving guide inside the portal at level 4.
- Paid levels are stored in the native kingdom checkpoint and load when you Continue. An older save starts at level 1.

| Level | Cost in Boards or Block | Human Mineshaft | Undead Ooze Pool before connection | Connected Undead Sewage |
| --- | ---: | --- | --- | --- |
| 1 | — | Standard extraction time | Standard morning yield and storage | Standard production time |
| 2 | 8 | 10% less extraction time | Up to 1 extra Ooze each morning and 1 extra storage | 10% less production time |
| 3 | 16 | 25% less extraction time | Up to 2 extra Ooze each morning and 2 extra storage | 25% less production time |
| 4 | 32 | 50% less extraction time | Up to 3 extra Ooze each morning and 3 extra storage | 50% less production time |

## How to Use

1. Build the native Mineshaft or Ooze Pool at its usual site.
2. Click the building or select it with the controller. The building panel shows the current level, the next benefit and the price. Humans spend Boards. Undead spend the resource labeled Block.
3. Confirm one upgrade at a time. The panel disables the purchase while the castle lacks enough spendable material and shows Max level at level 4.

## Screenshots

![Human Mineshaft upgrade panel at 1.5× showing the eight-Board price](https://raw.githubusercontent.com/GKJ-Super-Fantasy-Kingdom/mineshaft-upgrades/2bc9285790d6b31bec6b97bc7b1f2e638c08990f/docs/screenshots/mineshaft-upgrade-panel-1p5x.png)

**Site designs, levels 1–4**

![The Stone Mineshaft, Gold Mineshaft, and Ooze Pool at levels 1 through 4](https://raw.githubusercontent.com/GKJ-Super-Fantasy-Kingdom/mineshaft-upgrades/v0.1.9/docs/screenshots/mineshaft-upgrades-final-sprite-sheet.png)

**Level 3 in-game**

![The Stone and Gold hoists and the Ooze Pool pump in-game at level 3](https://raw.githubusercontent.com/GKJ-Super-Fantasy-Kingdom/mineshaft-upgrades/v0.1.9/docs/screenshots/current/level-3-sites.png)

**Level 4 upgrade panels**

[Stone Mineshaft](https://raw.githubusercontent.com/GKJ-Super-Fantasy-Kingdom/mineshaft-upgrades/v0.1.9/docs/screenshots/current/human-stone-upgrade-panel.png) · [Gold Mineshaft](https://raw.githubusercontent.com/GKJ-Super-Fantasy-Kingdom/mineshaft-upgrades/v0.1.9/docs/screenshots/current/human-gold-upgrade-panel.png) · [Connected Ooze Pool](https://raw.githubusercontent.com/GKJ-Super-Fantasy-Kingdom/mineshaft-upgrades/v0.1.9/docs/screenshots/current/undead-connected-ooze-upgrade-panel.png)

## Compatibility

Each Human work cycle uses the native cargo and transport route. The track action keeps its existing price and function. An unconnected Ooze Pool's bonus is limited by free storage. When pools share a connected Sewage, its speed bonus uses the highest connected pool level.

[Resource Camp Upgrades](https://thunderstore.io/c/super-fantasy-kingdom/p/GKJ/ResourceCampUpgrades/) manages separate world camps. Mineshaft Upgrades applies to constructed veins and connected Sewage production.

This package targets Super Fantasy Kingdom **0.8.070 and 0.8.071** on Steam.

## Installation

1. Choose **Install with App** on this listing and select your Super Fantasy Kingdom profile.
2. Keep **BepInExPack** and **HideManagerGameObject_Config** enabled. Your mod manager installs them as dependencies.
3. Start the game with **Modded**, load your kingdom, and open a constructed Mineshaft or Ooze Pool.
