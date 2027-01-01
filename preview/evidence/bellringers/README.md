# A Stranded Dwarfen Gyrocopter

Local Immortal Empires review, 1 January 2027. The tables below include the outcome of helping the pilot. The initial discovery, description and yellow objectives keep that outcome a surprise.

## In the game

| View | 140% | 160% |
| --- | --- | --- |
| Discovery | [Altdorf](140/discovery.png) | [Altdorf](160/discovery.png) |
| The Bell Tower | [Two ways to help](140/gyro.png) | [Two ways to help](160/gyro.png) |
| A Slight Rattle | [Incident](140/event.png) | [Incident](160/event.png) |
| Gyrocopter Landing Ground | [The Airfield](140/airfield.png) | [The Airfield](160/airfield.png) |
| Recruitment detail | [Eye](140/airfield-detail1.png) | [Eye](160/airfield-detail1.png) |
| Regiments of Renown | [Marienburg](140/marienburg.webp) | [Marienburg with Recruitment Uncapped](160/recruitment.webp) |
| The Bellringers at Grunburg | [Battle and stat card](140/ulu-ror-23.png) | [Battle and stat card](160/ulu-ror-23.png) |

The campaigns used isolated copies of Reikland and Karaz-a-Karak saves at 2560 × 1440. A separate test pack staged positions, troops, cash and buildings, skipped other factions’ turns and recorded game state. The visits to the recruitment panel, repair orders, battle actions and demolition clicks used the game UI. The discovery was opened deliberately to photograph it at both scales. The artillery end turn produced the incident in both runs.

## When to look for the pilot

Thorgrim fought the Bloody Spearz at Karaz-a-Karak on turn 1. Only the [reinforcing army](140/prebattle.webp) brought Brimstone Gyrocopters. Thorgrim had a Gyrobomber. The game recorded the region on turn 1.

On each real campaign turn the test called the registered search with the host marked occupied and again with it free. The adjacent Varenka Hills had no qualifying record. The occupied call never rolled. When open, the first roll occurred on turn 5 and succeeded. Turn 10 still rolled, and the date had expired on turn 11. The test left the result unspent to check the whole window, then placed the location separately. See the [battle rosters and search trace](logs/window.txt).

## Getting the pilot airborne

At Karaz-a-Karak the Sparring Chamber started at 55% health. [Ordering repairs](140/repair-order.webp) cost 383 gold. Cancelling refunded the money and kept the tower. Completing the second order changed the location on turn 12. The [Dwarf panel](140/dwarf-pool.webp) showed a single regiment. [Thorgrim hired it](140/dwarf-pool-hired.webp) at rank 9 for 1,000 gold.

With no Lord in Altdorf, ordering [Fields](160/farm-queued.webp) cost 750 gold. Cancelling refunded all 750 and left the tower intact. Completing the order triggered the event on the next turn. For a separate upgrade check the probe removed the unused Landing Ground, confirmed the recruitment lock and staged another tower. The [farm upgrade](160/upgrade-done.webp) activated it on completion.

In a third staged tower, a [full 20-unit army](160/full-result.webp) with a Mortar ended its turn in Altdorf while a Weaving House finished construction. The incident listener recorded one call. The army stayed full, and the pool contained one entry. In a separate run the Mortar passed through and ended in Grunburg. That left the tower intact. See the [construction and movement trace](logs/triggers.txt). For this test, staging fresh towers bypassed the normal limit on discovering the same location again.

Karl Franz ended his first turn outside Altdorf with a Mortar. On turn 2 the new panel offered The Bellringers to a different Lord at Marienburg. [Hiring it](140/marienburg-hired.webp) took the treasury from 118,486 to 117,486. The [second offer was blocked](140/limit.webp). The base upkeep is 250. The test campaigns displayed 258 in Reikland and 253 for the Dwarfs after modifiers.

With Recruitment Uncapped enabled, the offer was still available on turn 8. [Hiring](160/recruitment-hired.webp) cost 1,000 gold. After disbandment the panel showed [ten turns](160/ten-left.webp), then [one turn](160/one-left.webp) on turn 17. [Reloading turn 17](160/reloaded.webp) preserved the lock. The regiment [returned on turn 18](160/available.webp) in both runs. [Hiring the replacement](160/replacement.webp) cost 1,000 gold again. See the [recruitment trace](logs/recruitment.txt). COUNT is the number of pool records. RIGHTS is the scripted capacity adjustment, so 0 leaves the normal allowance intact and −1 withdraws it.

In a separate copy of turn 8, a weakened squadron and its [army were destroyed](160/defeat.webp) in an autoresolved defeat. The panel showed [ten turns to replace it](160/battle-loss.webp). We transferred the city away and returned it. The right stayed withdrawn. Even after deliberately staging another completed source, [the same ten turns remained](160/restored-source.webp). See the [defeat and transfer trace](logs/defeat.txt).

## Who gets the bombing runs

| Battle | The Bell Tower | Gyrocopter Landing Ground |
| --- | --- | --- |
| Altdorf, garrison alone | [2 calls](160/tower-card.webp) | [2 calls](160/field-card.webp) |
| Grunburg, field army in the same province | [No calls](160/unrepaired-field.webp) | [2 calls](160/ulu-ror-23.png) |

Both sieges used the same 16-unit garrison. The test sent a Chaos army against the city, entered manual defence and checked the active ability. The first siege session ended during deployment. A repeat run with Recruitment Uncapped confirmed the tower allowance. The completed building was tested separately.

In the final build, clicking demolish on [The Bell Tower](160/tower-price.png) in [Altdorf](160/tower-price.webp) reduced the treasury from 117,000 to 116,000. Removing [the Landing Ground](160/field-price.png) took 134,566 to 133,566. The building charge and recruitment right disappeared. The hired rank 9 regiment remained with its army. The [building trace](logs/buildings.txt) includes the two scopes, armies, prices and deductions. Where two costs appear, the first belongs to Altdorf and the second to a different location.

## What stays with the crew

At Grunburg, in the same province as the Landing Ground, the same army had both [rank 9 Brimstone Gyrocopters](140/base.webp) and [rank 9 Bellringers](140/regiment.webp). Both had 12 aircraft. The card displayed 15 and 12 volleys respectively, corresponding to 60 and 48 rounds per aircraft. The Bellringers use the original bomb payload with a separate four-use activation.

In a manual battle the regiment [spent its fourth drop](140/drop4.webp) while the army still had two calls. After [aiming the first strike](140/army1.webp), its successful cast left one call. Once it recharged, the second left [both counters empty](140/both-spent.webp). The [battle trace](logs/battle.txt) records the two counters separately. The combat tests checked abilities and deployment without requiring a battle win.

A Greenskin Lord was moved from the World's Edge Archway through the Varenka Hills to Karaz-a-Karak and back. Calling the registered movement listener at each stop recorded 0, 1, 1 and 0 requests to reveal that Lord. Transferring the city to the Greenskins withdrew the rank bonus, capacity and scouting. Returning it to Thorgrim did not restore the lost location. [At the Varenka Hills](140/out-after-loss.webp) his surviving rank 9 crew still had four drops and no army strike. See the [Dwarf campaign trace](logs/dwarfs.txt).

## Existing campaigns

Three [older save tests](logs/saves.txt) used the preview from immediately before this review. A tower loaded without a reward. An outstanding reservation in a full army lost its countdown, and making room on the next turn did not deliver a free unit. The previously delivered ordinary unit remained at rank 0. Both completed sites had a single pool record. Loading a newer save preserved the hired regiment and its rank.

## Reproducing the checks

Run these from the mod directory with the installed game data available.

```sh
python -B preview/build_preview.py
python -B tests/check.py
python -B preview/check_preview.py
python -B art/check_full.py
python -B workshop/bellringers_gallery.py
```

The base suite reported 17 passes, the expanded suite 494 and the art audit 5. The Lua tests simulate both battle sides, a missing aircraft, the ordinary, Brimstone, Grudge Settler and Malakai variants, a Gyrobomber alone, a foreign carrier, repeated battles, multiple candidates, duplicate notices and a delayed transformation across a reload. They also cover old hiring controls, the Caskguard and the independent Slayer history. These cases supplement the live play above.

The pack comparison reconstructs the previous preview byte for byte. Earlier captures used a build that differed from the final one only in the two demolition figures. WH3 charged a quarter of each 1,000 entry. Setting both database values to 4,000 yielded the two verified payments above.

| Local build | SHA-256 |
| --- | --- |
| Previous preview | `bee317f50396f68afa27e5ee5f1dca19de0e06db6ce9b98f1739e0722a989c83` |
| Before the price correction | `9995242bba8af563ffa7e07c85f749f10ad7def12d63cf5dfcce5878e1ef3d94` |
| Final preview | `22e4bac57f2865eaccea8aea1f9a0014b8b0c125bbef10f8847ea20f15d90da3` |

The [card and direct references](../../../art/bellringers/README.md) accompany the existing location art. The [offline gallery](../../../workshop/r2.11/preview.html#slide-31) begins with the launcher image and contains 84 slides. The Bell Tower is slide 31 and The Bellringers follow on slide 32. The gallery command creates a local review and leaves the published gallery alone.
