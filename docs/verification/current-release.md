# Current release

Package **MineshaftUpgrades 0.1.8**. Local Thunderstore ZIP verified on 2026-11-29 for Super Fantasy Kingdom **0.8.070** and BepInEx 5.

## Build and package inputs

- Build project and checks. [MineshaftUpgrades.csproj](../../MineshaftUpgrades.csproj) · [Tests](../../tests)
- Package recipe and assets. [package.py](../../package.py) · [Manifest](../../thunderstore/manifest.json) · [Package README](../../thunderstore/README.md) · [Icon](../../thunderstore/icon.png)
- Repository license and approved media. [MIT License](../../LICENSE) · [Sprite sheet](../screenshots/mineshaft-upgrades-final-sprite-sheet.png) · [In-game screenshots](../screenshots/current)

## Release record

- Local ZIP at `dist/final/licensed/MineshaftUpgrades-0.1.8.zip`.
- ZIP SHA-256 `fe8db346439f42fac35b85d54233f9117256a16a941615f8a2e00a1a8a72f06c`.
- Packaged DLL SHA-256 `7fb6f96227f2c50789398b98afafbfc1be94a2b9a5fb5feafe4745ccbbca41a9`.
- The current archive carries the approved icon, the tracked MIT license, and the exact DLL used by the Undead 0.1.8 playtest. The gameplay source is `03c67f092723a50a31dea32f2287946572561aa0` and the approved icon is from `b0bcca7ff2678c60841e92b828d13eb1295b9bb3`.

## Verification

- The local ZIP verifier checked the exact member set, source license and icon bytes, release DLL hash, plugin identity, and package version. The tier fixture and installed-game checks passed for both kingdoms.
- The Human 0.1.7 playtest captured both Mineshafts at all four levels, including the working animations. Comparison against 0.1.8 confirmed identical bodies and signatures across 68 methods and identical bytes for the six Human atlases.
- The Undead 0.1.8 playtest captured the Ooze Pool at all four levels and verified native wheel animation, upgrade prices, cap, morning yield, and saving. Fresh native Continue was exercised in the earlier Human and Undead persistence runs. [Verification history](../verification.md)
