# Current release

- Status — Local package verified.
- Package — `MineshaftUpgrades 0.1.9`
- Game — Super Fantasy Kingdom `0.8.070`
- ZIP filename — `MineshaftUpgrades-0.1.9.zip`
- ZIP SHA-256 — `ba0a2ff6131a8c58575f0c98e5afb319aae6085fc8648968da66da8a5a50cf83`
- DLL SHA-256 — `79067f942848c338132100a40b04bdefa35e4cf141aa15ecf98b939ba75b3da6`
- Verified on — 2026-11-29

## Build and package inputs

- Build project and checks. [MineshaftUpgrades.csproj](../../MineshaftUpgrades.csproj) · [Tests](../../tests)
- Package recipe and assets. [package.py](../../package.py) · [Manifest](../../thunderstore/manifest.json) · [Package README](../../thunderstore/README.md) · [Icon](../../thunderstore/icon.png)
- Repository license and approved media. [MIT License](../../LICENSE) · [Sprite sheet](../screenshots/mineshaft-upgrades-final-sprite-sheet.png) · [In-game screenshots](../screenshots/current)

- Build based on `00851a6` with the 0.1.9 tier schedule and version updates. The local ZIP is under `dist/final/timed-benefits/`.

## Verification

- The Release build and local ZIP verification passed. The verifier checked the exact member set, tracked MIT license and icon bytes, Release DLL hash, plugin identity, and package version.
- The tier fixture verified all four timed levels, unconnected Ooze bonuses, upgrade costs, and save queue replay. Checks against the installed game passed for both kingdoms. The Release DLL uses the same tier schedule for Human extraction, connected Undead production, and the upgrade panel.
- Two isolated live runs on 0.8.070 loaded all 21 plugin DLLs from the exact Test - Mods profile, including the verified 0.1.9 DLL. The probe bought each tier through the live panel with a virtual controller and read the native extraction and production timers. For Undead, it made the native Ooze Pool connection before measuring level 1.
- Both runs passed all three reductions and checked the current and next benefits in the panel. The disposable players logged native cursor errors during shutdown after the final assertions.
- The repository screenshots document the art from the earlier Human 0.1.7 and Undead 0.1.8 runs. [Verification history](../verification.md)

| Native timer | Level 1 | Level 2 | Level 3 | Level 4 |
| --- | ---: | ---: | ---: | ---: |
| Human Stone Mineshaft | 14 s | 12.6 s | 10.5 s | 7 s |
| Human Gold Mineshaft | 20 s | 18 s | 15 s | 10 s |
| Connected Undead Sewage | 19 s | 17.1 s | 14.25 s | 9.5 s |
