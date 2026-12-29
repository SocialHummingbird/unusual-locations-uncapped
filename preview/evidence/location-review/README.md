# Location review after r2.8

The [working pack](../../../dist-preview/uncapped_unusual_locations.pack) includes the seven reviews below. The [published pack](../../../dist-preview/r2.8/uncapped_unusual_locations.pack) and its gallery are archived separately. The pack check compares the changes against r2.8. All seven have new English text. The bakehouse, Exchange, Observatory, Muster, Shrine and Scrapheap have new artwork. The Exchange and Muster have new rewards.

These are English Immortal Empires captures from a disposable campaign at 2560 × 1440. A separate test script set up the sites, conditions and event targets. It is absent from the working pack. The checks exercise the triggers and choices directly. They do not measure discovery rates.

## 01 · The False Beacon

[Building](160/png/01-beacon.png) · [Attrition detail](160/png/01-detail.png) · [Discovery](160/png/01-discovery.png) · [Ending](160/png/01-ending.png)

## 02 · The Last Loaf

| UI scale | Discovery picture | Building | After accepting |
| --- | --- | --- | --- |
| 140% | [Picture](140/events/02-loaf.png) | [At −51](140/png/02-loaf.png) | [At 0](140/png/02-kept.png) |
| 160% | [Picture](160/events/02-loaf.png) | [At −51](160/png/02-loaf.png) | [At +25](160/png/02-kept.png) |

The [discovery](160/png/02-discovery.png) fits the window at 160%. The extra +10 Control switches off at [−50](160/png/02-normal.png). At +24 the start of turn produced no offer. At [+25](160/png/02-ready.png) it opened [No Queue This Morning](160/png/02-dilemma.png).

Disbanding cleared the slot for free. Accepting removed the local income penalty, retained the Control conditions and set the next event for turn 19 from turn 1. In a separate check we called the turn handler once just before the due date and again on the date. The guild remained until the second call. No cult was eligible in that test, so The Last Batch closed the site.

The [request record](../../../art/batch-01/last-loaf-requests.json) lists each original, its pack path and checksum, the exact prompt and the returned image. Both painting requests attached Empire Civilisation Up and Bretonnian Army Morale Down. The icon request attached Peg Street Pawnbroker and Empire Farm. The first painting kept the queue visible at game size. The selected masters and exports are in [batch one](../../../art/batch-01/).

## 03 · The Carrion Exchange

| UI scale | Discovery picture | Empty | First victory | Second victory |
| --- | --- | --- | --- | --- |
| 140% | [Picture](140/events/03-exchange.png) | [0/3](140/png/03-exchange.png) | [1/3](140/png/03-one-wagon.png) | [2/3](140/png/03-two.png) |
| 160% | [Picture](160/events/03-exchange.png) | [0/3](160/png/03-exchange.png) | [1/3](160/png/03-one-wagon.png) | [2/3](160/png/03-two.png) |

The [discovery at Mordheim](160/png/03-discovery.png) gives the salvagers’ story. The building tooltip explains the deal. Its warning about the last ruin disappears when the first wagon fills. With no wagons, the salvagers leave with [Nothing to Declare](140/png/03-empty.png).

The [request record](../../../art/batch-01/carrion-exchange-requests.json) contains the prompts, file paths and checksums for all five new images. The painting used Imperial Supplies and Land Defeat. The icon used Witch Hunters and Skaven Salvage. Both also used the corresponding r2.8 image for the subject. Each of the three banners used two vanilla Magic Standards. The capture check matched the new painting and icon against 72 candidates at each scale.

### Trading wagons

In a disposable campaign we staged the wagon counts and used the game’s buttons for [all 30 sequences](03-trades.csv). Each row records the treasury and the standards found in the faction inventory. Between cases we cleared the test items and placed a fresh Exchange. The settlement slot was freed after every trade.

| Wagons | The first offer | Possible outcomes |
| --- | --- | --- |
| 1 | [1,500 gold](140/png/03-one-sale.png) | Any one standard or the gold |
| 2 | [3,000 gold](140/png/03-two-sale.png) | Two different standards, one and 1,500 gold, or all the gold |
| 3 | [4,500 gold](160/png/03-dilemma.png) | All three, [two and 1,500 gold](140/png/03-sell-one.png), [one and 3,000 gold](140/png/03-sell-two.png), or all the gold |

Taking the defensive standard leaves [two standards](160/png/03-second.png). Taking The Butcher’s Colours next leaves [the Pennant](160/png/03-last.png). The packaged Lua tests also repeat clicks, change ownership, cross a turn boundary and open both choices of the old two-button dilemma.

We staged a site in the Black Pyramid of Nagash and checked the army’s +50% loot effect. An [actual campaign attack](140/png/03-start.webp) and [autoresolved victory](140/png/03-victory.webp) filled exactly one wagon. As the province had no remaining ruin, [the offer](140/png/03-won.png) appeared immediately. Taking The Butcher’s Colours cleared the site and removed the loot effect.

At Ubersreik we staged two wagons. The Exchange waited while Grunburg was in ruins. Restoring Grunburg to the Empire triggered [the two-wagon offer](140/png/03-resettled.png). We chose The Butcher’s Colours and delayed the next menu to save between choices. On reloading with **only the working pack** enabled, [the menu resumed](140/png/03-resumed.webp) with one wagon and the two unclaimed standards. Selling it [raised the treasury](140/png/03-finished.webp) from 39,210 to 40,710. The faction [kept its standard](140/png/03-kept.webp).

### Magic Standards in battle

We [equipped all three](160/png/03-equipped.webp), [confirmed a transfer](160/png/03-transfer-request.png) and checked [the second Lord’s inventory](160/png/03-transferred.webp). Reloading the earlier save restored all three on Nagash. We then [assigned the three standards](160/png/03-assigned.png) to separate units and [moved the Pennant to a Mortar](160/png/03-assigned-mortar.png).

| Inventory tooltip | What the game showed |
| --- | --- |
| [The Standard of the Last Stand](160/png/03-stand.png) | The same unit of Skeleton Warriors showed [Expert Charge Defence](160/png/03-defence.png) and [Charge Reflection](160/png/03-reflection.png). We staged [a frontal charge](160/png/03-approach.webp) by Skeleton Horsemen and captured [contact](160/png/03-battle.webp). The combat damage includes ordinary attacks, so it cannot measure reflection separately. |
| [The Butcher’s Colours](160/png/03-butchers.png) | The [ordinary Skeleton Warriors](160/png/03-infantry-base.webp) showed 35 Leadership. The [unit with the colours](160/png/03-infantry.webp) showed 45 and +15 Bonus vs Infantry. |
| [The Marksman’s Pennant](160/png/03-marksman.png) | Skeleton Archer range went from [140](160/png/03-archers-base.webp) to [168](160/png/03-archers-unit.webp). Mortar range went from [380](160/png/03-reload-base.webp) to [456](160/png/03-reload.webp), and the reload time fell from 20 to 16 seconds. |

## 04 · The Crooked Observatory

| UI scale | Discovery | Building at 0, 49 and 50 Tzeentch corruption | Eye | After an alignment |
| --- | --- | --- | --- | --- |
| 140% | [Discovery](140/png/04-discovery.png) | [0](140/png/04-observatory.png) · [49](140/png/04-49.png) · [50](140/png/04-high.png) | [Eligibility](140/png/04-detail.png) | [Active effect](140/png/04-surge.png) · [Trait](140/png/04-trait.png) |
| 160% | [Discovery](160/png/04-discovery.png) | [0](160/png/04-observatory.png) · [49](160/png/04-49.png) · [50](160/png/04-high.png) | [Eligibility](160/png/04-detail.png) | [Active effect](160/png/04-surge.png) · [Trait](160/png/04-trait.png) |

The building warns of the 3% chance of an Unfortunate Alignment at the start of your turn. The eye explains that a single roll affects all susceptible Lords leading armies in the region, friend or foe. The trait name and size of the surge appear when it happens. The discovery, flavour text and artwork are unchanged.

At the Black Pyramid we ran the turn check three times at zero corruption, with two misses and one hit. Nagash and a hostile Tomb King gained Corrupted by Tzeentch. Kairos remained immune. The region gained +100 Tzeentch corruption for one turn. None of the armies gained Winds of Magic reserve capacity.

At 49 corruption the reserve bonus stayed inactive. At 50, Nagash’s army gained +30 reserve capacity for five turns even when the roll missed. The other armies received no reserve bonus. A separate run at 50 triggered both effects together. We checked the values and durations on the campaign effects and repeated the read after reloading.

The [request record](../../../art/batch-01/crooked-observatory-requests.json) lists the original artwork supplied with each prompt. The painting used the Celestial College and Winds of Magic Change. The building icon used Dwarf Rangers and the Grand Observatory of Xing Po.

## 06 · The Second Muster

| Campaign screen | 140% | 160% |
| --- | --- | --- |
| Discovery | [Message](140/png/06-discovery.png) · [Picture](140/events/06-muster.png) | [Message](160/png/06-discovery.png) · [Picture](160/events/06-muster.png) |
| Unpaid garrison and countdown | [Five turns](140/png/06-muster.png) · [One turn](140/png/06-one.png) | [Five turns](160/png/06-muster.png) · [One turn](160/png/06-one.png) |
| Pay Parade | [1,999 gold](140/png/06-poor.png) · [2,000 gold](140/png/06-pay.png) | [1,999 gold](160/png/06-poor.png) · [2,000 gold](160/png/06-pay.png) |
| Arrears | [First delay](140/png/06-first.png) · [Next demand](140/png/06-late.png) · [Second delay](140/png/06-second.png) | [First delay](160/png/06-first.png) · [Next demand](160/png/06-late.png) · [Second delay](160/png/06-second.png) |
| Desertion | [Final warning](140/png/06-last.png) · [Army](140/png/06-desertion.webp) | [Final warning](160/png/06-last.png) · [Army](160/png/06-desertion.webp) |
| The Unquiet Company | [Paid garrison](140/png/06-company.png) | [Paid garrison](160/png/06-company.png) |
| The Quartermaster’s Ledger | [Inventory](140/png/06-ledger.png) · [Equipped](140/png/06-equipped.webp) | [Inventory](160/png/06-ledger.png) · [Equipped](160/png/06-equipped.webp) |

The [generation record](../../../art/batch-01/second-muster-requests.json) lists the references, prompts and selected originals. The painting used Nagash Diplomacy and Empire Messenger. The building icon used The Cabal and Unearthed Tomb. The Ledger used Dead Man’s Chest and the Standard of the Undying Legion.

### Grunburg in Immortal Empires

The test script placed the site in Grunburg and set up the attacking armies. With the Lord outside the settlement, the garrison reinforced a [field battle](160/png/06-field.webp). The [autoresolved victory](160/png/06-field-victory.webp) left the timer alone. With the Lord inside, a [direct attack](160/png/06-defence.webp) and [autoresolved victory](160/png/06-victory.webp) on turn three brought forward [Pay Parade](160/png/06-early.webp). The treasury fell from 7,342 to 5,342. We then set the location’s age to 18 turns and won a [second defence](160/png/06-defence-paid.webp). No further demand appeared.

We also staged the five-turn deadline and advanced the next payment dates separately. The native choices at 1,999 gold applied −5 Control per turn, then an extra +10 Vampiric corruption. Paying with exactly 2,000 left zero gold and cleared both penalties. The settlement army contained three Grave Guard before payment and the same three units plus a Wight King afterwards. Reikland had five global recruitment slots [before payment](160/png/06-recruit-muster.png) and [afterwards](160/png/06-recruit-company.png), against three [after dismissal](160/png/06-recruit-before.png).

We moved a neutral and a hostile Vampire Counts army into different regions of Reikland and placed a Tomb Kings army in a third. The test refreshed the army effects after teleporting them. Both Vampire Counts armies received +10 Winds of Magic reserve capacity. The Tomb Kings received none. Crossing into Nuln cleared the first bonus. Removing the company cleared the other. The Lua tests cover the ordinary movement listener.

### Dismissing the company

At 10 Control and 45 Vampiric corruption, dismissal left 35 and 25 respectively. Reikland also received a Ledger at 100 Control and zero Vampiric corruption. Karl Franz equipped it, [transferred it to another Lord](160/png/06-transfer.webp) and lost the effects. The second Lord retained that same item after a save and reload. We then unequipped it.

| Swordsmen under Karl Franz | Without the Ledger | With the Ledger |
| --- | --- | --- |
| Local recruitment | [375 gold](160/png/06-recruit-before.png) | [300 gold](160/png/06-recruit-after.png) |
| Global recruitment | 722 gold in two turns | 578 gold in one turn |
| Replenishment forecast for 48 of 120 men | [9 men per turn](160/png/06-replenish-before.png) | [21 men per turn](160/png/06-replenish-after.png) |

The [second Lord’s recruitment panel](160/png/06-recruit-transfer.png) showed the same discounts. A second scripted reduction left global recruitment at one turn. [Unequipping after reload](160/png/06-recruit-reload.png) restored the original prices and duration.

### Refusing a third time

We saved and reloaded after each deferral. Each time the existing penalties returned once and the next payment date stayed in place. A third refusal removed the building and its three defenders. [One hostile army appeared in Grunburg](160/png/06-revolt.webp). We saved, reloaded and ended the turn. The [deserters attacked the settlement](160/png/06-assault.webp) on their own turn. Their Master Necromancer led three Grave Guard, four Skeleton Warriors and one unit of Black Knights.

The Lua checks cover a blocked army spawn, stale choices after capture, demolition and razing, and records from before the update. Earlier saves did not keep a refusal count. A deferred company keeps its next demand date and starts counting with the next refusal. The in-game reloads used saves made with this preview.

## 07 · Shrine of Stromfels

| UI scale | Discovery | Building | Eye | After the blessing |
| --- | --- | --- | --- | --- |
| 140% | [Marienburg](140/png/07-discovery.png) | [Shrine](140/png/07-stromfels.png) | [Selection](140/png/07-detail.png) | [Incident](140/png/07-blessing.png) · [Seafarer](140/png/07-seafarer.png) · [Master & Commander](140/png/07-commander.png) |
| 160% | [Marienburg](160/png/07-discovery.png) | [Shrine](160/png/07-stromfels.png) | [Selection](160/png/07-detail.png) | [Incident](160/png/07-blessing.png) · [Seafarer](160/png/07-seafarer.png) · [Master & Commander](160/png/07-commander.png) |

The harbourmaster’s accounts tell the discovery story. Two yellow lines explain when a Lord gains traits and when the shrine leaves. The eye covers selection and what happens if nobody qualifies. The blessing names the chosen Lord and both traits. The game’s own trait panels explain the bonuses.

We used a copy of a Host of Nagash campaign and placed the shrine by hand, bypassing its usual port, race and turn requirements. In Marienburg the shrine waited with no Lord present. A Lord starting with 0 and 3 points finished with 8 and 9. A fresh shrine waited while he was the only Lord. After we added two eligible Lords, one reached 8 and 9 and the other stayed at 0 and 0. We saved and reloaded. The shrine stayed gone, all three Lords retained their points and the blessing did not repeat.

For the captures we used Nagash so the recipient was easy to identify. At both scales the incident’s portrait and name matched the trait panels. The [request record](../../../art/batch-01/shrine-of-stromfels-requests.json) identifies the two vanilla references supplied for each image. The painting used Sea Monster Attack and Naval Defeat. The building icon used Beached Black Ark and the Vampire Coast ship anchor.

## 08 · A Gnoblar Scrapheap

| UI scale | Discovery | Construction chance | Extra detail | Completion |
| --- | --- | --- | --- | --- |
| 140% | [Discovery](140/png/08-discovery.png) | [2%](140/png/08-scrap.png) · [5%](140/png/08-five.png) · [100%](140/png/08-100.png) | [Eye](140/png/08-detail.png) · [Region](140/png/08-region.png) | [Mind the Spoon](140/png/08-completion.png) · [After scrolling](140/png/08-completion-end.png) · [Building](140/png/08-launcher.png) |
| 160% | [Discovery](160/png/08-discovery.png) | [2%](160/png/08-scrap.png) · [5%](160/png/08-five.png) · [100%](160/png/08-100.png) | [Eye](160/png/08-detail.png) · [Region](160/png/08-region.png) | [Mind the Spoon](160/png/08-completion.png) · [Building](160/png/08-launcher.png) |

The [request record](../../../art/batch-01/gnoblar-scrapheap-requests.json) identifies the original images sent with each prompt. The painting used Ogre Camp Deployed and Ogre Kingdoms. The spoon icon used Dwarf Miners and Skaven Salvage. Both building states use that icon.

**Discovery.** In a disposable Host of Nagash campaign, Greasus Goldtooth fought the Dune Kingdoms at the Black Pyramid on turn 1. We called the location’s own eligibility check with the turn number temporarily set to 7, 8, 10 and 11. The region qualified on 8 and 10. The turn gate excluded it on 7 and the battle was too old on 11. The 10% roll stayed in place. We restored the clock and placed the site and discovery directly for the captures.

**Construction.** A battle at Ka-Sabar left the chance at 2%. Three battles between Mannfred and the Dune Kingdoms in the Black Pyramid’s province raised it to 3%, 4% and 5%. The 160% save reloaded at 5%. We then staged 99% and fought twice more. Both the building and regional counter stopped at 100%. The Gnoblars waited until the start of the next owner turn.

The 160% test started the second battle at the cap while the game was still processing the first. We repeated the sequence at 140%, waiting for each battle to finish. The counter still stopped at 100% and the warning cleared.

**Completion.** Mind the Spoon fired on turn 2. The full incident fits at 160%. At 140%, scroll down to read the last two effects. The regional counter disappeared. The completed building lost the two recruitment effects and showed −3 Control. We counted one Gnoblar Scraplauncher in the settlement army. The 160% save retained that unit after reloading. Two further calls to the turn check produced no repeat incident or extra unit.

## Repeating the checks

Run these checks from the repository root with the game data installed. On the generation machine, add `--verify-local` to the first command to verify the original arguments, files and receipts.

```sh
python -B art/check_location_review.py
python -B preview/check_captures.py
python -B preview/check_preview.py
```
