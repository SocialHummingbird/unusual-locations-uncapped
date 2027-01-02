# A Misplaced Plaque of the Old Ones

[Gallery image 28](site-28.png) · [r2.11 tooltip](../full-art/160/png/28-plaque.png) · [Campaign guide](../../README.md) · [Local preview pack](../../../dist-preview/uncapped_unusual_locations.pack)

The Plaque now shows its research bonus, what your discoveries have cost you in relations with the Lizardmen and how close you are to an event. The Gilded Table tracks the same technologies in the regional effects. At 0/3 the building explains the cost and the region shows only the counter. There’s no green +0.

## What the player sees

These are unscaled captures from Reikland in Immortal Empires at 2560 × 1440, Steam build 27229048. The discovery and full building fit without scrolling at both sizes. The effect rows have no additional eye text. The gallery uses only the discovery and starting building. The painting and icon are unchanged.

| UI scale | Discovery | Building | The Gilded Table |
| --- | --- | --- | --- |
| 140% | [Discovery](140/discovery.png) | [0/3](140/plaque.png) · [1/3](140/one.png) · [2/3](140/two.png) · [Decision pending](140/pending.png) | [0/3](140/region-plaque.png) · [1/3](140/region-one.png) · [2/3](140/region-two.png) · [3/3](140/region-pending.png) |
| 160% | [Discovery](160/discovery.png) | [0/3](160/plaque.png) · [1/3](160/one.png) · [2/3](160/two.png) · [Decision pending](160/pending.png) | [0/3](160/region-plaque.png) · [1/3](160/region-one.png) · [2/3](160/region-two.png) · [3/3](160/region-pending.png) |

## Where it can appear

From turn 10 there’s one 8% roll when the search reaches the Plaque and finds at least one eligible settlement. A successful roll selects one of them. The existing discovery limit and cooldown still apply.

The [placement checks](logs/placement.txt) used the campaign’s own search with controlled turn numbers, candidates and roll results. I transferred settlements to Reikland and made and broke a trade agreement with Hexoatl in a separate test save.

- Swamp Town and Pahuax in Lustria and Lashiek and Khemri in the Southlands all qualified without trade. These four together gave no roll on turn 9 and one on turn 10. The Lizardmen owners of Itza, Hexoatl and Chupayotl failed the faction check.
- Trading with Hexoatl qualified Altdorf, Marienburg and inland Middenheim. Grunburg, an inland minor settlement, never qualified. Helmgart passed the location check but already had a Pawnshop. Occupying and freeing the slot at Pahuax also excluded and restored it.
- Ending trade stopped Marienburg qualifying. The existing Plaque at Altdorf kept its progress and both modifiers.

## Research and relations

I used a separate game copy, profile, saves and test script. The matched trials start in Altdorf on turn 9 with 936 surplus research points. I staged the building a turn early for these measurements and paused unrelated AI activity. This isolates research from the discovery roll.

I chose State Troop Standards, Supply Wagons and Grain Silos in the technology panel and ended each turn normally. In the final preview I started the first technology before placing the Plaque. It counted on completion. In a separate trial a technology finished before the Plaque appeared left the counter at 0/3.

| Turn | Technologies finished | Surplus without the Plaque | Surplus with the Plaque | Plaque modifier to Lizardmen relations |
| --- | ---: | ---: | ---: | ---: |
| 9 | 0 | [936](160/tech-control0.png) | [936](160/tech-final0.png) | 0 |
| 10 | 1 | [753](160/tech-control1.png) | [793](160/tech-final1.png) | −10 |
| 11 | 2 | [570](160/tech-control2.png) | [650](160/tech-final2.png) | −20 |
| 12 | 3 | [387](160/tech-control3.png) | [507](160/tech-embassy.png) | −30 before answering |

**Research rate +40** raised the panel from 117 to 157. Each technology cost 300 points, leaving an extra 40 each turn and 120 after three turns. The third completion opens the event before you can reopen the panel. The last screenshot shows the surplus immediately after answering.

The modifier changed immediately. Itza and Hexoatl’s opinions moved gradually from −10 to −12.50, −16.875 and −22.65625. The values they were moving towards were −20, −30 and −40. Both held at −10 in the control. Middenland followed the same path with and without the Plaque.

## The Great Plan, Upside Down · spoilers

| UI scale | Dilemma | Skink Embassy | Waiting for the army | The Stolen Plaque | Text and dimensions |
| --- | --- | --- | --- | --- | --- |
| 140% | [Choices](140/choice.png) | [Garrison](140/embassy.png) | [Waiting](140/blocked.png) | [Building](140/study.png) | [Log](logs/140.txt) |
| 160% | [Choices](160/choice.png) | [Garrison](160/embassy.png) | [Waiting](160/blocked.png) | [Building](160/study.png) | [Log](logs/160.txt) |

**Give back the plaque.** Research returned to 117 and the −30 penalty was replaced by +40. The Embassy added two Chameleon Skinks. A single Skink Priest (Heavens) appeared on the campaign map at 521, 642, outside an army. The Priest remained after I removed the Embassy.

**We are still reading it.** Research stayed at 157. The expedition had a Saurus Oldblood, 6 Saurus Warriors (Shields), 2 Chameleon Skinks and 2 Stegadons. The building changed to The Stolen Plaque with −60 relations and no garrison. Karl Franz and the Altdorf garrison defeated the expedition in autoresolve. The penalty stayed at −60. The technology panel still showed 157 [after victory](160/tech-after-victory.png) and [after the fourth technology](160/tech-after-fourth.png). The decision and expedition did not repeat.

The [measurements](logs/research.tsv) and [campaign records](logs/campaign.txt) separate the building’s contribution from the overall diplomatic score. The control used r2.11 without a Plaque. Its recorded opinions are comparable, but the control’s separate modifier and target readings used the wrong accessor and are excluded. The first preview trial kept the Plaque. Its [initial](160/tech-preview0.png), [first](160/tech-preview1.png), [second](160/tech-preview2.png) and [third](160/tech-preview3.png) readings match the final trial’s surplus. The final trial returned it after the same three technologies. Both used the corrected diplomacy readings. The remaining pack changes between trials were the regional counter, removal of a green +0 and the explanation of the −60 penalty.

## Saves and interrupted events

I loaded r2.11 saves at 1/3 and 2/3. A repeat notification for the first technology and one from Itza left progress unchanged. The [retry checks](logs/retries.txt) used controlled research notifications and blocked placement in the test script. I held the popup for a save with the decision pending, then reloaded and took the choice on the next turn.

- The Embassy granted its defenders immediately when the Priest couldn’t be placed. Saving, reloading and ending the turn produced one Priest.
- With no space for the expedition the original building kept Research rate +40 and −30 relations. The event and decision prompts disappeared. After saving and reloading, the army appeared on the next turn. The penalty changed to −60 only then.
- Repeating the turn-start notification produced no second Priest or expedition.

I also loaded the [two settled r2.11 saves](logs/legacy.txt). Repeating turn start left the Embassy at two defenders and one Priest, and the Stolen Plaque at one expedition. I had staged the second save after the Embassy test, so its existing Priest predates that choice. The separate campaign trial above started without one. The [second autoresolve](160/victory.png) also left the diplomatic penalty in place. The [surplus after victory](160/tech-reloaded-victory.png) and [fourth completion](160/tech-fourth.png) matched the first trial. [Removing the building](160/stolen.png) cleared both modifiers.

## Demolition and ownership

The Remove button showed 375 gold for the [initial building](160/initial-cost.png), [unanswered decision](160/decision-cost.png), [delayed expedition](160/delayed-cost.png), [Embassy awaiting its Priest](160/hero-cost.png), [settled Embassy](160/embassy-cost.png) and [Stolen Plaque](160/study-cost.png). The [treasury checks](logs/removal.txt) record the charge and cleanup. Demolition cancelled outstanding decisions and blocked spawns. Restoring placement and repeating the checks left the slots free.

For [ownership changes](logs/transfers.txt), I staged six states individually and transferred each settlement to Middenland. Each lost its foreign building, defenders and regional effect. The Lizardmen modifier cleared for the former owner and the new owner gained none. Repeating the turn-start and research notifications produced no new Priest, expedition or decision. These were campaign transfers, without a siege.

## Build checks

The rebuilt preview matched the copy tested in game. The original and preview suites passed, including the campaign scripts, English text, native effects, defenders and save handling. The public GitHub index, Workshop gallery and r2.11 archive also passed their checks. The installed Workshop pack matched the archived release.

This was a single-player test. Discovery odds were checked through the search function. I didn’t estimate frequency from a long campaign or test multiplayer.
