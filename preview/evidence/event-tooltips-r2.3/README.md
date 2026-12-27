# Event triggers in r2.3

English single-player Immortal Empires, Warhammer III 9.0.6.0, Steam build 27229048, Proton 10, 27 December 2026.

[r2.3 pack](../../../dist-preview/r2.3/uncapped_unusual_locations.pack) · [Starting gallery](../../../workshop/r2.3/preview.html) · [Campaign guide](../../README.md) · [Change notes](../../../workshop/r2.3/change-notes.txt)

All 47 starting buildings were inspected in the game. Exactly 22 describe a dilemma. The Red Crown can take two routes to a decision, so the word appears twice there. A ready counter can also lead straight to an event. The Field of the Restless Dead tells the owner when the danger arrives without promising a choice.

## How the checks were run

- **Campaign.** The game and Proton profile ran in a separate directory. A test script placed the buildings in a disposable Nagash campaign, selected towns, set up counters and recorded the text and dimensions of the actual settlement tooltips. The gallery shows the normal opening state for each building. Camera locations are illustrative. They do not establish where a building can appear.
- **Staged events.** For the wider set of tests a temporary copy of the pack exposed the campaign functions to the test script. This made it possible to advance specific checks, supply battle and recruitment inputs and reach later forms without waiting for random discoveries. The tests used real in-game buildings and UI. Where a phase was set directly, the screenshot verifies the notice in that phase. The pack tests cover the route to it.
- **Ordinary controls.** The timed demands used the end-turn button and in-game choices after loading the staged r2.2 save. The final save and reload used the candidate on its own.
- **Scope.** No full-length campaign, multiplayer, other languages or compatibility suite. The checks did not play every tactical battle, wait for all 47 discoveries or visit every faction branch in the game. The Vampire Counts’ branch at 4/4, for example, was exercised in the Lua tests. The Barrow screenshot shows its staged final form.

## Existing save and deadlines

The [archived r2.2 pack](../../../dist-preview/r2.2/uncapped_unusual_locations.pack) matched [its release record](../../../workshop/r2.2/release.json). A separate script placed six sites and set both timers four turns into their five-turn waits. The r2.2 save was loaded directly into the candidate tests. Switching towns and reopening the panel showed each town’s own progress.

| Settlement | Expected on load | Observed |
| --- | --- | --- |
| Black Pyramid of Nagash | One turn left and an early route | [Next turn or a successful defence](states/upgrade-muster.webp), still there [on returning](states/back-muster.webp) |
| Altdorf | Four idle turns | [4/5 with reset instructions](states/upgrade-workshop.webp) |
| Ubersreik | Two flasks | [2/3 and the regional battle rule](states/upgrade-coach.webp) |
| Eilhart | Decision pending | [3/3 and a waiting decision](states/upgrade-pending.webp) |
| Grunburg | Spent uprising | [Only the investigation remains](states/upgrade-spent.webp) |
| Marienburg | Two joints | [2/3 and the first feast](states/upgrade-kitchen.webp) |

After ending turn one, [Pay Parade](states/pay-parade.webp) and [Idle Hands](states/idle-hands.webp) both opened on turn two. Paying 2,000 and 1,000 gold respectively left [the permanent company](states/permanent.webp) and [the endowed Workshop](states/booked.webp) with no further deadlines.

## Staged checks in the running game

The [selected campaign observations](observations.txt) include the trigger states, staged rolls and army check.

| Test | Expected | Observed |
| --- | --- | --- |
| Early Muster | Only a successful settlement defence should bring pay day forward. | The battle handler received a lost defence, a field win and a successful defence with no turns elapsed. Only the third opened [Pay Parade](states/early.webp). Dismissing the company closed the site. |
| Workshop deadline | Artillery completing on day five resets the count before the delayed demand. | The recruitment handler received a staged artillery completion for the local Lord between the turn check and its callback. [0/5](states/workshop-reset.webp) and no pending demand afterwards. |
| Akshina | One eligible Lord can receive Assassin Training in either position. | Nagash gained the trait on the tenth staged field check. After removing the trait for the test and joining the garrison he gained it on the first check there. The automated test verifies the actual 5% and 20% arguments, including failed rolls and stopping once trained. Two successes alone cannot measure the odds. |
| Last Loaf | The condition activates at +25 and the window belongs to the accepted offer. | The row was grey at [+24](states/loaf-24.webp) and yellow at [+25](states/loaf-25.webp). Accepting changed it to [10–20 turns after acceptance](states/free.webp). The actual date and benefactor stayed hidden. |
| Kitchen | Count wounded turns, hold the count when two units are waiting and resume with space. | A Spirit Host at 62% strength in Carroburg with its pastures supplied the wounded army. Staged turn checks brought the [first feast](states/cooking-3.webp) and [first waiting unit](states/cooking-6.webp). A further turn at [2/2](states/cooking-full.webp) left cooking paused at zero. Freeing one place in the test restored [1/3](states/cooking-back.webp) on the next check. |
| Field of the Restless Dead | The automatic event follows the fourth regiment. | Checks one to four mustered four regiments. Check five closed the site and [raised a hostile army](states/rising.webp) of 15 units including a Master Necromancer. |
| Warshrine | An eligible Lord’s visit counts only after three destroyed field armies. | The end-turn handler with Nagash present left [2/3](states/shrine-2.webp) alone. At [3/3](states/shrine-3.webp) the objective changed. The same handler recorded Nagash and [a pending answer](states/shrine-pending.webp). |
| Cauldron | The demand activates at 50 Nurgle corruption. | The condition was grey at [49](states/fever-49.webp). The Last Ladle appeared at [50](states/fever-50.webp) and [51](states/fever-51.webp). Selecting the cure at 50 produced a [Plague Hospital](states/hospital.webp). Cultivating at 51 produced the strain. |

## Gallery and UI

At 2560 × 1440 with UI scale 1.6 all 47 titles matched. The native tooltip and its icon fit inside each capture. The [observed effect rows](screen-text.txt) list the main notices and conditional headings without the game’s colour tags. Grey and active rows are both included. Native unit cards, flavour text and eye details are best read in the images or the game. The [offline checks](gallery.txt) covered the launcher, 47 unique images, links, buttons, keyboard navigation, small screens and the portable archive.

The second pass used the same resolution at 1.4. The long text, conditional headings and garrisons remained visible. Compare [the Roost](states/small-roost.webp), [Long Range Waaagh!](states/small-waaagh.webp), [the Menagerie](states/small-zoo.webp), [Workshop](states/small-workshop.webp), [Akshina](states/small-akshina.webp), [Exchange](states/small-exchange.webp), [Muster](states/small-muster.webp), [Coach](states/small-coach.webp), [Proving Ground](states/small-range.webp), [Bell](states/small-bell.webp), [Encampment](states/small-pilgrims.webp) and [Warshrine](states/small-warshrine.webp).

## Automated comparisons

[236 expanded checks](preview.txt) and [17 original checks](original.txt) passed. Two builds compared byte for byte. The expanded tests decoded 324 building records, including 277 later forms and price variants, and verified the decision rows against the 22 sites in the dilemma catalogue. They also exercised all nine charters and checked the three Untainted reductions. The comparison with r2.2 excludes the presentation code, display effects and discovery text. Gameplay scripts, other tables, choice text, art and save definitions matched.

The gallery and wider staged checks preceded a final fix to the active colour of an already triggered notice. That fix affected pending decisions and the defence objective. No opening row, gameplay condition or underlying probability changed.

| Pack | Bytes | SHA-256 |
| --- | ---: | --- |
| Released r2.2 | 9,302,189 | `a64a1f2511f2e1a5359f9a6b4034c0e798cb75ee7396f0d45095be27ea02ca6d` |
| Released r2.3 | 9,310,049 | `5a440d7809892882a4e596f5915b3034c10e06211e1e197675a7fd66986145bf` |

## One correction found during inspection

A defence could look inactive if Control or corruption changed after the Prophet of Doom’s dilemma. The game greyed the whole row, including its red text. The corrected display treats the pending decision and the active defence as current objectives. Under the same 60 Control and 25 total corruption, the [unmet condition](states/prophet-before.webp) was grey, the [waiting choice](states/prophet-pending.webp) was yellow and the [invasion warning](states/invasion.webp) was red. These checks used the final unmodified pack with a separate staging script. The regression test also covers the wait for an army to spawn.

## Final save and reload

The [two launch records](clean-run.txt) show the pack hash and enabled mod. Both processes ran without the test pack. The only additional script in either mod log, compared with the game’s own data_script.pack, was Unusual Locations Uncapped.

1. Loaded the disposable campaign with the Black Coach at the Black Pyramid of Nagash. The [building before saving](states/clean-before.webp) showed 2/3 flasks, one per battle in this region and a dilemma on the third.
2. Made a new in-game quick save. Closed the game and [restarted it](states/reloading.webp) from a byte-identical copy of that save.
3. Reopened the settlement and its Unusual Location tab. The [building after reloading](states/clean-reload.webp) showed the same 2/3 counter, trigger, garrison and corruption. No decision opened from hovering.

## All 47 starting buildings

Each name opens its full in-game tooltip. Later states include spoilers.

| # | Starting tooltip | Dilemma | What the building showed | Further checks |
| ---: | --- | :---: | --- | --- |
| 1 | [The False Beacon](../../../workshop/r2.3/gallery/ulu-tooltip-01.png) | No | All armies afloat, including your own. No event promise. |  |
| 2 | [The Last Loaf](../../../workshop/r2.3/gallery/ulu-tooltip-02.png) | Yes | The +25 condition changed colour. The retained site dates the 10–20 turns from acceptance. | [+24](states/loaf-24.webp) · [+25](states/loaf-25.webp) · [Kept](states/free.webp) |
| 3 | [The Carrion Exchange](../../../workshop/r2.3/gallery/ulu-tooltip-03.png) | Yes | The third wagon and the last ruin are both named. The eye covers leaving empty. | [Wagons](states/wagons.webp) |
| 4 | [The Crooked Observatory](../../../workshop/r2.3/gallery/ulu-tooltip-04.png) | No | The 3% risk and the 50 corruption bonus appear separately. |  |
| 5 | [The Lantern Road](../../../workshop/r2.3/gallery/ulu-tooltip-05.png) | Yes | Arrival and presence at turn start are covered. After the choice only the two-turn departure rule remains. | [Road](states/road.webp) |
| 6 | [The Second Muster](../../../workshop/r2.3/gallery/ulu-tooltip-06.png) | Yes | The site counted down to next turn. The early defence also opened Pay Parade. The paid company lost both prompts. | [5 turns](states/muster-start.webp) · [1 turn](states/upgrade-muster.webp) · [Early](states/early.webp) · [Pay parade](states/pay-parade.webp) · [Permanent](states/permanent.webp) |
| 7 | [Shrine of Stromfels](../../../workshop/r2.3/gallery/ulu-tooltip-07.png) | No | One Lord is chosen at random. The eye explains the wait for an eligible Lord. |  |
| 8 | [A Gnoblar Scrapheap](../../../workshop/r2.3/gallery/ulu-tooltip-08.png) | No | The starting 2% and one-point increase appear together. At 100% the next check built the launcher and removed the roll. | [100%](states/scrap-100.webp) · [Launcher](states/launcher.webp) |
| 9 | [The Black Coach](../../../workshop/r2.3/gallery/ulu-tooltip-09.png) | Yes | The local third battle is explicit. Both outcomes lost the counter. | [Coach 2](states/coach-2.webp) · [Retinue](states/retinue.webp) · [Remains](states/remains.webp) |
| 10 | [Red Crown Encampment](../../../workshop/r2.3/gallery/ulu-tooltip-10.png) | Yes | A spent camp kept only the Hero route. An investigation replaced the remaining prompt. | [Crown](states/crown.webp) · [Spent](states/spent.webp) · [Investigation](states/investigation.webp) |
| 11 | [Clan Moulder Breeding Pits](../../../workshop/r2.3/gallery/ulu-tooltip-11.png) | No | The 100 corruption warning covers all armies outside settlements, including immune ones. | [99](states/pits-99.webp) · [100](states/pits-100.webp) |
| 12 | [Mad Cap Mushroom Caverns](../../../workshop/r2.3/gallery/ulu-tooltip-12.png) | Yes | The four surplus heading names the decision. It changed from inactive at three to active at four and five. | [3](states/caps-3.webp) · [4](states/caps-4.webp) · [5](states/caps-5.webp) |
| 13 | [The Moon Empress’s Roost](../../../workshop/r2.3/gallery/ulu-tooltip-13.png) | No | The text gives a single 1% roll per turn, a single enemy Hero and the sack condition. |  |
| 14 | [A Garden of Morr](../../../workshop/r2.3/gallery/ulu-tooltip-14.png) | No | The ordinary owner sees the sealed graves and Knights of Morr. No event prompt. |  |
| 15 | [A Cult of Sotek Sacrificial Pit](../../../workshop/r2.3/gallery/ulu-tooltip-15.png) | No | The Skaven defeat rule survives the last cohort. The garrison stops growing. | [2/3](states/sotek2.webp) · [3/3](states/sotek3.webp) |
| 16 | [A Dwarfen Engineers’ Workshop](../../../workshop/r2.3/gallery/ulu-tooltip-16.png) | Yes | The idle count, provincial reset and demand at five appeared. The paid Workshop stopped counting. | [0/5](states/workshop-start.webp) · [4/5](states/workshop-4.webp) · [Reset](states/workshop-reset.webp) · [Idle hands](states/idle-hands.webp) · [Permanent](states/booked.webp) |
| 17 | [An Akshina Safe House](../../../workshop/r2.3/gallery/ulu-tooltip-17.png) | No | The building gives a separate chance for each Lord and both percentages. |  |
| 18 | [A Temple of Manann](../../../workshop/r2.3/gallery/ulu-tooltip-18.png) | No | Local and adjoining seas, sack and loss of the port are covered. |  |
| 19 | [A Blood Dragon’s Challenge](../../../workshop/r2.3/gallery/ulu-tooltip-19.png) | Yes | The invitation became a battle objective. | [Duel](states/duel.webp) |
| 20 | [A Troupe of Wardancers](../../../workshop/r2.3/gallery/ulu-tooltip-20.png) | No | The first defence ends the visit. No expiry appears. |  |
| 21 | [A Forgotten Cask of Bugman’s XXXXXX](../../../workshop/r2.3/gallery/ulu-tooltip-21.png) | Yes | The Lord’s end-turn visit leads to a decision next turn. |  |
| 22 | [A Slayer’s Last Stand](../../../workshop/r2.3/gallery/ulu-tooltip-22.png) | No | The victory warning became an active hunt. | [Hunt](states/hunt.webp) |
| 23 | [A Stranded Dwarfen Gyrocopter](../../../workshop/r2.3/gallery/ulu-tooltip-23.png) | No | Three ways to get airborne. Collection displayed the last turn, then cleared. | [Collection](states/flight.webp) · [Expired](states/flight-end.webp) |
| 24 | [The Abandoned Menagerie](../../../workshop/r2.3/gallery/ulu-tooltip-24.png) | No | At −51, −50, −1 and 0 Control the live risk read 25%, 10%, 10% and safe. | [−51](states/zoo-51.webp) · [−50](states/zoo-50.webp) · [−1](states/zoo-1.webp) · [0](states/zoo0.webp) |
| 25 | [The Pigeon Loft](../../../workshop/r2.3/gallery/ulu-tooltip-25.png) | No | One siege check with both outcomes. A sack closes the loft. |  |
| 26 | [The Halfling’s Kitchen](../../../workshop/r2.3/gallery/ulu-tooltip-26.png) | No | The first feast and later cycles have separate wording. Capacity pauses cooking and making space restores the trigger. | [2/3](states/cooking-2.webp) · [First feast](states/cooking-3.webp) · [Next feast](states/cooking-6.webp) · [Full](states/cooking-full.webp) · [Resumed](states/cooking-back.webp) |
| 27 | [The Unpaid Toll](../../../workshop/r2.3/gallery/ulu-tooltip-27.png) | Yes | The 40% deduction, running total and 2,000 target appear together with the refund condition. | [1,999 gold](states/paid.webp) |
| 28 | [A Misplaced Plaque of the Old Ones](../../../workshop/r2.3/gallery/ulu-tooltip-28.png) | Yes | The third technology brings a choice. A pending decision replaced the trigger. | [2/3](states/learned.webp) · [Pending](states/upgrade-pending.webp) |
| 29 | [The Sleeping Guardians](../../../workshop/r2.3/gallery/ulu-tooltip-29.png) | No | Intact walls, defence and restrictions on sallying are visible. |  |
| 30 | [A Squig Infestation](../../../workshop/r2.3/gallery/ulu-tooltip-30.png) | No | The brood count replaced the interval with a full warning at three. Once per siege remained. | [Broods](states/broods.webp) |
| 31 | [The Thirteenth Bell](../../../workshop/r2.3/gallery/ulu-tooltip-31.png) | No | The twelfth toll still leaves the last toll gated by 100 corruption. Price and income both moved. | [99](states/bell-12-99.webp) · [100](states/bell-12-100.webp) |
| 32 | [The Prophet of Doom](../../../workshop/r2.3/gallery/ulu-tooltip-32.png) | Yes | Both requirements share a heading. The invasion replaced it with a defence objective, then the shrine cleared it. | [Zeal](states/zeal.webp) · [Frenzy](states/frenzy.webp) · [Invasion](states/invasion.webp) · [Order](states/order.webp) |
| 33 | [A Wyvern’s Nest](../../../workshop/r2.3/gallery/ulu-tooltip-33.png) | Yes | Victories here or in an adjacent province hatch eggs. The third-hatch decision remains through both intermediate stages. | [Chick](states/chick.webp) · [Pair](states/pair.webp) |
| 34 | [A Stranded Steam Tank](../../../workshop/r2.3/gallery/ulu-tooltip-34.png) | Yes | Two cavalry or chariot units must be in one army. The visit prompt disappeared afterwards. | [Blockhouse](states/blockhouse.webp) |
| 35 | [The Frozen Mammoth](../../../workshop/r2.3/gallery/ulu-tooltip-35.png) | No | A battle involving artillery on either side breaks the ice. Thawing removed the prompt. | [Thaw](states/thaw.webp) |
| 36 | [A Doom Diver Proving Ground](../../../workshop/r2.3/gallery/ulu-tooltip-36.png) | Yes | Artillery must end the turn in the settlement. The longer training effects replaced the prompt. | [Long Range Waaagh!](states/waaagh.webp) |
| 37 | [The Relic of Saint Someone](../../../workshop/r2.3/gallery/ulu-tooltip-37.png) | Yes | The three visiting cultures, non-player restriction and religious building requirement appear together. |  |
| 38 | [A Field of the Restless Dead](../../../workshop/r2.3/gallery/ulu-tooltip-38.png) | No | At four regiments the warning switched to next turn. Nagash faced a hostile army. The alternative owner branch was exercised with simulated interfaces. | [1/4](states/field1.webp) · [2/4](states/field2.webp) · [3/4](states/field3.webp) · [4/4](states/field4.webp) · [Rising](states/rising.webp) · [Barrow](states/barrow.webp) |
| 39 | [A Shrine to the Great Maw](../../../workshop/r2.3/gallery/ulu-tooltip-39.png) | No | The one-off notices retired. The repeat feast and surplus remained visible. | [Six](states/maw6.webp) · [Surplus](states/maw12.webp) |
| 40 | [A Deserted Slave Market](../../../workshop/r2.3/gallery/ulu-tooltip-40.png) | Yes | The initial victory objective changed to the visit required for a stranded convoy. | [Convoy](states/convoy.webp) |
| 41 | [A Pilgrims’ Encampment](../../../workshop/r2.3/gallery/ulu-tooltip-41.png) | No | The defence and Grail Knight routes are visible. The Chapel kept its green −2 and lost the trigger. | [Chapel](states/chapel.webp) |
| 42 | [An Abandoned Plague Cauldron](../../../workshop/r2.3/gallery/ulu-tooltip-42.png) | Yes | The local spread weighting and the 50 Nurgle corruption threshold are separate. The Last Ladle opened at 50 and 51. | [49](states/fever-49.webp) · [50](states/fever-50.webp) · [51](states/fever-51.webp) · [Hospital](states/hospital.webp) |
| 43 | [A Greenskin Fightin’ Pit](../../../workshop/r2.3/gallery/ulu-tooltip-43.png) | No | The first champion notice disappeared. The three-recruit cycle remained. | [2/3](states/pit2.webp) · [Restart](states/pit0.webp) |
| 44 | [A Burnt-out Witch Hunter’s Residence](../../../workshop/r2.3/gallery/ulu-tooltip-44.png) | Yes | The Hero requirement and one-off experience award cleared on transformation. | [Residence](states/residence.webp) · [Chapter](states/chapter.webp) |
| 45 | [A Skaven Burrow Collapse](../../../workshop/r2.3/gallery/ulu-tooltip-45.png) | No | The +30 per destroyed Under-City and hostile army at 100 are explicit. |  |
| 46 | [A Refugee Quarter](../../../workshop/r2.3/gallery/ulu-tooltip-46.png) | Yes | The upgrade, maximum tier and resettlement routes are visible. All nine charters were checked in the pack. The Lizardmen Quarter has green −8. | [Lizardmen](states/charter_lzd.webp) |
| 47 | [A Deserted Chaos Warshrine](../../../workshop/r2.3/gallery/ulu-tooltip-47.png) | Yes | At 3/3 the Lord’s visit replaced the army objective. The eligible Lord registered the decision at turn end. | [2/3](states/shrine-2.webp) · [3/3](states/shrine-3.webp) · [Pending](states/shrine-pending.webp) |
