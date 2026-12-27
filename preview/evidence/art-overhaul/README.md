# Unusual Locations Uncapped · Artwork checks for r2.7

[Campaign captures for all 70 locations](locations.md) · [r2.6 and r2.7 side by side](compare.html) · [File changes and screenshots](changes.json) · [Masters and prompts](../../../art/README.md) · [Offline gallery](../../../workshop/r2.7/preview.html)

## What changed

All 70 discovery paintings, 70 woodcuts and eight custom unit cards have been replaced. The Unslain Goat has a separate square portrait used in two places. The [two builds](checks/build.txt) were identical. The expanded pack is 19,428,563 bytes with SHA-256 `3cac4a2813be244ffc2969018c6b82dc151315993eeab116e9f02bcd2ddb10ce`.

- The [r2.6 baseline](checks/baseline.txt) has SHA-256 `6e2276d5a7333bb2c8b22030c6e1ba53bc9a3601fab195081deb39acbd0ce0cd`. Its [Steam record](../../../workshop/r2.6/release.json), [gallery](../../../workshop/r2.6/preview.html) and [pack](../../../dist-preview/r2.6/uncapped_unusual_locations.pack) are preserved.
- The [campaign checks](checks/campaign.txt) compare the unpacked releases by path and decode the PNGs. Exactly 150 images changed. All 134 other files are byte-identical, including the scripts, tables, localisation, models and skill and item icons. The [settlement checks](checks/base.txt) cover the original separate pack.
- The [seven source archives](checks/exports.txt) include the masters, prompts, export records and UI files. The comparison page reads its older images from the frozen mod. The original game files are not included.

## Campaign checks

Single-player Immortal Empires in English on Warhammer III 9.0.6.0, Steam build 27229048, under Proton at 2560 × 1440. A private game directory and profile kept the saves and launcher settings separate.

The controlled runs loaded a copy of a pre-update Host of Nagash campaign. At the Black Pyramid, the test replaced the active slot, hovered over it and read the game’s own title, effects and garrison rows. A separate pass invoked each discovery with the same settlement as its target. These are staged UI tests. They do not measure natural appearance rates.

The test pack exposed local campaign controls to a second test-only script. All other files matched the finished pack. The controls and the helper script are absent from the release. The capture setup hid unrelated settlement controls and map labels. The visible artwork, native tooltip and garrison list come from the game.

| View | 140% | 160% |
| --- | --- | --- |
| Tooltip titles and garrison counts | [70 tooltips](checks/tooltip-140.log) | [70 tooltips](checks/tooltip-160.log) |
| Icons compared against all 70 masks | [Results](checks/icons-140.log) | [Results](checks/icons-160.log) |
| Event titles and frame positions | [70 discoveries](checks/discovery-140.log) | [70 discoveries](checks/discovery-160.log) |
| Paintings compared against all 70 exports | [Results](checks/paintings-140.log) | [Results](checks/paintings-160.log) |
| Black Grail Knight | [Garrison](140/garrison/58-blackgrail.webp) | [Garrison](160/garrison/58-blackgrail.webp) |
| Judy and Luna | [Garrison](140/garrison/60-inn.webp) | [Garrison](160/garrison/60-inn.webp) |

The [image check](../../check_captures.py) samples the inside of each frame and the ink on the parchment at both scales. It compares the result against all 70 designs of that type, including the runner-up. [All four comparisons](checks/frames.txt) require the intended design to rank first. The first 160% session ended during the final capture and left an empty frame. A new run produced [A Tempest in Chains](160/events/70-chains.png) and the complete set was checked again.

The [later forms](checks/later-160.log) include the [eyrie](160/33-eyrie.webp), [blockhouse](160/34-blockhouse.webp), [shrine to the Footsie Waaagh!](160/61-footsie.webp) and [Goat shrine](160/68-goatshrine.webp). The staged [dilemma choices](checks/dilemmas-160.log) cover [Still Warm](choices/hatch1.webp), [More Horses](choices/horses0.webp), [Once More Round the Bakery](choices/derby0.webp) and [An Unfortunate Matter of Seniority](choices/altar1.webp).

## Cards and portrait

The [Regiments of Renown panel](cards/recruitment-160.png) shows all four new cards beside the existing units. The test staged the Witnesses’ recruitment right after promoting the Goat and added funds for the four purchases. The panel still displays the [r2.6 army limit discrepancy](../batch-07/README.md#replacing-all-four-on-turn-11). All four could be hired through the panel. See the [roster](states/roster-160.webp), the [Goat on its own](states/goat-alone-160.webp) and the [embedded Hero](states/embedded-160.webp).

The [painted portrait](cards/portrait-140.png) appears in the [campaign porthole](states/portrait-140.webp) with [2D portraits enabled](checks/portrait.txt). The 160% run used the game’s animated model instead. The helmet and eye remain visible inside the circular mask. The 3D model, its camera and the original equipment icons are unchanged.

The [previous campaign](checks/reload-140.log) loaded a rank 20 Goat and the four hired regiments. Their cards are visible [in the army](states/upgrade-140.webp), [in recruitment](states/recruitment-140.webp) and [after embedding the Hero](states/embedded-140.webp). During [manual deployment](states/before-battle.webp) the [Goat](states/goat-battle.webp) and the four regiments each displayed their own card and stat panel.

| Origin | Selected regiment at 2560 × 1440 |
| --- | --- |
| A Wyvern’s Nest | [The Crag-Eater](battles/ulu-ror-33.png) |
| A Stranded Steam Tank | [The Last Tram to Nuln](battles/ulu-ror-34.png) |
| Da Great Snotling Derby | [Da Last Lap Ladz](battles/ulu-ror-63.png) |
| The Altar of the Unslain Goat | [The Witnesses](battles/ulu-ror-68.png) |

The [battle log](checks/battle.txt) includes the four original image hashes. The [gallery check](checks/gallery.log) compares the pixels of every native crop with its position on the finished slide and checks both downloadable ZIPs.

## Save compatibility

For a direct comparison, the test created a controlled position with the inn, an embedded Goat and all four hired regiments. The archived r2.6 pack loaded it and wrote a fresh quick save with the helper removed. The exact r2.7 pack then loaded that r2.6 save. The [launch records and save hashes](checks/clean.txt) identify each pack. Only the named mod was enabled.

| Same turn, same province | r2.6 | r2.7 |
| --- | --- | --- |
| The Storyteller and the Daemon with Judy and Luna | [Old woodcut](states/r26-location.webp) | [New woodcut](states/r27-location.webp) |
| Nagash’s 16-unit army with the Goat and four regiments | [Previous cards](states/r26-roster.webp) | [New cards](states/r27-roster.webp) |

The final pack also [started a new campaign](states/clean-start.webp) on its own, [saved](states/clean-saved.webp) and [reloaded that save](states/clean-reloaded.webp) after a full restart. The game logged the release script as loaded on both launches. These checks cover the English single-player UI. Multiplayer, other languages and a long campaign were outside this illustration pass.

## Steam Workshop and GitHub

The [public item](https://steamcommunity.com/sharedfiles/filedetails/?id=3863775991) is still in the [Uncapped Collection](https://steamcommunity.com/sharedfiles/filedetails/?id=3854847281). The [release manifest](../../../workshop/uncapped_unusual_locations.json) records the content manifest, gallery URLs, original checksums and Steam upload checksums. The [download verification](checks/steam.txt) covers the subscribed pack and the 75 slides. The subscriber copy matched the tested build. The original launcher image remains first. The separate cover, tags, title and description are unchanged. A signed-out browser loaded all 75 thumbnails and opened every full-size slide. The order matched the release record, including the four regiments at positions 35, 37, 67 and 73.

The [r2.7 GitHub release](https://github.com/SocialHummingbird/unusual-locations-uncapped/releases/tag/r2.7) includes the pack and matching launcher thumbnail.

## Reproducing the checks

Follow the [build instructions](../../README.md#building-and-testing). Both batch wrappers reproduced the same archives. A [further export of all seven batches](checks/rebuild.txt) from the masters reproduced the tested pack. These commands check the captured images with Pillow and NumPy, rebuild the comparison and verify the offline gallery.

```sh
python -B preview/check_captures.py
python -B preview/art_review.py
python -B workshop/preview.py --release r2.7
python -B workshop/check_gallery.py
```
