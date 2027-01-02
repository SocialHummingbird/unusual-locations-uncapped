# 31 · The Thirteenth Bell

[Gallery image](site-31.png) · [Campaign guide](../../README.md#locations-3140) · [Catalogue](../../../LOCATIONS.md)

The [discovery](160/discovery13.png) and [building](160/start13.png) show the same Altdorf, with no tolls and 45 Skaven corruption. Both use the existing art. The [eye detail](160/bell-detail4.png) gives the current corruption and explains how the chance changes after each toll. The [regional effect](160/region-seven.png) and [building](160/seven.png) show the same income, tolls and price. Only the discovery and full starting tooltip appear in the gallery image.

## Placement and income

I tested the [search](logs/placement.txt) on the Immortal Empires map with the turn, eligible settlements and roll result controlled. In Reikland, Altdorf failed at nine corruption. At ten, the search skipped turn 12 and rolled once on turn 13. Eilhart failed as a minor settlement. Two eligible capitals, Altdorf and Marienburg, shared one 5% roll on both success and failure. Occupying the slots prevented the roll. For the [turn 13 gallery capture](logs/tunnels.txt) I reset the used entry in the test save, set Altdorf to 45 Skaven corruption, fixed the roll to succeed and called the game’s placement function. The [140% discovery](140/discovery.png) and [building](140/bell.png) show a second staged Altdorf. I placed the tower directly for the other checks.

| Tolls | Skaven corruption | Income | Removal button | Actual treasury change |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 10 | 130 | [1,430](140/price10.png) | 40,000 → 38,570 |
| 0 | 45 | 585 | [1,885](160/price45.png) | 82,597 → 80,712 |
| 7 | 70 | 910 | [3,120](160/price70.png) | 80,712 → 77,592 |
| 10 | 70 | 910 | [3,510](140/price10t.png) | 38,570 → 35,060 |
| 12 | 99 | 1,287 | [4,147](160/price99.png) | 77,592 → 73,445 |
| 12 | 100 | 1,300 | [4,160](140/price12t.png) | 35,060 → 30,900 |

I clicked the native demolition button for [all six prices](logs/prices-140.txt). I repeated three at [160%](logs/prices.txt). The checks also compare all 221 building records with the r2.11 keys, costs and other fields. With the Bell in Altdorf the army in Eilhart had a Winds cap of 113. The army in Marienburg had 100. Removing the tower left both at 100.

I fixed the direction of the corruption change for the boundary checks. At 86 corruption and twelve tolls the owner collected 1,118 gold, corruption rose to 99 and [the count stayed at twelve](140/twelve.png). At 13 corruption the owner collected 169 before the fall to zero [closed the site](160/silent.png). The campaign tests also cover reaching 100 on the last available attempt. That leaves the thirteenth toll for a later turn.

## The decision and saves · spoilers

[Count the Strokes at 140%](140/strokes.png) · [160%](160/strokes.png) · [r2.11 upgrade](160/legacy.png)

I saved [an r2.11 tower](logs/legacy.txt) at eleven tolls and 70 corruption. Loading it kept the 81,173 gold treasury, changed the price from 10,300 to 3,640 and opened the dilemma. [Let it ring](160/legacy-kept.png) kept the eleven tolls and retired the prompt. At twelve, the +5 per toll line also disappears.

At nine tolls and 87 corruption, the first attempt succeeded and stopped the turn at ten. I tested [free demolition](logs/strokes.txt) with an empty treasury in a damaged Altdorf. The main building stayed at 40%. The port and secondary buildings dropped to 1% and remained repairable. I repeated the choice with [healthy buildings and a hidden Under-City](logs/tunnels.txt). The port and all four secondary buildings fell from 100% to 50%. The main building stayed at 100% and Clan Moulder kept its Deeper Tunnels. I replenished the test treasury and [ordered repairs](campaign/repair-160.webp) for 1,250 gold. The barracks returned to 100% the following turn.

WH3 waited until I made a choice to write a save requested with the dilemma on screen. I also [saved the queued request](logs/recovery.txt) by staging the tenth toll after the owner’s turn had ended. It opened at ten with 33,162 gold on loading. Pulling the tower down kept that treasury, freed the slot and left it free on reload and the next turn. The [save after Let it ring](logs/final.txt) loaded with 32,031 gold, ten tolls, 100 corruption and no second dilemma.

## The assault · spoilers

The attacking force in the [campaign log](logs/campaign.txt) had a Grey Seer of Ruin, six Stormvermin (Halberds), four Clanrats and two Plagueclaw Catapults. WH3 gave the defender the normal choice to fight or autoresolve. The attacking order opened two breaches in the walls. I used the game's autoresolve for the Bell assaults.

| Settlement | Defenders | Result |
| --- | --- | --- |
| [Altdorf, tier five](campaign/siege-160.webp) | 17 garrison units plus Karl Franz and his eight regiments | [Decisive victory](campaign/win-result-160.webp) |
| [Altdorf, tier four](campaign/solo-160.webp) | 15 garrison units at full strength, no reinforcements | [Close victory](campaign/solo-result-160.webp) |
| [Karaz-a-Karak, tier one](campaign/dwarf-siege-140.webp) | 14 garrison units, no reinforcing army | [Close victory](campaign/dwarf-win-result-140.webp) |
| [Altdorf at 140%](campaign/defeat-140.webp) and [160%](campaign/defeat-160.webp) | I moved Karl Franz away and set the garrison to 18% strength | [Valiant defeat](campaign/defeat-result-140.webp) and [Skaven occupation](160/defeat-taken.png) |

I’d keep the 13 attackers for now. Both unassisted garrisons won close victories. Tier-four Altdorf lost 343 of 1,574 defenders. Karl Franz made the first defence considerably easier. I’ve included the [later rosters](logs/final.txt) as well as the first set. The weakened garrison was a deliberate test of the loss path.

The [reloaded attack](logs/campaign.txt) retained lord 1077 and force 953 from a staged unresolved thirteenth toll. The save was taken with the army outside Altdorf, before its attack order.

I also used the quicksave button on the [battle screen](campaign/resume-siege-160.webp) with both breaches open. For this test I asked the Grey Seer to lay siege first. WH3 went straight to the assault anyway. [Reloading the quicksave](logs/siege.txt) kept lord 1114, force 966, both breaches, 56,671 gold and the same defenders. Autoresolve gave the Empire a victory. On turn 16 Altdorf had one Cracked Bell and no outstanding attack.

[Defeat](logs/undercity.txt) cleared the local Skaven foreign slots. I transferred Altdorf back to the Empire to check that the old Bell stayed retired.

I blocked every spawn position for one round. [The retry](logs/recovery.txt) kept the city, sent one Grey Seer from the second quest faction and left the first faction’s troops alone. I then removed the attacker. The next turn released the site without a battle reward. The automated tests cover a competing siege, a Burrow Collapse using the first Skaven faction, a different attacker, an intervening conquest and a failed series of retries.

## The reward · spoilers

[Victory notice](140/dwarf-win-cracked.png) · [Dwarf building](140/cracked.png) · [Empire building](160/cracked.png) · [Battle log](logs/spell.txt)

The replacement survived at zero corruption. [The regional panel](160/region-after.png) changed to The Cracked Bell and showed only +13 Winds capacity. The [final campaign checks](logs/final.txt) found no spell charge at [Eilhart](campaign/other-site-160.webp), at Marienburg or in [an ambush in Altdorf’s own region](campaign/ambush-160.webp). I placed it directly in [Dwarf, Empire, Bretonnian, Kislevite and Grand Cathayan capitals](logs/races.txt) to check the building and provincial Winds bonus. The Empire and Dwarf campaigns earned it through battle.

I then staged a [second defence of Karaz-a-Karak](campaign/spell-defence-140.webp) against Warriors of Chaos. The garrison had no wizard. I held the attackers in place, selected [the ability](campaign/bound-140.webp) in the battle UI and [aimed at the ground by the Chaos Warriors](campaign/target-140.webp). The blast went off and [160 controllable Stormvermin](campaign/summoned-140.webp) appeared on the Dwarf side. The single charge was still spent after the 52-second cooldown. Current and reserve Winds continued to total 80. I ended this follow-up battle through the test harness after checking the spell. Returning to campaign cleared the ability from the garrison. Removing the Cracked Bell cost nothing and freed its slot.

## Test setup

I used a separate single-player profile and an external test pack for staging, logging and captures. The preview contains no test commands. Dates, corruption, damage, armies, save points and faction turns were controlled where needed. The outcomes above describe those runs. They do not estimate natural discovery frequency or campaign win rates. The comparison images and the [140%](logs/captions-140.txt) and [160%](logs/captions-160.txt) UI readings are local evidence. The published gallery remains at r2.11.
