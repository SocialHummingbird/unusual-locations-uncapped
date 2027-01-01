# A Dwarfen Engineers’ Workshop

Immortal Empires · Reikland · Altdorf · 29 December 2026

| UI scale | Discovery | After recruitment | One turn left | Deferred decision | Endowed | Demolition |
| --- | --- | --- | --- | --- | --- | --- |
| 140% | [Altdorf](140/discovery.png) | [0/5](140/workshop.png) | [4/5](140/idle4.png) | [Pending](140/pending.png) | [Guild](140/guild.png) | [750 gold](140/price.png) |
| 160% | [Altdorf](160/discovery.png) | [0/5](160/workshop.png) | [4/5](160/idle4.png) | [Pending](160/pending.png) | [Guild](160/guild.png) | [750 gold](160/price.png) |

| UI scale | Which orders count? | Lord’s bonus | While waiting | After endowment | Idle Hands below 3,000 | Idle Hands from 3,000 |
| --- | --- | --- | --- | --- | --- | --- |
| 140% | [Counter](140/workshop-detail2.png) | [Workshop](140/workshop-detail1.png) | [Prompt](140/pending-detail1.png) | [Guild](140/guild-detail1.png) | [Ask for time](140/hands-short.png) | [Endow](140/hands.png) |
| 160% | [Counter](160/workshop-detail2.png) | [Workshop](160/workshop-detail1.png) | [Prompt](160/pending-detail1.png) | [Guild](160/guild-detail1.png) | [Ask for time](160/hands-short.png) | [Endow](160/hands.png) |

At both scales the discovery fits without scrolling. The building shows the three green bonuses once each, with the yellow counter last while active. The eye details fit and both versions of the dilemma leave room below the choices. The discovery and building give away neither the price nor the choices.

## The fifth turn

[Recruitment log](recruitment.tsv)

We used the same save at 4/5 for each order. Placing an order left the counter at four. The artillery tests used Karl Franz in the field for local recruitment and in Altdorf for global recruitment.

| Order | Result when the turn began |
| --- | --- |
| [Local Mortars](160/local-queue.webp) | [0/5](160/workshop.png), rank 4, no demand |
| [Global Mortars](160/global-queue.webp) | [0/5](160/global.png), rank 0, no demand |
| Cancelled Mortars, then [local Swordsmen](140/swordsmen.webp) | The 650 gold refund restored the original balance. Only Swordsmen arrived, and [Idle Hands](140/hands-short.png) opened. |

At 140% we hovered over the pending line after deferring. Only the Lord’s bonus still had an eye. The pending line had no secondary tooltip. Ordering a local Mortar left the decision pending. When the unit arrived at rank four, the decision cleared and the [counter and eye](140/workshop-detail2.png) returned at 0/5.

## The garrison and the two Lords

[Mortar readings](mortars.tsv) · [Character records](lords.tsv)

Rudiger Brukert gained [Dwarfen Tuition](160/tuition.webp) on first recruitment. His Mortar began with 22 rounds, 399 range and a 17.1-second reload. Moving him into Altdorf raised ammunition to 44. Karl Franz was outside the settlement in the same region.

| Mortar | Before the exchange | After the exchange |
| --- | --- | --- |
| 564, Karl’s starting unit | Karl, 22 rounds, 380 range, 19 seconds | Rudiger, 44 rounds, 399 range, 17.1 seconds |
| 15026, supplied to Rudiger | Rudiger, 44 rounds, 399 range, 17.1 seconds | Karl, 22 rounds, 380 range, 19 seconds |
| 3394, Altdorf garrison | 44 rounds, 380 range, 19 seconds | 44 rounds, 380 range, 19 seconds |

We wounded Karl for a turn. His replacement took over the existing battery and gained the training. When we [hired Karl again](160/rehire.webp) in Altdorf, his character number had changed from 122 to 1999. Family member 124 still had no tuition.

Manual demolition took the treasury from 69,843 to 69,093. The garrison and stationed army lost the ammunition effect immediately. Their unit cards still reported 44 rounds on the removal turn. Both showed 22 on the following turn. Rudiger kept his range and reload bonuses.

## The payment

[Campaign turns and balances](campaign.tsv)

On the previous local build the engineers took 1,000 gold from 68,972. Loading that save in this build left the [endowed Workshop](140/legacy.png) in place and the treasury at 67,972. The older active save kept its 4/5 count and 67,000 gold.

At 2,999 gold, **Ask for time** left the balance unchanged. The building showed *A decision awaits you* in place of the count. On the next turn the offer opened with 3,000 in the treasury. We reduced that to 2,999 before clicking the paid option. The Workshop stayed open and took nothing.

On turn four the treasury held exactly 3,000. Endowing the Workshop took it to zero. We saved and loaded the campaign, checked the balance and then supplied 60,000 for the rest of the test. The Guild kept all three bonuses. On turns five through nine no further request appeared. In the 140% run, paying with 5,000 left 2,000.

In a separate run, [Let them go](160/release.png) left the balance at 6,100. The garrison returned to 22 rounds. Mortar 9175 kept rank four and the Lord retained his training.

## Test setup

We used an isolated Immortal Empires campaign at 2560 × 1440 and a separate test script. We placed the Workshop in Altdorf, replayed its discovery incident and set the idle count to 4/5 for the starting save. The turn numbers in the tables reflect this setup. A negative last recruitment turn places the start of the count before turn one.

We set treasury balances, supplied a second Mortar for the exchange, shortened the global order by one turn and staged Karl’s wound. We advanced the idle count again for the later dismissal and payment tests. The game processed recruitment orders, turn changes, the unit exchange, hiring, decisions and demolition. We tested the normal discovery conditions separately in the campaign tests. We did not wait for a random discovery.

The test pack has SHA-256 `d50c84498b1d4b76f6da492143d840164f50abba499b73d997f7d963daf267e1`. Against the previous local preview, all 189 image files matched. Only the Workshop’s two display priorities, seven English strings, campaign code and order of existing database records changed.
