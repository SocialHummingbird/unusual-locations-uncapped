# A Blood Dragon’s Challenge

We tested the local preview in Immortal Empires as Reikland on 30 December 2026. We used an isolated profile at 2560 × 1440 and the previous preview with the changes to locations 12–18. All the captures below are from Altdorf.

| UI scale | Discovery | Three turns | Two turns | Next turn | No Lord present | Demolition |
| --- | --- | --- | --- | --- | --- | --- |
| 140% | [Incident](140/discovery.png) | [Building](140/dragon.png) | [Two](140/two.png) | [One](140/one.png) | [Waiting](140/waiting.png) | [5,000 gold](140/price.png) |
| 160% | [Incident](160/discovery.png) | [Building](160/dragon.png) | [Two](160/two.png) | [One](160/one.png) | [Waiting](160/waiting.png) | [5,000 gold](160/price.png) |

The discovery and building use the same two sentences about the last Count. The first effect stays red and the countdown stays yellow. Neither line has an eye. The building gives the timing and Lord requirement without revealing the event.

## Finding the crossing

The search still opens on turn 15 for any race. It checks the 17 named regions and provinces whose keys end in `_pass` (six in Immortal Empires). The region needs a free slot and one of the owner’s Lords leading an army. A discovery on turn 15 first allows the event on turn 18.

We called the [registered search in the game](search.txt) with the turn and occupied slots set for each case. It made no roll on turn 14 or with every candidate blocked on turn 15. Altdorf, Grunburg and Marienburg qualified. Eilhart and Helmgart did not. The three candidates shared one 5% roll, which failed. We placed the site by script for the campaign tests.

We made a separate [character check](presence.tsv) in Altdorf. With all field armies gone, a Gold Wizard and the settlement’s garrison commander failed the requirement. Adding a Witch Hunter still left the region ineligible. We staged a due Challenge, ran the Hero’s arrival and replayed the turn check. No offer appeared. Creating a new army under Lord 1526 in the region immediately opened the choice without a garrison order.

## Three normal turn changes

We placed the Challenge on turn one in the earlier preview, saved and loaded that save in the new build. The opening date stayed at one. We played through turns two, three and four using End Turn, with additional Lords and scripted moves to control who was in Altdorf. We repeated the movement callback on entry to check for duplicate choices.

| Turn | What happened | Movement points | Event |
| --- | --- | --- | --- |
| 1 | Karl Franz was in Altdorf when the Challenge appeared | 2,518 | Three turns left |
| 2 | Karl Franz started in Altdorf. Lord 1066 arrived from Grunburg and left again | 1,468 for Karl Franz, 2,625 for the visitor before and after entry | Two turns left |
| 3 | Karl Franz started in Altdorf and moved to Eilhart | 1,468 on both sides of the border | Next turn |
| 4 | No qualifying Lord started in Altdorf. Karl Franz returned later | 2,518 in Eilhart and on return | One offer on arrival |

The −50% modifier applies to base movement. The total includes other bonuses. Crossing the border during a turn did not recalculate that turn’s allowance. Demolition and payment removed the modifier immediately and left the current allowance as assigned. The [movement readings](movement.tsv) include the separate armies and the toll applied to each.

The 140% test loaded the turn two save, removed the site and then placed a fresh one. We adjusted its discovery date to capture the remaining states. After a deferral we played through a normal turn change with two Lords in Altdorf. Both had the −50% modifier and the game offered one decision.

## The Gauntlet or the Purse

| UI scale | Below 2,500 gold | After asking for time | With enough gold | Accepted duel | Victory | Eye | Demolition |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 140% | [Choice](140/poor.png) | [Next turn](140/deferred.png) | [Choice](140/dilemma.png) | [Objective](140/duel.png) | [Keep](140/keep.png) | [Training](140/keep-detail1.png) | [1,250 gold](140/keep-price.png) |
| 160% | [Choice](160/poor.png) | [Next turn](160/deferred.png) | [Choice](160/dilemma.png) | [Objective](160/duel.png) | [Keep](160/keep.png) | [Training](160/keep-detail1.png) | [1,250 gold](160/keep-price.png) |

We set the treasury for the affordability tests and used the game’s choice and demolition buttons. Asking for time left 2,499 gold untouched. Another visit that turn did nothing. On turn five, the offer returned with 3,759 gold in the treasury. Paying left 1,259. In a separate test with exactly 2,500 gold, payment left zero. Neither payment produced a Keep.

| Action | Before | After | Cost |
| --- | ---: | ---: | ---: |
| Demolish during the countdown | 68,486 | 63,486 | 5,000 |
| Accept the duel | 60,000 | 60,000 | 0 |
| Demolish after losing a battle | 60,000 | 55,000 | 5,000 |
| Remove the Keep at 160% | 61,688 | 60,438 | 1,250 |
| Remove the Keep at 140% | 77,540 | 76,290 | 1,250 |

## Five campaign battles

Acceptance created [one hostile force](challenger.tsv) with a Blood Dragon Lord, one unit of Blood Knights and two units each of Black Knights, Grave Guard and Skeleton Warriors. We positioned the armies by script, adjusted the opposing forces to test victory and defeat, and forced the engagements. We used autoresolve for player battles. The [battle results](battles.tsv) come from the game’s battle completion callback.

* Two separate Reikland victories in Altdorf established one Keep each. The Challenge lines cleared, the toll ended and the garrison went from 16 to 17, adding a unit of Blood Knights (Lances).
* We reloaded the accepted duel. Force 1298 still had Lord 1629 and the same seven regiments. After a [defeat in Grunburg](160/defeat-result.webp), [the duel remained open](160/duel-lost.png).
* **Demolishing an accepted Challenge leaves the hostile army on the map.** We paid 5,000 gold, confirmed force 1298 was still hostile and defeated it with another army. The site stayed empty.
* The Empire Secessionists defeated a separate challenger in Eilhart. Reikland took no part. The Challenge closed without a Keep.

We read [Vampiric corruption from buildings](corruption.tsv) in two turn four saves. With the Keep, Altdorf contributed +8. After demolition it contributed −2. The difference was exactly +10. This measures the local building contribution before other sources affect the province total.

## Four orders for Swordsmen

We put [two identical local orders](orders.tsv) in Karl Franz’s queue on turn three, one before victory and one after. Both cost 375 gold. We supplied a barracks in Marienburg and shortened global recruitment for the comparison. We let all four orders complete over the normal turn change. Each regiment arrived at rank zero, with zero purchased effects.

| Unit | Order | Melee attack | Melee defence |
| --- | --- | ---: | ---: |
| 11141 | Altdorf before victory | 32 | 32 |
| 11142 | Altdorf after victory | 35 | 35 |
| 11143 | Marienburg after victory | 32 | 32 |
| 11144 | Global after victory | 32 | 32 |

We used [Unit Exchange](140/transfer.webp) to move unit 11142 from Karl Franz to Simon Hart. The regiment retained 35 attack and 35 defence after transfer, after demolition and on reloading both saves. The Keep save had one unit of Blood Knights and the training effect. The demolition save had neither. The [unit readings](training.tsv) follow all four regiments by their individual IDs.

## Saves and packed records

The [campaign readings](campaign.tsv) separate the earlier preview from the new pack. The opening turn, due date and mid-countdown save survived loading. We reloaded the empty region on the due turn and got a single choice when Karl Franz returned. A second earlier save already had an outstanding retry. We advanced the date for that check only. The retry stayed on the next turn and accepted payment once. The test for a queued decision and the wording while it is open also runs in the Lua suite.

For the separate outcomes we placed and backdated additional sites. Some of those tests have zero or negative discovery turns in the readings. We reloaded the early demolition and paid saves and replayed the owner turn and arrival checks five turns ahead. Both sites remained closed, with no toll.

The preview suite passed 450 checks and the base suite passed 17. Compared with the preceding local preview, 317 of 321 pack entries were byte-identical, including all 189 images. The four changed entries contain the campaign script, the Challenge’s building cost, both versions of the dilemma story and 11 English text changes. The Keep’s cost is now set independently and its packed building record stayed identical.

| Pack | SHA-256 |
| --- | --- |
| Earlier preview | `822a1c6846fddd3fa7b759468723c200a1e9c0c861ce7c7639c3052092a44d90` |
| Tested preview | `0a7c6e8c61942ed7bd1a89005fb546c8a2074cd287abdc4b0176050faf7c851b` |
