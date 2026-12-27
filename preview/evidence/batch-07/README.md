# Unusual Locations Uncapped · 61–70 playtest

[Screen captures](index.html) · [Workshop slideshow](../../../workshop/r2.6/preview.html) · [Artwork](../../../art/batch-07/index.html) · [Guide](../../README.md#locations-6170) · [Catalogue](../../../LOCATIONS.md) · [Checksums](sha256.txt)

These checks were run on the single-player builds leading up to r2.6. The release contains ten worldwide discoveries, one Legendary Hero and four Regiments of Renown in [one pack](../../../dist-preview/uncapped_unusual_locations.pack). The full acceptance list is [in the draft goal](../../../GOAL-BATCH-07.md). Keep an earlier save. The campaign and battle tests below cover part of that list.

## Test conditions

- Warhammer III, Steam build 27229048, English, Immortal Empires through Proton. A private game directory, Proton profile, display and save copies kept the normal launcher and campaign files separate.
- [Baseline](baseline.txt) records the r2.5 revision, original pack and ZIP hashes, game build and intermediate test hashes. The [r2.5 pack](../../../dist-preview/r2.5/uncapped_unusual_locations.pack) and [release manifest](../../../workshop/r2.5/release.json) are preserved. Testing took place before the Workshop update.
- Controlled campaign work used the Host of Nagash at the Black Pyramid of Nagash in the Great Mortis Delta, principally turn 1, from a copy of an r2.5 campaign. A separate pack exposed the campaign functions. Location placement, counters, enemy positioning, experience, money, inventory items and additional recruitment capacity were staged where needed. Screenshots and dilemma clicks came from the running game. No debug exports, test listeners, forced chances or test save files are shipped in the delivery pack.
- [Build twice](build.txt), [expanded checks](check.txt) and [original settlement fix](reuse.txt) cover the installed database, English text, scripts and controlled Lua cases. The 348 expanded checks and 17 reuse checks include simulations. They do not represent 365 played campaign scenarios.

## Pack versions

The campaign and battle captures span several builds. The last change fixed a second arriving caster in A Pocket of Stolen Time. The previous script tried to call the selected rank as a function. The [packed file comparison](two-casters.txt) confirms that only two reads on that line changed between the [preceding build](build-before-caster-fix.txt) and the final build. The other 283 packed files were identical. The initial game tests of the rewards, mirror hunt, recovery and replacement used the earlier builds.

## Discovery

All ten selectors passed the [controlled eligibility checks](selectors.txt). On turn 1 the test moved each opening boundary first to the following turn and then to the current turn, temporarily setting its roll to 100%. Each rejected the early check, returned the Black Pyramid at opening and rejected a fully occupied map. The saved turn and percentage were restored after each check. There were 110 types including 40 from the game. Lua tests also cover dates, shared search thresholds, depleted pools, cooldown and reuse. Running all ten in separate ordinary campaigns across the full race and terrain matrix remains outstanding.

The [first clean run](clean-before-caster-fix.txt) started at the Black Pyramid as the Host of Nagash. The launch option requested the Empire but the game started Nagash. I [saved](states/solo-start-before.webp), [reloaded](states/solo-load-before.webp) and played through turn 6 without the test listener or any companion mod. The settlement had a free slot on [turn 5](states/solo-turn-5.webp) and [turn 6](states/solo-turn-6.webp). Neither of those two eligible turns produced a discovery. Only Da Great Snotling Derby and The Ribcage of Something Enormous had opened from this batch. **Natural discovery remains unverified.**

The [discovery comparison](odds.md) reuses the r2.5 eligibility samples and computes the chances from the shared search. The ten types give players more variety, particularly where few older locations qualify. At turn 40 in Zanbaijin, the estimated wait drops from 12.86 to 11.17 eligible turns. In Altdorf it drops from 9.33 to 9.09. The older types’ share is 75.12% and 87.34% respectively. These figures describe the first discovery with the map held fixed.

## What happened in the campaign

[All twelve dilemma answers](decisions.txt) were clicked in game on staged setups. This exercises both answers at 33, 34, 63, 65, 68 and 69. Individual trigger conditions, long-term consequences and reloads are listed separately below. The [controlled campaign log](controlled.txt) contains direct calls to the campaign rules. The [inventory and career extract](campaign.txt) spans several builds and reloads.

| Site | Observed | Still to establish |
| --- | --- | --- |
| 61 | Forced misses left the building alone. Gork changed the state once and reduced a full-strength unit to 75%. Mork left the original owner with its tier-zero pyramid and three Savage Orcs. The first run in [the log](controlled.txt) followed earlier damage. | Rebuilding, other main chains, ports, all allegiances and spell charges. A missing ruin record leaves a wrecked main building. An indestructible secondary building can stay damaged. |
| 62 | A reversed pocket applied its force effect and a caster already present did not consume the site. Both states were captured. A [two-caster regression test](two-casters.txt) caught a rank comparison error. The corrected packed Lua selects an embedded, solo, higher-ranked or tied casting Lord as appropriate and applies the remaining wound points once. | Full entry, tie, wound, recovery and two-battle spell sequence. |
| 63 | Both decisions worked and the racing branch added the Ladz to the pool. The Lua test drives a fourth race on each branch. | Real new recruits, transfers and long-term race damage on both branches. |
| 64 | The garrison went from 14 to 17 back to 14 on removal. Copy totals crossed 9 to 10 with two in reserve, reached 19, and waited for another visit. The twenty-card host copied the visiting Lord’s subtype and rank. See the hunt below. | The reflections use ordinary unit appearances. No guarantee of an identical customised Lord, items or combat profile. Distant travel, non-player holders and all blocked spawn cases need more play. |
| 65 | After an early missed credit the revised inventory listener was tested live. Salvage moved 4 to 5 and treasury 20,650 to 21,150. Cancelling an equipped item left 5 unchanged. Confirming moved 5 to 6 and treasury to 21,650. Both end choices were clicked at a staged 15. | Actual Dwarf Oathgold, duplicate batches, interrupted sales, fusion, theft and reload across a threshold. Duplicates and unrelated inventory changes have Lua tests. |
| 66 | Six staged defeat callbacks produced 1, 2, 3, 4, 5, 5 standards. | Field losses with multiple participants and recruit ranks in the panel. |
| 67 | A staged returning-patient record received operation four, Ogre Stomach, and kept it through repeat checks. The wounded Goat also received Third Lung on recovery in a second run. An unwounded character was skipped. Separate Lua tests cover all ten operations, a miss and the repeat-patient exclusion. | Every operation, failed rolls, interaction with other effects and natural wound cycles. |
| 68 | At a staged six victories, return created the shrine and granted The Witnesses. Promotion gave a rank 7 Hero, helmet and commission. The promoted route granted the regiment at rank 20 in a separate run. Two Lua cases replay six eligible victories with duplicate results, a blocked spawn on the promotion route and a single bodyguard grant on each route. | A complete six-win run, all transfers and bearer losses, full army, blocked placement and promotion for unrelated owners. |
| 69 | Both choices worked. The transformed site retains defender armour and changes the training and lightning records. | +24 on an actual trained unit after it leaves the province, battle charge count and removal charge. |
| 70 | [Two checks per staged turn](storm.txt) took a fresh unit from 100 to 50 in ten ticks without duplicate losses. Winds stayed at level 5 then returned to 4 on tick eleven. Damage stopped. In a separate test weakening the Winds restored the floor. | Ten ordinary end turns, ownership transfer, razing, resettlement and real border crossings. At very low strength the game rounds model losses and the script limits the last hit. Demolition survival has a Lua test. |

## The mirror hunt

The first trial found a force holding a Book and declared war. It stayed put after the first attack order. A separate early test of a Book held by the Black Pyramid stalled during the Cult of Sigmar’s turn. That run was stopped. A subsequent run advanced through the same faction. [Early force](mirror-force.txt), [early settlement](mirror-settlement.txt) and [diagnostic retargeting](mirror-followup.txt) show why target selection alone was insufficient.

The corrected implementation issues orders during the host’s normal turn phase. The [final run](mirror-final.txt) used the same five companion mods as the [autoresolve check](suite.txt). The test assigned an actual Book ownership record to the player’s field force, then to the player’s region. Copies were made through controlled visits. Command, movement, the attacks and results ran in the game.

1. Eleven staged visits produced 10 copies, 19 in reserve and a rank 2 mirror commander. A twenty-card army appeared outside the Black Pyramid. On its turn the host found the player’s Book-bearing army in reach and [attacked it](states/mirror-attack.webp). [The Other General won](states/mirror-outcome.webp).
2. The test moved the Book to the Black Pyramid. On the next AI turn the same commander switched to the settlement and [attacked the garrison](states/mirror-siege.webp). The garrison [won a close victory](states/mirror-defence.webp). Both encounters were autoresolved. Pursuit over several provinces, a Book held at sea and a natural Book transfer still need testing.

## Hero and regiments

[Promotion and items](hero.txt) · [Other four saves](branches.txt) · [Battle script and hashes](manual.txt) · [Companion mods](suite.txt)

- The Hero was promoted, embedded, saved and reloaded. The rank 20 pre-choice save was used five times. [The Brass Billy](states/brass-40.webp), [The Unwashed](states/unwashed-30.webp), [The Goatchanger](states/changer-35.webp), [The Magnificent](states/magnificent-50.webp) and [The Goat Refuses](states/refuses-40.webp) each showed a chosen branch and four locked alternatives. This proves the exclusions. It does not establish every skill level, action, capstone, hit reaction, collision or mass value. Rank and victory thresholds were advanced deliberately. [All five items equipped](states/equipped.webp). The refusal damage bonus was added after its screenshot.
- The [four-legged model](states/goat-close.webp) appeared in a manual campaign battle. The model and its helmet are built by [the mesh generator](../../goat_mesh.py). [The campaign portrait](states/campaign-goat.webp) was reframed. The small battle portrait can still show a cropped part of the model. The bodyguard’s decoy, injury and casualty logic has a separate [Lua simulation](../../../tests/witnesses.lua). Its battlefield reactions to the Hero’s death and injury still need an observed battle.
- The four units entered the normal [panel](states/recruitment.webp) and were [hired](states/hired.webp) by the Host of Nagash, a foreign owner. Starting funds and the shared regiment limit were raised for this test. Units appeared together on reload and in field combat. Native battle panels show gold rank chevrons. The campaign unit interface returned experience level zero. Foreign replacement and the campaign price were checked on turn 11. Exact campaign rank, home-race access, ongoing upkeep and the limit on simultaneous copies of each unit remain unverified.
- Field battles were commanded manually through deployment, contact and ability use. The four gallery screenshots were taken at deployment before timed boosts. Some units have permanent army modifiers. The equipment, army and ability revisions were tested across multiple builds. There was no manual siege or completed manual victory comparison. A new field battle against the Rakaph Dynasty, with all four and the Goat, [predicted](states/autoresolve.webp) and [returned](states/auto-outcome.webp) a decisive victory. After the post-battle choice the Hero’s win count moved from zero to one.
- [A Quarry to Drop](states/quarry.webp) went from two uses to [one](states/quarry-used.webp). [Boiler Overpressure](states/boiler.webp) changed speed from 40 to [60](states/pressure4.webp), then [20](states/exhaust-check.webp), then [40](states/speed-restored.webp). Charge bonus reached 120. [All Change!](states/handgunners.webp) produced a controllable detachment. [Three Laps](states/boost.webp) was activated. Further checks include damage to buildings, volley behaviour, passenger persistence, the low-health Snotling spawn and every charge and cooldown.
- The four units have separate campaign records, cards and battle rules. They use the game’s existing battle model families. The proposed rock armour, passenger platform, race decorations and custom guard equipment are unfinished. The wagons’ speed aura currently affects nearby friends more broadly than cavalry and chariots. Destroyed wagons do not explode. The Goat’s headbutt is a temporary personal mass and damage boost. It lacks the proposed directed throw. These differences matter to balance.
- The run with Ambush, Corruption, Movement, Public Order and Recruitment Uncapped covers loading, the campaign engagements above and turn changes. It is a smoke test. Modifier stacking, alternate starts, a large existing campaign with every older hunt and reward, and multiplayer have not been cleared.

The same campaign showed [Wounded!](states/goat-wounded.webp) after the field defeat and [Ready for Duty](states/goat-return.webp) on turn 6. The wounded officer still had its commission, helmet and rank 20 in the turn 2, 3, 4 and 5 readbacks. The Sawbones was staged on turn 3 and registered the officer as a patient. On turn 6 the game displayed the return notice but stopped responding to the next test command. The cause of this stall is unknown.

I [reloaded the turn 5 autosave](recovery.txt) with the pre-correction pack and the five companion mods, with the test listener removed. On turn 6 the Goat [returned](states/return-live.webp), received [Third Lung and Perfect Vigour](states/third-lung.webp) from the Sawbones, and retained [rank 20, the commission](states/return-skills.webp) and [its helmet](states/return-details.webp). I recruited Sammy Saltspray, a Vampire Fleet Admiral, selected [Training](states/return-embed.webp) and [embedded the Goat](states/return-embedded.webp). The [regiment panel](states/cooldown-detail.webp) retained all four rewards with five turns remaining on each cooldown. The panel displayed a limit of two regiments in the army.

The Wandering Dead [attacked on turn 10](states/recovery-assault.webp). Their Lightning Strike left just [Sammy Saltspray and the Goat](states/recovery-fight.webp) on the field. The Goat’s deployment card showed 85 speed, 100 Leadership and 100 charge bonus. It [registered 13 kills](states/recovery-contact.webp) after I ordered the pair to charge. I [conceded the field battle](states/recovery-conceded.webp). This checked the recovered Hero in combat without the test listener.

[The battle report](states/recovery-outcome.webp) showed 10 kills for Saltspray and 13 for the Goat. The enemy immediately attacked again. The [second result](states/recovery-second.webp), by autoresolve, showed 200 and 301 kills respectively. Saltspray was killed and the Goat wounded again. The Black Pyramid stayed in our hands.

### Replacing all four on turn 11

I recruited Intef, a Tomb King, at the Black Pyramid on [turn 11](states/recovery-turn-11.webp). There was no test listener in this session. Each regiment was back at [one available out of one](states/replacement.webp). The Witnesses cost 1,500, the Crag-Eater 1,300, the Tram 2,500 and the Ladz 1,200. The modified upkeep figures were 379, 328, 631 and 303. The [four purchases](states/rehired.webp) took the treasury from 42,993 to 36,493, exactly 6,500. Projected income fell from 1,876 to 235, a change of 1,641 matching the four upkeep figures.

**The displayed army limit needs further investigation.** The panel went from [2/2](states/replacement-queue.webp) to [3/2](states/replacement-cap.webp) and [4/2](states/replacement-all.webp) and accepted the whole order. When I reopened it, it showed [0/2 with all four on ten-turn cooldowns](states/replacement-after.webp) and all four still in the army. This was the five-mod test with previously staged rewards. The individual allowances are separate from that displayed army limit. This run cannot establish whether another copy of a regiment can be hired when the next cooldown ends while its first copy is still alive.

## Gallery

[Four original screenshots](../../../dist-preview/Unusual%20Locations%20Uncapped%20-%20RoR%20screenshots.zip) · [Verified order and hashes](gallery.txt) · [140% UI](tooltips-140.txt) · [160% UI](tooltips-160.txt)

The offline slideshow has 75 entries. The existing launcher thumbnail leads once. The 70 buildings follow in catalogue order, with the four battle PNGs inserted immediately after their sources. Slides 35, 37, 67 and 73 are [the Crag-Eater](battles/ulu-ror-33.png), [the Tram](battles/ulu-ror-34.png), [the Ladz](battles/ulu-ror-63.png) and [the Witnesses](battles/ulu-ror-68.png). Each offline gallery PNG matches its 2560 × 1440 original. The [four Steam uploads](../../../workshop/r2.6/steam) use JPEG at the same resolution. The cover is separate and unchanged. The building checks cover 26 panels at each scale. Other screenshots show selected UI sizes and stages. Full alternate-scale sets for the Hero and all battle abilities remain outstanding.

## Clean campaign with the final pack

The [launch record and hashes](clean.txt) show the exact delivery pack as the only mod for both launches. I [started a new campaign](states/solo-start.webp) with the Host of Nagash at the Black Pyramid of Nagash, saved [after the introductory event](states/solo-presave.webp) and [reloaded that save](states/solo-load.webp). It reopened on turn 1 with 6,000 in the treasury. I dismissed the mission and [opened the settlement](states/solo-settlement.webp) in the Great Mortis Delta. This final build check covered loading, saving and the campaign UI. The two eligible discovery turns above belong to the previous run.

## Reproducing the checks

Run these from the repository root with the installed game files in the usual Steam directory, Python 3.14 and Lua 5.1. The archived r2.5 pack is required by the baseline comparison. Building the slideshow uses the local battle originals, tooltip PNGs and approved launcher and cover.

```sh
python -B preview/build_preview.py
python -B preview/check_preview.py
python -B tests/check.py
python -B preview/evidence/batch-07/odds.py
python -B workshop/preview.py --release r2.6
python -B preview/evidence/batch-07/gallery.py
python -B preview/evidence/batch-07/index.py
sha256sum -c preview/evidence/batch-07/sha256.txt
```
