# Native verification

The 0.8.070 playtests used game assembly SHA-256 `B17E8A5530632393B24F582350366ED55475F34FFB197B0B394EA179480354C5`. The plugin logs a BepInEx warning on newer game versions and attempts its native bindings.

## Bindings

- Human `StoneVeinBuilder` and `GoldVeinBuilder` build `HumanStoneVein` and `HumanGoldVein`. The native `JobVein` and building progress timer both use the vein's work-time multiplier. The mod scales that multiplier. Workers, rails and cargo use the original game paths.
- The Undead layout registers `SludgePitVeinBuilder`, which builds `UndeadSewageVein`, displayed as Ooze pool. It generates Ooze in its morning callback until a native connection is built. The mod adds a capacity-bounded bonus to the unconnected callback, with one bonus per pool per day. Connected pools contribute their highest paid tier to the actual Sewage target's duration.
- Both kingdoms use `ResourceType.Board = 3`. The Human scene binds the Boards asset, and the Undead scene binds the StoneBlock asset, localized as Block in English. Their native payment source is the castle. Each of the three native castle improvements doubles the stock limit. Boards start at 4 and reach 32. Block starts at 5 and reaches 40. The purchase preflights available, unreserved packets before taking the entire price.
- The constructed sites have the native `UIBuildingOverlayVein` click and controller route. The mod adds one element to a copy of its variable overlay list. Resource Camp Upgrades uses `BuildingResourceWorld` for its camps, so its site detection, shipment, and queue marker are separate.
- `GameDataManager.SaveBuildings` collects tiers through the otherwise empty native building queue. The kingdom and tavern writers include it in the checksum and backup. On title Continue the game reconstructs the site, its native track state and its stored resources, then calls `BuildingResource.SetQueue` to restore the paid tier. A missing or unknown tag starts at level 1.

## Checks

~~~powershell
dotnet build MineshaftUpgrades.csproj -c Release
dotnet run --project tests/TierChecks.csproj -c Release
pwsh -NoProfile -File tests/Test-NativeBindings.ps1
python tests/check_native_assets.py
python package.py
~~~

The native asset check uses UnityPy and reads the installed scene, prefab, and English localization data. The tier fixture runs without game dependencies. Pillow regenerates the original sprite atlases with `python art/draw_sprites.py`.

## 0.1.0 Private Human QA

The purchase test used a byte-verified copy of progressed Human profile slot 2, saved on day 34. The base game moved its calendar to day 4 on load. Both native Mineshafts and the existing rail routes were present. The test used a virtual mouse for the 8-Board purchase and a virtual controller for 16 and 32. It checked insufficient funds, the cap, the other Mineshaft's independent level, the native extraction multiplier, and the original renderer with each tier's attachments.

The purchase run wrote the tier into the native checkpoint. A fresh private player then loaded the exact purchased checkpoint through title Continue and the tavern. It verified the same loaded run, the saved material balance, level 4, the native sprite beneath the final attachments, and the revised production label in the building panel. Comparing the purchase and final build IL found changes only in the benefit wording. The embedded sprite bytes matched.

## 0.1.0 Private Undead QA

The final package was tested on a copied day 20 Undead run. The probe built the Ooze Pool through the native repair callback, dismissed its tutorial and advanced the castle's native storage milestones on the disposable copy. The virtual controller opened the pool and bought each upgrade for 8, 16 and 32 Block. The run verified insufficient funds, the cap, and the unchanged native sprite beneath each tier's attachments.

The pool's native morning method produced one base unit and three extra Ooze at level 4. A second invocation for that day added only the base unit. A native kingdom Save wrote the paid tier. A fresh title Continue on the same checkpoint restored level 4, the stored material balance, capacity and attachments.

## Coverage

The linked Sewage duration hook and target binding were checked against the installed assembly. The two private purchase runs exercised the Human rail setup and the unconnected Undead pool. Controller assertions used in-process virtual devices. The final archive was checked against the exact Release DLL and the native Save and Continue receipts.

## 0.1.1 Sprite Update

Level 1 uses the native renderer and animation. Level 2 uses wider braces with distinct edges. Level 3 adds a raised hoist above the Human shaft or a tall valve pipe to the right of the Ooze Pool. Level 4 broadens the silhouette with a canopy or basin rim and adds twin work lights.

The two builds have identical method signatures and IL. The same nine embedded atlas names cover the paid tiers. Each contains revised sprite frames, with the game drawing the original building beneath the attachments.

Private 0.8.070 runs captured levels 1 through 4 at the Human Stone Mineshaft, Human Gold Mineshaft and Undead Ooze Pool. The recorded native sprite stayed present on all three sites. The first attachment appeared after the first purchase. The runs loaded the verified local 0.1.1 package DLL.

## 0.1.2 Angled Sprite Update

Light upper faces recede toward the back of each site, with darker front faces below them. Level 2 has low braces with capped feet. Level 3 has an open hoist frame at the Human shafts and a side pump with an oval top at the Ooze Pool. Level 4 adds a roof plane and eave to the Human shafts and a wide raised lip to the Ooze Pool. Twin work lights frame each level 4 site.

Binary comparison verified identical method signatures and IL between 0.1.1 and 0.1.2. All nine paid-tier atlas names remain the same and their sprite bytes were revised. The preview composes those atlases over the installed game sprites and uses the native sprite alone for level 1.

Private 0.8.070 runs loaded the exact 0.1.2 DLL and captured all four levels at both Human Mineshafts and the Undead Ooze Pool. The native sprites were present at each level. All three sites acquired their first attachment with the level 2 upgrade.

## 0.1.3 Human Foreground

The six Human attachment atlases place the art at the header or above it. The two frames in each atlas are transparent from row 13 down. Compositing the art against the installed Human sprites verified that every native pixel in that region stays identical across all four levels. The protected region includes the entrance, foreground rocks, and gold.

The three paid silhouettes are a braced horizontal header, a compact hoist above the header, and a broad sloped canopy with lights set into the eave. Binary comparison verified identical method IL and Ooze atlas bytes between 0.1.2 and 0.1.3.

The private Human run on 0.8.070 loaded the exact local 0.1.3 package DLL and captured levels 1 through 4 at both shafts. It observed the native renderer at every level and the first attachment at level 2.

## 0.1.4 Worksite Designs

Level 1 draws the native sprite. Each paid tier draws its own full 32-pixel worksite on the same renderer. The renderer keeps its world placement, material, tint and sorting. The appearance controller tracks native sprite changes and can restore the most recent native frame when the paid appearance is cleared. The Ooze Pool wheel uses its separate native renderer.

The Human tiers progress from a timber portal with a crate and barrel to a masonry hoist house with an ore cart, then a roofed pithead with an iron-lined portal, broad piers, sorting bins and a tool cabinet. Wide upper surfaces and a shallow loading apron establish the angled view. A transparent gap separates the side stations from the door structure. The world tracks remain a separate native upgrade feature. The Undead tiers progress from a lined basin with a tray and pail to a pumped basin with a valve and canister, then a broad filtration platform with paired housings and a drain grate.

The private 0.8.070 runs loaded the final 0.1.4 DLL and captured levels 1 through 4 at the Stone Mineshaft, Gold Mineshaft and Ooze Pool. At level 4 the probe restored the native sprite and reapplied the paid appearance on each site. The Undead run verified that the wheel retained its own native renderer at every tier.

The import ZIP contains the same DLL bytes as those runs. The final packaging pass restored the existing package icon.

## 0.1.5 Human Roof and Outcrops

Level 2 uses several wood tones to show grain and plank seams. Level 3 has a stepped roof over the stone portal, with the brass hoist beneath its eave. Level 4 has a low metal canopy with a straight rear edge, visible top panels and recessed lights. Small deposits sit beside the pillars at all three paid tiers. The Gold Mineshaft has a bright ore fleck on the left and a muted vein on the right.

The sprite check verified transparent gaps between both deposits and the shaft, and between the deposits and the lower props. It also checked the low level 4 canopy and visible ore on the Gold frames. Hard ink stays on the silhouette, with a softer seam color for fully enclosed pixels. Binary comparison found identical method IL and Ooze textures, with six revised Human atlases.

The private Human run on 0.8.070 loaded the verified 0.1.5 package DLL and captured all four levels at both shafts. It observed the native level 1 sprites and all six revised paid designs.

## 0.1.6 Ooze Pool Perspective

The paid Ooze sprites reserve hard ink for the exposed contour and use softer seams across the interior. A lighter rim shows the top plane above a darker front wall. The open pail, oval pump lid, and vented filter tops follow that projection. Level 1 uses the native basin sprite and wheel.

The private visual check found that the terrain tinted the paid basin at the native draw order. The game resets the basin order on hover. The paid appearance reapplies its offsets at draw time, raising the basin and its separately rendered wheel one order. Clearing that appearance restores the native orders.

The private Undead run loaded the final DLL and captured levels 1 through 4. It observed the native sprite and native basin and wheel orders at level 1, then confirmed the raised order and native wheel at each paid tier. Reset and reapply restored the native appearance and then the paid one. The world captures show the stone and metal surfaces above the terrain tint.

## 0.1.7 Human Work Animations

The paid Stone and Gold tiers use the native shaft and Quarry ink color and stronger material ramps. Pixel checks confirmed that all six atlases kept their previous silhouette and that their moving pixels stayed inside the entrance and hoist area. The level 3 ore bucket travels four sprite pixels. The three Ooze atlases and package icon match their previous bytes.

Both shafts follow the native BuildingAnimator work state. In the private 0.8.070 capture, all six paid designs cycled through eight sprite frames at normal game speed. Gold was already working. The probe started the native animator on idle Stone and confirmed each tier returned to its rest pose after it stopped. The run also verified the native level 1 sprites, three prices, insufficient funds, cap, and a native save.

The recording used the final local 0.1.7 ZIP with SHA-256 f26034fb7fe8fac9f68a2dae2313379140a8ad86cb6e46d4656f72111a81bf9e.

## 0.1.8 Ooze Pool Contrast

The three paid Ooze atlases use the constructed Sludge Pit outline color and liquid greens, with stone and metal shades from the Undead Sewers. Pixel checks confirmed that both frames for each tier kept their original transparency and silhouettes. The six Human atlases and package icon match their previous bytes.

The Day 20 Undead run on 0.8.070 captured the native Sludge Pit at level 1 and the revised art at levels 2–4. At normal game speed, the wheel cycled through twelve native sprites at each level without a probe start. The run also verified the upgrade prices, affordability, cap, native morning yield, and save.

The recording used the final local 0.1.8 ZIP with SHA-256 5d590bd2e59c15ce8fdca3106833bb054be7897d8383fa9cefbf867b6b7d84e7.
