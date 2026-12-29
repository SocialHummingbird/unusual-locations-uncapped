# What went into the local pack

The tested preview is `dist-preview/uncapped_unusual_locations.pack`. It contains the existing 70 locations, including the twelve under review. It weighs 18,434,797 bytes. The two scratch builds, the normal preview build, the campaign candidate and the clean test copy matched byte for byte.

| File or starting point | Identifier |
| --- | --- |
| Playable preview · SHA-256 | `f8447fbb0432180f77cc7134f7a7edd2c1aeccb8f7120a3ae91a8a19b2245281` |
| Previous local preview | `dfd9ba61fb9e8dc574a226f9c7bf3bc95d573016d48ba8d6e3538844989097b4` |
| r2.8 baseline | `d07ad7b720549f3e3bfa3b0f13bd2ccff1e5919c5d346c14674d502bae8af13b` |
| Local checkout at the start | `f0f3cbc2723d4303e1f0c7135d5016bc04a72f30` with 96 existing status lines |
| Warhammer III · Steam build 27229048 | `1cc5f0d28af854586e1c66322954bab63b3ce08c3c3cf4121772cbe5a23c4b1e` |
| Recruitment Uncapped · 11483d90246b | `8603d903494b41c3e8691761394d83e9e5c6b307f7c94730bf8f305f484df59e` |

## Inspecting the changes

The [source inventory](logs/checks/sources.tsv) compares the text, code and data files with a copy of the working tree before this task. This keeps the earlier location reviews separate. The local reader’s patch covers source, tests and prose. The six changed artwork batches and request manifest have their own records. The patch by itself cannot rebuild the illustrations.

The [packed file comparison](logs/checks/pack-changes.tsv) records the before and after checksums of 21 additions, three removals and 62 changed paths. The other 227 packed paths matched. The [pack audit](logs/checks/audit.txt) checked for retired purchases, training scripts, diagnostic code and local file paths. The only Lua files are the campaign script and the existing battle script for Witnesses. The battle script is byte-identical to its predecessor. The Keepers use the game’s unit, projectile and ability tables.

The active training rules are in `preview/training.py` and `preview/training.lua`. Character awards use the persistent family member number. The [order inventory](Recruitment.md) describes each retired award, the r2.8 upgrade and the completion exceptions. The Keepers’ unit and ability definitions are in `preview/keepers.py`. The brand is in `preview/pyre_brand.py`. The [campaign and database checks](logs/checks/check_preview.log) include regression tests for repeated dilemmas, a lost site, a returning character and a cancelled order.

The original release files, the 622 files in the Workshop directory, the branding and the Recruitment Uncapped pack matched the starting copies. This work did not create a release.

## The tests behind the review

1. **Isolated campaigns.** A separate profile kept the test saves apart. The early [recruitment trial](logs/pilot.log) preceded the wider comparisons. Diagnostic scripts placed towns, buildings, armies and counters for particular tests. They also accelerated time, staged battles and recorded character and unit numbers. The [search checks](logs/gates.log) and [trigger trace](logs/triggers.log) show the boundary conditions. A staged discovery does not measure natural frequency.
2. **Player actions.** Recruitment, cancellation, equipment, exchanges and embedding used the game panels where the reports say so. The [combined game log](logs/joint-game.log) identifies the companion build. Control troops supplied directly for commander tests are identified separately. Campaign combat included manual battles and auto-resolves. The [firing trial](gunnery/README.md) used experimental settings in a separate test build.
3. **Earlier failures.** The records retain unsuccessful tests. The first healing effect suppressed all regeneration, the refugee choice could reappear, and a long note could clip at 160%. The reports on [the Keepers](Keepers.md), [the Quarter](Recruitment.md) and [panel placement](Together.md) contain the corrections and repeat tests. Some raw traces also record failed requests from the diagnostic console. For example, in the border test it tried to list units on a detached Hero and queried a movement method the interface did not have. Those requests are absent from the preview.
4. **Final campaign.** We restarted with [only the preview enabled](logs/checks/clean-mod-list.txt) and loaded the staged turn-two Reikland save `ulu-academy.save` at 140%. The [engine log](logs/checks/clean-campaign.log) confirms the script loaded. The loader also looked for an optional function named after the file. The mod registers its own first-tick callback. The following actions exercised that callback and its listeners without the test scripts.

## A clean order at the Pit

Karl Franz began with 64,428 gold. The [training note](characters/clean-pit.webp) showed 2/3. We [ordered Swordsmen](characters/clean-queue.webp) for 375 gold, [cancelled](characters/clean-cancel.webp) and got all 375 back. The counter stayed at two. We placed the order again and ended the turn. One [champion announcement](characters/clean-champion.webp) appeared. The [new unit](characters/clean-ranks.webp) had rank five. The [building](characters/clean-pit-won.webp) had returned to 0/3 and [its eye](characters/clean-pit-detail.webp) explained the exceptions.

## Building and checking

From the mod repository, using the local game installation and the local artwork records, the checks used the following commands.

```sh
python -B preview/build_preview.py
python -B preview/check_preview.py
python -B art/check_location_review.py --verify-local
python -B art/check_pilot_captures.py
python -B workshop/check_gallery.py
python -B preview/check_captures.py
python -B tests/check.py
```

| Record | What it checks |
| --- | --- |
| [Rebuilds and suite results](logs/checks/build.txt) | Three matching builds and the six suites below. |
| [Preview](logs/checks/check_preview.log) | 106 database tables, 5,576 strings, campaign logic, recruitment, unit sets, garrisons and tooltip text. |
| [Selected designs](logs/checks/check_location_review.log) | 34 requests, 48 distinct vanilla inputs and 27 selected exports. Two original references accompanied every request. The seven unselected studies remain in the local review. |
| [Original pilot](logs/checks/check_pilot_captures.log) | Regression check of the earlier reference set. |
| [Workshop](logs/checks/check_gallery.log) | Existing 75 slides. The older gallery check reports its original eight changes. The comparison with the starting files shows no change during this task. |
| [In-game panels](logs/checks/check_captures.log) | At each scale, 12 discovery panels, 45 building tooltips, 30 eye panels, 19 decisions, four incidents and six regiment panels. |
| [Base tests](logs/checks/check.log) | The underlying campaign mechanic, including settlement eligibility and saved campaigns. |
| [Offline review](logs/checks/offline.txt) | Local links, image decoding, keyboard navigation, scale changes, screen sizes and saved game checksums. |

The local illustrated review includes the prompts, originals, previous art, candidate exports and actual-size comparisons. It also includes the three full battle cards for [the Keepers](battles/ulu-ror-09.png), [the Crag-Eater](battles/ulu-ror-33.png) and [Da Last Lap Ladz](battles/ulu-ror-63.png). The comparison images, original references, private saves and test tools stay outside the playable pack.
