# Unusual Locations Uncapped · Campaign art and unit cards

[r2.7 artwork checks](preview/evidence/art-overhaul/README.md) · [Location briefs](art/LOCATION-BRIEFS.md) · [Catalogue](LOCATIONS.md) · [r2.6 playtest](preview/evidence/batch-07/README.md) · [Workshop](https://steamcommunity.com/sharedfiles/filedetails/?id=3863775991)

## Goal

Redraw all **70 location paintings and eight custom unit cards** so they look at home beside the existing art in Warhammer III. Give every location a new building icon and the Unslain Goat a separately composed portrait. Put the finished art into the playable mod, test it in Immortal Empires and update the existing public Steam Workshop item and its gallery together.

A player should recognise a Pump Wagon the instant they see the card in their army. The Snotling clinging to a chequered flag tells them which one it is. At the altar, the Goat should look entirely ordinary. Everyone else's reluctance to approach it does the work.

## What to replace

| Artwork | New designs | Packed PNG size | Where the player sees it |
| --- | ---: | --- | --- |
| Location paintings | 70 | 380 × 214 | Discoveries, incidents and dilemmas |
| Location icons | 70 | 74 × 74 | Settlement slots and building tooltips |
| Regiments of Renown | 4 | 60 × 130 | Recruitment, army and battle cards |
| Named defenders and Legendary Hero | 4 | 60 × 130 | Garrison, army and battle cards as applicable |
| The Unslain Goat's portrait | 1 | 128 × 128 | Campaign agent and portrait displays |

**149 original designs, 150 packed images.** The Goat's square portrait supplies two existing paths. Both images for each location matter. The discovery window displays the painting and the building tooltip displays the icon. Keep the current sharing of art between a location and its subsequent forms. Replace every entry, including the strongest earlier pieces.

Keep all gameplay, text, IDs, saves, unit models, skills, equipment icons and vanilla assets intact. Leave the launcher thumbnail, Workshop cover, GitHub front image and collection branding alone. This is an illustrated update to the existing mod.

## Art direction

Aim for **painterly dark fantasy in the tradition of Warhammer Fantasy army books and historical military illustration**. Give weapons, armour, anatomy and machinery convincing weight. Exaggerate the features that identify the race. Treat an absurd situation with the same seriousness as a battlefield disaster. Original compositions should sit comfortably beside the game’s own artwork.

- **Paintings.** Tell one story at a glance. Use broad, opaque brushwork, broken ink edges, atmospheric washes and a few sharp details where the eye should settle. Let less important shapes dissolve into smoke, snow or parchment. Vary viewpoint, light and palette across the set. Paint the situation the player discovers. Keep unopened choices and rewards out of the scene.
- **Cards.** Compare each with its closest in-game family at army-panel size. Give the silhouette clear space against sky, dust or smoke. Establish the troop type, pose and equipment first, then give the individual one distinguishing feature. Keep faces, weapons and that feature clear of the frame, health bar and rank chevrons.
- **Icons.** Draw each as a small, irregular black woodcut on transparency. Use a recognisable object with open gaps and a few hand-cut marks. Let the game provide the parchment and frame. Check neighbouring icons in a settlement for similar silhouettes.
- **Colour.** Let the subject set the palette. Try powder smoke, blackened steel and slashed cloth for the Empire, faded heraldry for Bretonnia, ochre dust and chipped red paint for Greenskins, wet woodland greens for Beastmen and cold, faded finery for the Undead. Reserve intense magic for scenes that need it.
- **Avoid** uniform sepia washes, golden outlines on every figure, glossy surfaces, symmetrical hero poses, dense detail across the whole frame, modern pictograms, baked-in labels and watermarks.

Use the installed game as a size and composition reference. Useful published examples include [campaign sketches and finished illustrations](https://alexeykruglov.artstation.com/projects/zDKgnQ) and [Warhammer III unit cards and iconography](https://cynkubi.artstation.com/projects/y4zXXO). Keep the mod's artwork original.

## All eight cards

| Origin | Card | Proposed composition at 60 × 130 |
| ---: | --- | --- |
| 33 | The Crag-Eater | A Feral Wyvern banks into a dive. Show the hooked neck and sweep of both wings against dusty daylight, with a rock falling clear of its talons. |
| 34 | The Last Tram to Nuln | A Steam Tank in three-quarter view. Separate the gun and chimney against powder smoke. A Handgunner hangs on at the side. |
| 58 | The Black Grail Knight | A mounted Bretonnian in blackened plate bars a pale road. The angle of the lance closes the crossing. |
| 60 | Judy | A weary Heavens wizard raises a hand to direct a thin fork of lightning. Keep her face and sleeves distinct against a storm sky. |
| 60 | Luna | A poised Daemonette steps through pale violet haze. Give the claw a clear silhouette and keep the smile unsettling. |
| 63 | Da Last Lap Ladz | A Pump Wagon takes a bend on one wheel. Set the roller low and a single ragged chequered flag high above the driver. |
| 68 | The Unslain Goat | An unimpressed goat in an ill-fitting helmet plants a hoof on a discarded shield. The soldiers behind it give scale. |
| 68 | The Witnesses | A hunched Bestigor advances behind a diagonal axe. A little sacrificial bell and a second horned shape suggest the guard. |

Keep Judy, Luna, the Knight and the Goat recognisable in both their scenes and cards. Give the Goat a separate head-and-helmet composition that still reads inside a circular mask. Check the eye line, ears and horns. Distinguish the static portrait from the game's live 3D view.

## Production and pack checks

1. Preserve the [released pack and gallery record](workshop/uncapped_unusual_locations.json), previous art, preview ZIP and screenshots before replacing working files. Verify the r2.6 pack against SHA-256 `6e2276d5a7333bb2c8b22030c6e1ba53bc9a3601fab195081deb39acbd0ce0cd`. Keep the settlement-only pack in `dist/` intact.
2. Start with **34, 63 and 68**. Compare the tank, wagon, Goat and Witnesses beside their in-game neighbours, including the actual tooltip, event frame and army strip. Refine the style at final size, then finish the [seven batches](art/LOCATION-BRIEFS.md). These first pieces count towards the totals.
3. Keep a master, brief, source credit, crop and final PNG for each design. Use the permanent IDs in [locations.py](preview/locations.py) to match art to buildings and events. Record replacement status, packed path, checksum and screenshot for each. Review the exported PNGs at actual size alongside the masters.
4. Correct the [batch 6](art/batch-06/package.py) and [batch 7](art/batch-07/package.py) exports. Compose every card independently inside a 6:13 frame. Preserve proportions, select the crop deliberately and downsample once. Remove the crops from finished event scenes and all forced stretching. Regenerating the art must reproduce the replacements without restoring old symbols or changing skill and item icons.
5. Refresh the seven art indexes, overview sheets and downloadable art archives. Build [the expanded pack](preview/build_preview.py) twice from the finished exports and compare bytes. Check [the defender paths](preview/sixth_records.py) and [the regiment and portrait paths](preview/seventh_records.py).
6. Extend [the pack checks](preview/check_preview.py) to inspect decoded pixels, dimensions, transparency, references and duplicates. Compare with r2.6 by internal path. Expect exactly 150 changed PNGs, each matching its export, and the same file list. Require every other payload to be byte-identical. Preserve the [earlier release checks](preview/check_tooltips.py) against frozen archives with explicit allowances only for the listed replacements.

Run from the repository root and keep both build hashes and the test results.

```sh
python -B preview/build_preview.py
python -B preview/check_preview.py
python -B tests/check.py
```

## In-game acceptance

- Exercise all **70 discoveries and 70 starting tooltips** in English single-player Immortal Empires. Check each painting, icon, event title and settlement against the catalogue. Verify emblem transparency, frame edges, full text, current values and the native garrison list where applicable. Revisit representative dilemmas and later forms that share the same art.
- Check the eight cards in the relevant garrison, recruitment, army and battle views. Look at Judy and Luna together, the Knight in his garrison, the Goat embedded and on its own, and the four regiments alongside ordinary troops. Confirm the square portrait in the campaign UI. Inspect at 2560 × 1440 with 140% and 160% UI scaling, including the longest tooltips and selected cards.
- Use separate saves and an isolated test setup for controlled discoveries. Keep all staging out of the shipping pack. Load a copy of an r2.6 save with active locations and units, then start, save and reload a fresh campaign with only the finished pack. Restore the player's launcher and save setup.
- Keep an indexed record under `preview/evidence/art-overhaul/` with the game build, pack hash, before-and-after comparisons, captures, test logs and any gaps. Distinguish staged checks from normal play. Fix and recapture any clipped, missing, mismatched, duplicated or stale artwork.

## Steam Workshop and release

Update [the existing public item](https://steamcommunity.com/sharedfiles/filedetails/?id=3863775991) with the tested pack and matching gallery. Follow [AGENTS.md](../AGENTS.md), [Workshop style](../WORKSHOP_STYLE.md) and the [approved example](../WORKSHOP_REFERENCE.md). Keep the description and README introduction intact while the player's decisions stay the same. Put the art update in [the changelog](CHANGELOG.md) and Steam change notes.

1. **Retain 75 slides.** Put the unchanged launcher PNG first, once. Keep the separate cover. Retake all 70 full building tooltips in catalogue order and all four regiment battle screenshots. Replace the old screenshot reuse in [the gallery builder](workshop/preview.py). Use fresh upload filenames.
2. **Show the art in play.** Keep the complete native tooltip and new building icon prominent. Pair it with the corresponding in-game discovery illustration on the same slide. If separate captures are needed, place the two genuine crops visibly side by side. Keep the tooltip legible at Workshop width. Show the new defender or Hero cards in their native panels with locations 58, 60 and 68. Omit later outcomes, debug overlays, invented UI and standalone art plates.
3. **Keep the regiment pairings.** Immediately after 33, 34, 63 and 68, show the Crag-Eater, Last Tram, Last Lap Ladz and Witnesses respectively. Capture each selected regiment in a manual battle with the models, new unit card and full native stat panel legible together before temporary effects. Preserve the full-resolution originals.
4. **Verify before and after upload.** Rebuild the offline slideshow and ZIP from the new captures. Check order, links, counts and legibility. Upload the pack and gallery to the same Workshop ID, retaining visibility, tags, launcher PNG, cover and collection membership. Verify the delivered pack against the tested hash and check the live thumbnail strip, all slides, enlarged images, description and cover. Keep the launcher image out of the description.
5. Record the verified release, hashes, public link and gallery order in the release manifest. Refresh the repository's current illustrated guide and preview links, preserving historical evidence. Report any unverified item separately.

**Done when** every replacement is visible in its intended game view, the gameplay comparison passes, and subscribers can download the tested pack and see its matching art on the Workshop page.
