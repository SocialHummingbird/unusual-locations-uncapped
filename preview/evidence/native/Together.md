# Training with Recruitment Uncapped

[Before the layout fix](logs/ui-160-before.log) · [After the fix](logs/ui-160-after.log) · [Combined campaign](logs/joint-orders.log) · [Separate faction tests](Factions.md)

## Reading a local offer

I loaded a copy of the same Altdorf save with Recruitment Uncapped enabled at 160% UI scale. In Encamp stance, Karl Franz could order [global Swordsmen](characters/joint-global.webp) and [local Swordsmen](characters/joint-local.webp) at once. Only the local offer showed the Pit. Swapping between infantry, archers, the global list and the queue cleared the note when it should.

With four locations training the same regiment, [the first version](characters/joint-four.webp) let the treasury obscure the title and the recruitment panel clip the final line. The [same four entries](characters/joint-beside.webp) now fit alongside the panel. The frame uses the game’s tooltip layout. It takes no mouse input. Two purchases followed by two cancellations returned the treasury to 64,428. A test measures the available space at the same dimensions and checks that closing the panel releases the frame.

## Seventeen orders at Altdorf

I staged ownership, extra local capacity and the successive building states. I hired Rudiger Brukert through the Lord panel. I reserved two slots in Recruitment Uncapped. The panel displayed +8% cost, +2% melee attack, melee defence, weapon damage and missile damage, and −1% reload time. I left those settings alone while placing all seventeen orders in a single army. I kept the Pit open at 2/3 until the game processed the queue. No unit or experience was granted through the test harness.

| Regiment | Ordered with | What arrived on turn three |
| --- | --- | --- |
| Mortars 10248 and 10255 | [Workshop plus Waaagh!](characters/joint-order-mortar.webp), then neither | [Rank four with 26 rounds](characters/joint-17-workshop.webp) and [rank zero with 22](characters/joint-18-mortar.webp). Both reached 418 range with 112 + 34 direct and 79 + 21 explosive damage. Reload times were 15.4 and 16.9 seconds. |
| Empire Knights 10249 and 10256 | [Grail Chapel](characters/joint-order-cavalry.webp), then no Chapel | [62](characters/joint-13-chapel.webp) and [48](characters/joint-14-horse.webp) charge. Both had Magical Attacks from Rudiger. |
| Archers 10257, 10258 and 10259 | No charter, [Wood Elf](characters/joint-charter-wef.webp) and [Dark Elf](characters/joint-charter-def.webp). The last two also trained at eight ribs. | [20 armour, 20 arrows and 17 + 2 damage](characters/joint-10-plain.webp), [44, 24 and 17 + 2](characters/joint-11-wef.webp), [44, 20 and 21 + 2](characters/joint-12-def.webp). All three reloaded in 9.9 seconds. |
| Empire Knights 10260 and 10262 | [Derby, Keep and Anvil](characters/joint-race.webp), then [Circuit and Graveyard](characters/joint-circuit.webp) | [60 charge, 120 armour, 31 attack, 35 defence and 24 + 9 damage](characters/joint-15-derby.webp) against 48, 110, 28, 32 and 21 + 9 on 10256. [72 charge and 80 Leadership](characters/joint-16-circuit.webp) on the last regiment. All four had Magical Attacks. |
| Eight Swordsmen | Pit throughout. Keep and Anvil on the seventh. Graveyard on the eighth. | Ranks **5, 2, 2, 5, 2, 2, 5, 2** in completion order. The [seventh](characters/joint-8-pit-keep.webp) had 40 armour, 43 attack and defence and 24 + 7 damage against 30, 39 and 21 + 7 on 10247 at the same rank. The last had 72 Leadership against 62 at rank two. All eight had Frenzy. |

The counter finished at 1/3. After three champions, [Krimson Killerz](characters/joint-krimson-card.webp) appeared once. Hiring them cost 1,350 gold, taking the treasury from 54,299 to 52,949. Their offer was disabled when I reopened the panel.

## The second army

Magnus Meier received one point each in Keepers of the Vigil, Seen Bigger, Master of the Circuit and Raised Amongst Wyverns. He had no Race Steward points. I gave him five untrained comparison units directly, including a Bretonnian flying regiment. His [Pegasus Knights](characters/joint-pegasus.webp) reached 168 speed and his [Empire Knights](characters/joint-ground.webp) reached 109.2. The [Swordsmen](characters/joint-immunity.webp) showed one Immune to Psychology and 15% Spell Resistance. These five comparison units were separate from Rudiger’s seventeen orders.

I placed two orders with the Circuit and Graveyard, removed both and ordered fresh Knights at eight ribs. On turn four [the first Knights](characters/joint-embedded-7-first.webp) retained 72 charge and 82 Leadership. [The next](characters/joint-embedded-8-other.webp) had 48 charge, 72 Leadership and 134 armour. Both reached 109.2 speed.

I recruited Captains 1420 and 1421 at Altdorf, one under each Elven charter, with the Remains and Pit active for both. Both received the two personal lessons and one charter each. I used the Hero Actions panel to embed them with Magnus before the next orders arrived. [The existing Archers](characters/joint-embedded-3-old.webp) gained Stalk, Vanguard Deployment and Poison Attacks. So did the new [Wood Elf](characters/joint-embedded-4-forest.webp) and [Dark Elf](characters/joint-embedded-5-venom.webp) orders. The extra ammunition and base damage still belonged to the individual regiments. The charters gave no second dose of training for joining the army.

## Five Pegasus Knight orders in one province

[Campaign trace](logs/joint-flight.log) · [Enabled mods](logs/joint-flight-game.log) · [The original Bretonnian campaign](Recruitment.md)

We reloaded Louen’s turn-two save with both mods. We kept two local slots reserved for the whole queue. I staged the ownership of Languille, the Eyrie and the Chapel between orders. Louen stayed in Couronne. I placed all five orders through his local panel and let the game deliver them on turn three.

| Couronne | Languille, in the same province | What the offer showed for charge | What arrived |
| --- | --- | ---: | --- |
| Encampment | [Louen’s Eyrie](characters/allied-eyrie.webp) | 94 | [10276 · 94](characters/brt-row-15.webp) |
| Encampment | [No Eyrie](characters/no-eyrie.webp) | 75 | [10277 · 75](characters/brt-row-16.webp) |
| Encampment | [Mousillon’s Eyrie](characters/rival-eyrie.webp) | 75 | [10278 · 75](characters/brt-row-17.webp) |
| Chapel | [Mousillon’s Eyrie](characters/rival-and-chapel.webp) | 75 | [10279 · 98](characters/brt-row-18.webp) |
| Chapel | [Louen’s Eyrie](characters/stacked-eyrie.webp) | 75 | [10280 · 116](characters/brt-row-19.webp) |

On the fourth order the training note showed only +30% from the Chapel. Transferring Languille back to Louen removed Mousillon’s Eyrie and its provincial effect. I placed a fresh Eyrie in Languille. The fifth note showed both +30% and +25%. The numeric offer lagged behind both changes. When the queue finished, each unit had the correct charge for the sites Louen owned at the time of the order. Chivalry rose from 146 to 148.

The treasury fell from 49,743 to 43,803 in five payments of 1,188. Every unit had 37 melee attack, 33 defence, 105 speed, 57 weapon strength and exactly one purchase record, `uncapped_recruitment_weapons_2`. The locations added no purchase. See the last five regiments in `ulu-brt-five-complete.save`.

## The Blood Dragon’s demand

[Challenge and result](logs/joint-duel.log) · [The choice](characters/joint-dragon-offer.webp) · [The enemy army](characters/joint-duel.webp)

On turn four I placed a challenge at Altdorf. The arrival check did nothing on its founding turn. Moving its start date back one turn let the same Lord trigger the choice. Paying the tithe took the treasury from 44,703 to 42,203. The location disappeared without granting training.

I staged the challenge again and accepted the duel. A hostile Blood Dragon led force 1223. I placed one local Swordsmen order under Magnus. Rudiger attacked the named force in an ambush set up through the test harness. I let the game resolve it. Only after the battle finished and I chose how to deal with captives did the [Keep’s training](characters/joint-after-duel.webp) start. One Blood Knights regiment joined the garrison.

The second order also cost 375. The first arrived with [34 attack and 32 defence](characters/joint-duel-before.webp), the second with [37 attack and 35 defence](characters/joint-duel-after.webp). Both were rank zero and had the same commander and Captains. Recruitment Uncapped was loaded with no local reservations on turn four. Both orders were delivered on turn five.

## The races

In this part of the [campaign log](logs/joint-duel.log) I advanced the Derby’s own turn check with supplied turn numbers, keeping the same city on screen. This isolates the race damage from everything else that could happen over twenty turns. The game selected the buildings and applied the damage.

| Turn supplied | Total health across seven buildings | Result |
| --- | ---: | --- |
| 5, 9 | 700 | No race |
| 10, 10, 14 | 675 | One hit on the barracks |
| 15, 19 | 650 | One hit on the temple |
| 20, 20 | 625 | One hit on the stables and [one dilemma](characters/joint-derby-dilemma.webp) |
| 24 | 625 | Maintained races, no early hit |
| 25, 25 | 600 | One hit on the Wizard’s building |

[Da Last Lap Ladz](characters/joint-lap-panel.webp) cost 1,200 gold and a second hire was blocked. Magnus’s Circuit trait let them reach [133 speed](characters/joint-lap-hired.webp). As an instant hire the regiment kept 100 charge. I reset the location for another three races and built the Circuit. Total health stayed at 525 on checks at 25 and 50. Only the Circuit’s training source remained.

## Artillery inside and outside Altdorf

I exercised the campaign's two attrition steps directly in the same turn, first with Magnus in the field and then with him inside Altdorf. Karl Franz was in Encamp stance throughout. His Lord’s strength fell from 100 to 98, then 96. The [proposal](characters/joint-artillery-offer.webp) appeared after Magnus entered the city with a Mortar and I processed the end-turn check and opened the pending choice. Agreeing to it reduced Karl’s strength from 96 to 92 in the next test. A regiment at 95 fell to 90.83 as the game rounded to whole models. Magnus remained at 97.74 in town. Helmgart outside the province stayed at 100. The garrison gained one each of a Doom Diver, Rock Lobber, Helstorm Rocket Battery and Organ Gun. Removing the site removed all four.

I put the Workshop in Altdorf. Mortar 10274 showed [44 rounds](characters/joint-ammo-44.webp), retained [44 after endowing the engineers](characters/joint-guild-44.webp) and returned to [22 after their departure](characters/joint-ammo-22.webp). Altdorf’s own Mortar 3394 followed the same sequence. Rudiger outside the city had 26 and 22 as before.
