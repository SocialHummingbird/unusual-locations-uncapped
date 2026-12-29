# Unusual Locations Uncapped · Four locations in r2.8

These 14 approved designs are in the [r2.8 gallery](../../workshop/r2.8/preview.html). Rebuilding the review below creates `dist-preview/vanilla-pilot/review.html`. This local page places the new image between the two vanilla originals attached to its final request. Open a centre image for its master or a side image for the reference. **Compare r2.7** switches the centre column between the two exports. **In game** shows the campaign captures and battle deployments.

| Site | New work | Point to judge at game size |
| --- | --- | --- |
| 01 · The False Beacon | Discovery and icon | Can you see the unlit basket across the water and the line of rocks leading to the fire? |
| 34 · A Stranded Steam Tank | Discovery, icon and the Last Tram to Nuln | The pony nearly touches the muzzle. On the card, the two guns have to clear the left edge and the rank chevrons. |
| 60 · The Storyteller and the Daemon | Discovery, icon, Judy and Luna | The faces and tankards read clearly. The figures have crisper outlines than the vanilla tavern scenes. The pincer is easy to miss at 74 pixels. |
| 68 · The Altar of the Unslain Goat | Discovery, icon, the Goat, the Witnesses and a 2D portrait | The brass rim, steel helmet and red plume follow the battle model. The painted fur on the portrait is smoother than the two vanilla portholes. Check the horn clearance on the circular crop. |

The [request ledger](requests.json) records 30 built-in image generation calls, including 16 superseded versions. Each used the mod image or latest study, then two individual game PNGs. Some also used a selected character drawing to keep the same face or equipment. The call order within each design, attachment roles, submitted prompts, source hashes, returned hashes, decisions and selected versions are recorded. Paths are relative to the local review directory. The [export ledger](exports.json) connects each master to the pack and [game evidence](../../preview/evidence/vanilla-pilot/README.md).

## Rebuild the review

Use the archived r2.7 pack included in this checkout, game build 27229048, the normal pack dependencies, ImageMagick 7, Pillow and NumPy. Run these commands from the repository root. The last command uses Playwright and Chromium. Set `CHROME` to the browser executable to use an installed Chrome.

```sh
python -B art/pilot.py
python -B art/pilot_review.py
python -B art/check_pilot_captures.py
node art/pilot/review.cjs
```

On the generation machine, `python -B art/pilot.py --verify-local` also compares all the original argument lists, inputs, requests, receipts and returned PNGs to the portable ledger. The extracted game originals, rejected takes, local argument lists, frozen r2.7 snapshot and mixed sheets stay under the ignored `dist-preview/vanilla-pilot/` directory. The separately built pilot pack matches the [r2.8 pack](../../dist-preview/r2.8/uncapped_unusual_locations.pack) byte for byte.

This pass changes 15 PNGs and adds one campaign card path. The clean r2.7 comparison showed a Goblin replacing the Goat in the campaign Hero row. The extra path uses the same 60 × 130 card as the unit. The two portrait paths still use the separate 128 × 128 painting. The released pack has 151 artwork paths for 149 designs. The other 135 designs retain their r2.7 artwork.
