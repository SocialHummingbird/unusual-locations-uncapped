# Unusual Locations Uncapped · Full artwork review

[Current screenshots](../../../workshop/README.md) · [All 70 discoveries and building tooltips from r2.9](locations.md) · [Source artwork](../../../art/README.md) · [Requests and decisions](../../../art/full-requests.json) · [Capture index](evidence.json) · [Clean launches](clean/sessions.json)

The final artwork pass for r2.9 replaces 48 discovery paintings, 48 building icons and the Black Grail Knight’s unit card. Look at [the Lantern Road](160/panels/05-discovery.png) and follow the lamps into the dusk, then check [the bent post](160/png/05-lanterns.png) in its settlement slot. The other 57 designs passed the same comparison and stayed in the pack.

## Which build was tested

| Build | SHA-256 |
| --- | --- |
| Starting preview with the earlier recruitment changes | `f8447fbb0432180f77cc7134f7a7edd2c1aeccb8f7120a3ae91a8a19b2245281` |
| Released r2.9 pack, 15,762,421 bytes | `d5948e067576e4bc46192b1fa16880f111689725417aa3de5ff3f992fe1817c2` |
| Temporary copy with campaign access appended to its Lua | `9e6881e1898092e1934850f453b7ec0d017718a30e2f4e8b4c4c6e510cca2051` |
| Separate campaign and battle test pack | `1a40e25f4e3b6da80edef430ff2906b967caf920b36c71fb161212f07fa2795a` |

Two builds from the selected sources produced identical packs. All seven source archives also reproduced. The 97 replacements account for the entire difference from the starting preview. The remaining 213 payloads match byte for byte, including the scripts, gameplay tables, English text, models, textures, other icons and earlier reviews. The Goat’s card and portrait have two paths each. Both pairs match. The 154 designs supply 156 paths.

The original workspace holds the comparison reader at `dist-preview/location-review/full-art/index.html`, the completed checklist one directory above it and the separate `Workshop gallery.zip` beside it. The reader includes the actual originals from Steam build 27229048. Keep those files and rejected studies private. The gallery contains only the existing branding, approved copy and in-game views. It has 76 slides. The [r2.9 gallery](../../../workshop/r2.9/preview.html) uses the same images and includes the save advice. The [archived r2.8 gallery](../../../workshop/r2.8/preview.html) has 75 slides.

## Immortal Empires

I used an isolated English single-player profile at 2560 × 1440. For the staged tests I used copies of saves, placed the sites, set counters and arranged armies. I clicked the choices in the game, checked the resulting buildings and played manual battles. I moved some units into daylight to show the cards and models more clearly. The temporary copy has the same art as the finished preview. The two test additions are absent from the finished pack.

| What the game showed | 140% | 160% |
| --- | ---: | ---: |
| Discovery panels and matching framed pictures | 70 | 70 |
| Additional views at the bottom of a scroll | 28 | 8 |
| Full starting tooltips including slot and applicable garrisons | 70 | 70 |
| Additional eye panels on starting buildings | 32 | 32 |
| Later buildings after ten dilemma choices and seven incidents | 17 | 17 |
| Different cards selected in battle with stats visible | 9 | 9 |
| All staged PNGs including crops, additional views and details | 361 | 347 |
| UI records | 291 | 277 |

The game tests sampled [17 later forms](locations.md#later-forms) across all six groups. The database checks covered all 70 starting locations, 302 later forms, 859 additional mirror variants, 121 incidents including the discoveries, and 68 dilemmas. Mapping checks do not exercise every possible campaign outcome.

The [capture index](evidence.json) gives the selected request, reference hashes, design decision, master, export, packed paths and both sets of captures for every design. The event crops come from the game’s picture frame. The UI records include the position and size of the panel, its text, visible effects and garrison where applicable. The checks compare artwork within those bounds against the current exports and earlier alternatives. In each pair of scores the first is the expected design and the second is the nearest alternative. A repeated score can mean the older export was retained.

## Cards and characters

| Location | Recruitment or garrison | Army or portrait | Battle at 140% | Battle at 160% |
| --- | --- | --- | --- | --- |
| 09 · Keepers of the Pyre | [Available](160/cards/09-active.png) | [Hired](160/cards/09-hired.png) | [Stats](140/battles/ulu-ror-09.png) | [Stats](160/battles/ulu-ror-09.png) |
| 33 · The Crag-Eater | [Recruit](160/cards/33-ror.png) | [Army](160/cards/33-army.png) | [Stats](140/battles/ulu-ror-33.png) | [Stats](160/battles/ulu-ror-33.png) |
| 34 · The Last Tram to Nuln | [Recruit](160/cards/34-ror.png) | [Army](160/cards/34-army.png) | [Stats](140/battles/ulu-ror-34.png) | [Stats](160/battles/ulu-ror-34.png) |
| 58 · The Black Grail Knight | [Ubersreik](160/garrison/58-village.png) | [Card](160/cards/58-garrison-black_grail_knight.png) | [Stats](140/battles/58-knight.png) | [Stats](160/battles/58-knight.png) |
| 60 · Judy | [Grunburg](160/garrison/60-village.png) | [Card](160/cards/60-garrison-judy.png) | [Stats](140/battles/60-judy.png) | [Stats](160/battles/60-judy.png) |
| 60 · Luna | [Grunburg](160/garrison/60-village.png) | [Card](160/cards/60-garrison-luna.png) | [Stats](140/battles/60-luna.png) | [Stats](160/battles/60-luna.png) |
| 63 · Da Last Lap Ladz | [Recruit](160/cards/63-ror.png) | [Army](160/cards/63-army.png) | [Stats](140/battles/ulu-ror-63.png) | [Stats](160/battles/ulu-ror-63.png) |
| 68 · The Unslain Goat | [Map](160/cards/68-roaming.png) | [Embedded](160/cards/68-embedded.png) | [Stats](140/battles/68-goat.png) | [Stats](160/battles/68-goat.png) |
| 68 · The Witnesses | [Recruit](160/cards/68-ror.png) | [Army](160/cards/68-army.png) | [Stats](140/battles/ulu-ror-68.png) | [Stats](160/battles/ulu-ror-68.png) |

The first test army already had the Keepers, so their [recruitment card](160/cards/09-ror.png) was greyed out. A second run at each scale started without them. I [burned the coach](160/cards/09-earned.png), opened recruitment and hired them. The other three defenders appeared in the test army to check full cards and battle stats. They normally serve in the garrison.

Two display issues remain visible.

- When the Knight or Luna is the first garrison unit, hovering can show the commander’s name. Compare the [Knight’s UI record](160/logs/58-garrison-black_grail_knight.txt) and [Luna’s UI record](160/logs/60-garrison-luna.txt) with their building tooltips and battle titles. The unit keys and pictures match.
- The live 3D battle portholes show a close crop of the [Knight’s equipment](160/battles/58-knight-3d.png) and [Goat’s legs](160/battles/68-goat-3d.png). [Judy](160/battles/60-judy-3d.png) and [Luna](160/battles/60-luna-3d.png) show their faces. In 2D the circle can stay on the general when selecting a defender. The Goat’s custom illustration appears on the [map](140/cards/68-roaming.png), [in the army](140/cards/68-embedded.png) and in battle with 2D portraits enabled. The live 3D portraits and cameras are unchanged.

## Items

| Reward | Inventory | Equipped | Before battle | Assigned |
| --- | --- | --- | --- | --- |
| [Standard of the Last Stand](160/cards/03-reward-stand.png) | [Pool](160/cards/03-stand-pool.png) | [Lord](160/cards/03-stand-assigned.png) | [Banner](160/cards/03-stand-prebattle.png) | [Unit](160/cards/03-stand-on-unit.png) |
| [Butcher’s Colours](160/cards/03-reward-butchers.png) | [Pool](160/cards/03-butchers-pool.png) | [Lord](160/cards/03-butchers-assigned.png) | [Banner](160/cards/03-butchers-prebattle.png) | [Unit](160/cards/03-butchers-on-unit.png) |
| [Marksman’s Pennant](160/cards/03-reward-marksman.png) | [Pool](160/cards/03-marksman-pool.png) | [Lord](160/cards/03-marksman-assigned.png) | [Banner](160/cards/03-marksman-prebattle.png) | [Unit](160/cards/03-marksman-on-unit.png) |
| [Quartermaster’s Ledger](160/cards/06-reward-ledger.png) | [Pool](160/cards/06-ledger-pool.png) | [Lord](160/cards/06-ledger-assigned.png) | Stays on the Lord | Stays on the Lord |

## Clean campaigns

The [session record](clean/sessions.json) includes the six single-mod launches, settings, save hashes and 22 full frames. No staging script was loaded in these sessions.

- The fresh campaign opened as the [Host of Nagash](clean/fresh-start.png). Compare the Black Pyramid [before](clean/fresh-save.png) and [after restarting](clean/fresh-reload.png). The [next turn](clean/fresh-turn.png) also ran.
- At 140%, a Reikland campaign from before the redraws was saved with the starting preview. After loading that save in the finished preview, the [two recruits](clean/prior-pit.png) were [still counted](clean/clean-pit.png) and [Eilhart](clean/prior-waaagh.png) [kept the Waaagh!](clean/clean-waaagh.png). Karl [ordered Halberdiers](clean/clean-hire.png). [Who’s Next?](clean/clean-champion.png) appeared on completion. They [arrived at rank five](clean/clean-halberdiers.png) and the Pit [went back to zero](clean/clean-count.png).
- At 160%, an extra save with staged settlements was saved again under the starting preview alone. The finished preview loaded that copy with the [door still left alone](clean/clean-door.png), [burned coach](clean/clean-coach.png), [bridge](clean/clean-knight.png) and [inn](clean/clean-inn.png) intact. Compare the [earlier door](clean/prior-door.png), [bridge](clean/prior-knight.png), [coach](clean/prior-coach.png), [inn](clean/prior-inn.png) and [garrisons](clean/prior-garrison.png) against the [new garrison cards](clean/clean-garrison.png). The new door, bridge and Knight appeared in their original slots.

## Repeating the checks

Use the [r2.9 checkout](https://github.com/SocialHummingbird/unusual-locations-uncapped/tree/r2.9) to reproduce the gallery and the two screenshot archives from this review. Run from the mod root with the installed game, Python, Pillow, NumPy, Lua 5.1 and ImageMagick 7. Keep the previous releases in their version directories.

```sh
python -B art/package.py
python -B preview/build_preview.py
python -B preview/check_preview.py
python -B tests/check.py
python -B art/check_full.py
python -B art/check_location_review.py
python -B art/check_pilot_captures.py
python -B preview/check_captures.py
python -B preview/full_art_evidence.py
python -B preview/check_clean_art.py
python -B workshop/check_gallery.py
python -B workshop/full_gallery.py --build
```

In the original workspace, `python -B art/check_full.py --verify-local` also checks the private attachments and receipts. Run `python -B art/full_review.py` to rebuild the illustrated reader and checklist there. Use `--write` on the capture indexer only when deliberately replacing and reviewing evidence for a new build.
