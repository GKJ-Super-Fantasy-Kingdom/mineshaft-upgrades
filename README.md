# Mineshaft Upgrades

Improve Human Mineshafts and Undead Ooze Pools through three paid tiers.

## Installation

Import the ZIP as a local mod with your Thunderstore-compatible mod manager and enable it in your Super Fantasy Kingdom profile. This package targets game builds 0.8.070 and 0.8.071 and requires BepInEx 5.

## Features

- Buy three sequential upgrades for Human Stone and Gold Mineshafts and the Undead Ooze Pool. Each site starts at level 1.
- Level 1 uses the original game art. Human Mineshafts progress from a textured timber yard to a stepped-roof hoist house and a roofed pithead with ore sorting bins. Small stone or gold-bearing outcrops frame each paid tier. The Ooze Pool progresses from a lined basin with basic collection gear to a pumped basin and a filtration works around the native wheel.
- Working Human Mineshafts animate at each paid tier. Level 2 has a swinging lantern, level 3 raises and lowers an ore bucket, and level 4 has a moving guide inside the portal.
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

## Compatibility

This release was checked in the combined Human and Undead lineup on Super Fantasy Kingdom **0.8.071** (Steam build 27039786).

Each Human work cycle uses the native cargo and transport route. The track action keeps its existing price and function. An unconnected Ooze Pool's bonus is limited by free storage. When pools share a connected Sewage, its speed bonus uses the highest connected pool level.

Resource Camp Upgrades manages separate world camps. Mineshaft Upgrades applies to the constructed veins and the Sewage production duration associated with a connected Ooze Pool.

This local package targets 0.8.070 and 0.8.071.

## Screenshots

![Stone Mineshaft, Gold Mineshaft, and Ooze Pool designs at levels 1 through 4](docs/screenshots/mineshaft-upgrades-final-sprite-sheet.png)

[Level 3 sites in-game](docs/screenshots/current/level-3-sites.png) · [Level 4 Stone Mineshaft](docs/screenshots/current/human-stone-mineshaft-level-4.png) · [Level 4 Gold Mineshaft](docs/screenshots/current/human-gold-mineshaft-level-4.png) · [Level 4 Ooze Pool](docs/screenshots/current/undead-ooze-pool-level-4.png)

The 0.1.9 upgrade panels show the 50% time reduction at level 4. [Stone extraction](docs/screenshots/current/human-stone-upgrade-panel.png) · [Gold extraction](docs/screenshots/current/human-gold-upgrade-panel.png) · [Connected Sewage production](docs/screenshots/current/undead-connected-ooze-upgrade-panel.png)

![Human Mineshaft upgrade panel at 1.5× showing the first upgrade and its eight-Board cost.](docs/screenshots/mineshaft-upgrade-panel-1p5x.png)

Human at 1.5× on game build 0.8.071. The first tier costs eight Boards, and the panel shows when the upgrade is unaffordable.

## Development

See [Verification](docs/verification.md) for the native hooks and tests, and [Current release](docs/verification/current-release.md) for the verified package and evidence. The original sprite atlases and their drawing script are in [art](art). The mod embeds the sprite atlases into its DLL.

## Contributing

Follow the [build and contribution guide](CONTRIBUTING.md) to work with the installed game and BepInEx profile.

## License and Credits

The [MIT License](LICENSE) covers the mod code. The paid-tier sprites and logo frame were drawn for Mineshaft Upgrades. The logo pairs the native Gold Mineshaft sprite and upgrade arrow with an original ImageGen quarry backdrop. Native sprites and in-game imagery belong to their respective rights holders.
