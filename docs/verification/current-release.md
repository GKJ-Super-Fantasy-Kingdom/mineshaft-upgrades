# Current release

- Status — Published on Thunderstore and verified without signing in.
- Package — `MineshaftUpgrades 0.1.9`
- Game — Super Fantasy Kingdom `0.8.070`
- ZIP filename — `MineshaftUpgrades-0.1.9.zip`
- ZIP SHA-256 — `7a5c33e1e223a2f8c23526602e4fee271e3079e82895fc26a3fd369b05c3e851`
- DLL SHA-256 — `79067f942848c338132100a40b04bdefa35e4cf141aa15ecf98b939ba75b3da6`
- Verified on — 2026-11-29
- Release revision — [v0.1.9](https://github.com/GKJ-Super-Fantasy-Kingdom/mineshaft-upgrades/tree/v0.1.9) at `67a3787fb86a8765e0c135d45c47a1f8bf5d15c6`
- Public listing — [Thunderstore · Super Fantasy Kingdom · Mods](https://thunderstore.io/c/super-fantasy-kingdom/p/GKJ/MineshaftUpgrades/)

## Build and package inputs

- Build project and checks. [MineshaftUpgrades.csproj](../../MineshaftUpgrades.csproj) · [Tests](../../tests)
- Package recipe and assets. [package.py](../../package.py) · [Manifest](../../thunderstore/manifest.json) · [Package README](../../thunderstore/README.md) · [Icon](../../thunderstore/icon.png)
- Repository license and approved media. [MIT License](../../LICENSE) · [Sprite sheet](../screenshots/mineshaft-upgrades-final-sprite-sheet.png) · [In-game screenshots](../screenshots/current)
- Gameplay source at `5f8fa52209643a6f4799d0e0e9e7b0699931e525`. The approved slate-and-gold icon is from `b0bcca7ff2678c60841e92b828d13eb1295b9bb3`. The submitted ZIP is under `dist/final/publication/`. [GitHub repository](https://github.com/GKJ-Super-Fantasy-Kingdom/mineshaft-upgrades)

## Public verification

- Thunderstore exposes 0.1.9 as the active latest version under GKJ in the Super Fantasy Kingdom Mods category. The listing links to the source repository, and the GitHub About link points back to the listing.
- The public ZIP matches the submitted ZIP byte for byte. It contains the verified DLL, root MIT license, and approved logo. The public icon also matches the packaged icon byte for byte. [Public ZIP](https://thunderstore.io/package/download/GKJ/MineshaftUpgrades/0.1.9/) · [Public icon](https://ccdn.thunderstore.io/live/repository/icons/GKJ-MineshaftUpgrades-0.1.9.png)
- The public Details page displays both approved preview images and links to all three level 4 upgrade panels. All five image destinations resolve without signing in and match the approved files at the release tag.

## Local and in-game verification

- The Release build and local ZIP verification passed. The verifier checked the exact member set, tracked MIT license and icon bytes, Release DLL hash, plugin identity, and package version.
- Test - Mods uses the exact DLL in the published ZIP. Its original local ZIP is identified by SHA-256 `ba0a2ff6131a8c58575f0c98e5afb319aae6085fc8648968da66da8a5a50cf83`. The published ZIP adds the GitHub URL to the manifest and public screenshot links to the player guide.
- The tier fixture verified all four timed levels, unconnected Ooze bonuses, upgrade costs, and save queue replay. Checks against the installed game passed for both kingdoms. The Release DLL uses the same tier schedule for Human extraction, connected Undead production, and the upgrade panel.
- Two isolated live runs on 0.8.070 loaded all 21 plugin DLLs from the exact Test - Mods profile, including the verified 0.1.9 DLL. The probe bought each tier through the live panel with a virtual controller and read the native extraction and production timers. For Undead, it made the native Ooze Pool connection before measuring level 1.
- Both runs passed all three reductions and checked the current and next benefits in the panel. The disposable players logged native cursor errors during shutdown after the final assertions.
- The current level 4 panel captures show the verified 0.1.9 balance. [Stone](../screenshots/current/human-stone-upgrade-panel.png) · [Gold](../screenshots/current/human-gold-upgrade-panel.png) · [Connected Ooze Pool](../screenshots/current/undead-connected-ooze-upgrade-panel.png)
- The world previews and sprite sheet document the art from the earlier Human 0.1.7 and Undead 0.1.8 captures. [Verification history](../verification.md)

| Native timer | Level 1 | Level 2 | Level 3 | Level 4 |
| --- | ---: | ---: | ---: | ---: |
| Human Stone Mineshaft | 14 s | 12.6 s | 10.5 s | 7 s |
| Human Gold Mineshaft | 20 s | 18 s | 15 s | 10 s |
| Connected Undead Sewage | 19 s | 17.1 s | 14.25 s | 9.5 s |
