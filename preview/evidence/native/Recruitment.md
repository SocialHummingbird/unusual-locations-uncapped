# Which province trained that regiment?

A local order can remember the province that supplied it. A Lord or Hero can change the army they serve. These are two separate decisions. The test searches the order, the unit after arrival and the commander independently.

## Starting point and intended coverage

The r2.8 listeners for the Workshop, Keep, Eyrie, Graveyard, Waaagh!, Chapel, both Elven charters, Derby, Circuit and Ribcage looked for a commander in the owner's province when the game delivered a UnitTrained event. They did not check the recruitment pool. They tried to buy the award on an eligible unit at that point. The Pit and Anvil explicitly required province_recruitment. Availability of a purchase depended on its unit set. An order or hire that never delivered that event had no training through these listeners.

| How the unit joins | Old test | Rule to check in the local preview |
| --- | --- | --- |
| Local order | Commander's province at completion | Use the owner’s supplying province for native order stats. The Pit, Anvil and idle engineers watch eligible completions. |
| Global order | Could pass the general completion check | No bonus for the province where the army is standing. No Pit or Anvil progress. |
| Allied order | Could pass the general completion check | No bonus for the hiring army’s province. Inspect the supplier independently. |
| Instant hire, including a Regiment of Renown | General completion check only if the engine fired it | No local training or Pit or Anvil progress. |
| Settlement garrison | No deliberate garrison training | Defenders can have specific building effects. A garrison change never counts as a local recruit. |
| Transfer, new commander, return after a wound | No new UnitTrained purchase | Preserve the regiment’s training. Apply the traits of its current commander and embedded Heroes. |

## What replaced each purchase

| Site | Retired purchase | How the replacement works |
| --- | --- | --- |
| 16 | `ulu_rifling` | The existing recruit rank bonus stays. Dwarfen Tuition gives range and reload skill to the Lord’s artillery. Both states qualify. |
| 19 | `ulu_drill` | The Keep trains local units in melee attack and defence. |
| 33 | `ulu_eyrie` | The Eyrie trains flying units in charging. Their speed bonus belongs to the Lord. |
| 35 | `ulu_tusk` | Local recruits keep Leadership. Seen Bigger supplies immunity and the bonus against large enemies. |
| 36 | `ulu_goblin` | Local artillery keeps ammunition. The Lord supplies range, direct and explosive damage. |
| 41 | `ulu_lance` | The Chapel improves cavalry charges. Blessed Lances supplies Magical Attacks. |
| 43 | `ulu_champion` | Experience is awarded once at completion. The cycle is +2, +2, +5, limited by rank nine. A Lord shares Frenzy with melee infantry. A Hero keeps their own Frenzy. |
| 46 | `ulu_venom` | Dark Elf fletchers improve base projectile damage. The embedded Hero supplies poison. |
| 46 | `ulu_path` | Wood Elves give extra ammunition. The embedded Hero supplies Stalk and Vanguard Deployment. |
| 55 | `ulu_anvil` | The working and paid versions give armour and base weapon damage on local orders. |
| 63 | `ulu_derby` | The ordinary races improve the charge of cavalry and chariots. Race Stewards supply speed. |
| 63 | `ulu_circuit` | The Circuit replaces the standard race terms for future orders and newly recruited Lords. |
| 69 | `ulu_bones` | The eight ribs give +24 armour to local orders. The separate +40 applies when defending the settlement. |

The Black Coach’s Remains have no corresponding purchase. The faction receives a paid recruitment allowance. New characters learn Keepers of the Vigil.

## Existing campaigns

Keep a separate save before testing. In an upgraded r2.8 save the game discarded purchases whose records had gone away. A regiment can lose the old location bonus. There is no way to infer which eligible units earned that bonus from their present province alone. This preview does not guess or compensate by editing veterans.

The [old campaign](logs/legacy-before.log) and [same save after loading](logs/legacy-after.log) show Dryad 886 falling from 84 armour to 60 and Skeleton Spearmen 1 from 44 to 20. Orc Boyz 666 retained their genuine Padded Shields, the remaining 10 Scrap and the real purchase price. The already queued Zombie unit arrived on turn two. An order from a previous version does not acquire the new stat bonuses merely because it was in the queue. The new completion rules apply when eligible units finish.

The [four faction checks](Factions.md) compare normal orders, training and genuine faction upgrades. They include the isolated Recruitment Uncapped mutation result.

## Orders placed in Reikland

[Order log](logs/reikland-corrected.log) · [Outside the province](logs/order-outside.log) · [Transfer and battle](Command.md) · [Counter, outpost and smiths](logs/allied.log)

The numbers beside the regiments below are their campaign identifiers. The test changed one or more buildings while ordinary recruitment was open. We placed and cancelled orders through the game. The changes to the towns, counter values, diplomacy, treasury and recruitment capacity were staged. We let the game train the units and deliver them at the start of each turn.

### Crossing the border with an order in the queue

The [border campaign](logs/border.log) used the preview on its own. I staged a Wood Elf charter in Altdorf, the Remains at Grunburg, a Fightin’ Pit at Eilhart and eight ribs at Ubersreik. I hired a Lord and a Captain in each of Altdorf and Marienburg on turn two. Lord 1336 gained Keepers of the Vigil and Pit Fighter. Captain 1335 gained the personal versions and Forest Ways. Lord 1334 and Captain 1333 in Marienburg received none. All four kept those results after changing provinces.

Each Lord placed three sets of ordinary local orders, one Swordsmen and one Crossbowmen each time. The middle pair is a deliberate stress test. Placing a local order spent all the Lord’s movement. I used a campaign command to move both armies across the border with their orders still in the queue. For the last pair I left the armies where they were. Compare the three waves in the turn-five save, `ulu-border-complete.save`.

| Order → delivery | Swordsmen · armour and rank | Crossbowmen · armour and ammunition |
| --- | --- | --- |
| Altdorf → Altdorf | 10219 · [54, rank two](characters/pair-in-sword.webp) | 10220 · [44, 26](characters/pair-in-cross.webp) |
| Marienburg → Marienburg | 10221 · [30, rank zero](characters/pair-out-sword.webp) | 10222 · [20, 22](characters/pair-out-cross.webp) |
| Altdorf → Marienburg | 11177 · [54, rank zero](characters/moved-out.webp) | 11178 · 44, 26 |
| Marienburg → Grunburg | 11179 · [30, rank two](characters/moved-in.webp) | 11180 · 20, 22 |
| Grunburg → Grunburg | 12054 · [54, rank five](characters/return-in.webp) | 12055 · [44, 26](characters/return-in-bow.webp) |
| Marienburg → Marienburg | 12056 · [30, rank zero](characters/return-out.webp) | 12057 · [20, 22](characters/return-out-bow.webp) |

The supplying province set armour and ammunition when the player ordered. The Pit counted the three melee infantry regiments that finished in Reikland. Its counter returned to zero. The Lord who learnt Pit Fighter in Altdorf still gave Frenzy to his Swordsmen in Marienburg. The Lord who came the other way could train a rank-five champion without learning the trait himself.

There is a visible trap in the last pair of orders. The [Marienburg offer](characters/moved-offer-out.webp) still displayed 54 armour. The [Grunburg offer](characters/moved-offer.webp) still displayed 30. The live note in Grunburg correctly showed the 24 extra armour and 2/3 at the Pit. Neither source appeared in Marienburg. The individual cards on arrival confirmed the note in both cases.

### The ceiling on recruit rank

On turn five the Pit had two completions and the province had an extra seven recruit ranks for this check. The [native recruit card](characters/training-pit-final.webp) showed rank eight before the Pit. We ordered Swordsmen, cancelled them and got all 375 gold back. The counter stayed at two. We ordered them again. On turn six [regiment 12962](characters/pit-max.webp) reached rank nine. The counter returned to zero and the Pit recorded its first winner. The test then removed the extra ranks. The later rank-five champion did not create a second recruitment right.

### Who supplies an outpost?

We formed an alliance with Louen and ordered an outpost through the War Coordination panel. Ben Graf's army in Reikland recruited two pairs through the same level-one outpost at Couronne. On turn six we placed both orders in each pair together, then let the two-turn queue finish. Only the location of the uncovered Ribcage changed between the pairs.

| Where the bones stood at the time of the order | Spearmen-at-Arms | Men-at-Arms | Arrival |
| --- | --- | --- | --- |
| Grunburg in the hiring army’s province | 13781, 30 armour | [13782, 30 armour](characters/allied-base.webp) | Turn seven |
| Couronne, the ally supplying the troops | 14594, 54 armour | [14595, 54 armour](characters/allied-trained.webp) | Turn eight |

The game labelled all four completions `allied_recruitment`. All four were rank zero. The Pit stayed at zero after the first pair. On turn eight only a local Swordsmen order advanced the Pit and Anvil. The [first](characters/allied-home.webp) and [second](characters/allied-couronne.webp) shared offer cards both showed 30 armour. The local training note stayed off in Allied Recruitment. This checks an outpost in the same settlement as the supplier. It does not establish which province supplies an order through a top-tier outpost with access to several provinces.

### Breaking the Anvil with soldiers in the queue

The Anvil in Grunburg had equipped nine regiments. On turn seven we ordered two [local Swordsmen](characters/anvil-working.webp) from Altdorf and reduced local capacity to one. Their [queue](characters/anvil-delay.webp) showed one turn and two turns. On turn eight 14593 arrived and the [smiths demanded payment](characters/anvil-pair-choice.webp). We broke the Anvil, restored capacity and ordered a third regiment.

| Regiment | Anvil when ordered | Anvil when delivered | Armour | Base weapon damage + AP | Pit rank |
| --- | --- | --- | ---: | --- | ---: |
| 14593 | Working | Working | 40 | 23 + 7 | 2 |
| [15299](characters/anvil-arrive-trained.webp) | Working | Gone | 40 | 23 + 7 | 2 |
| [15300](characters/anvil-arrive-fresh.webp) | Gone | Gone | 30 | 21 + 7 | 5 |

Both of the last two arrived on turn nine in the same army. The [third offer](characters/anvil-broken.webp) still displayed 40 armour from the earlier order. Its separate training note correctly showed only the Pit. The +10% bonus improves base damage. The seven points of armour-piercing damage stayed constant.

### Idle Hands and global recruitment

Starting on turn eight we put a Workshop in Grunburg. For the test we dated its last work to turn five. A global Mortar and global Swordsmen were due on turn ten in Altdorf. We [saved on turn nine](logs/allied.log) with both orders in the queue and four idle turns. After [reloading](logs/housing.log), the game delivered both as `faction_recruitment` at rank zero. Neither received a local rank bonus. The Pit counter stayed at zero. The engineers recorded turn ten as their last work, clearing the clock before *Idle Hands* could appear. The existing Workshop rule looks for artillery joining an army in the province, independently of local recruit rank.

### An instant relief company

On turn nine we staged a Wood Elf Quarter in Ubersreik and upgraded the settlement from tier one to two. The [choice](characters/housing-fixed.webp) opened on turn ten. Raising a relief company moved population surplus from two to four. It cleared the site and added [Winterheart Guard](characters/winterheart.webp) to Regiments of Renown beside the Krimson Killerz. We paid 850 gold for unit 16005. It arrived immediately at rank zero with 40 armour and no local source key. The Pit counter stayed at zero.

### The duplicate dilemma found during the test

Replaying the turn-nine save exposed two prompts for one charter. The stale prompt gave no second reward. The [original turn trace](logs/turn-before.log) shows a BuildingCompleted event between FactionTurnEnd on turn nine and WorldStartRound on turn ten. Reikland already passed the game’s active-faction check. The first prompt went into the event queue. On turn ten the safeguard for a lost prompt queued it again. The game [presented both](logs/duplicate-before.log).

The fix keeps the request until the turn number advances if the owner's turn has already ended. The [repeat trace](logs/turn-after.log) shows one call on turn ten, the normal Imperial dilemma and then [one Wood Elf decision](logs/duplicate-after.log). The player still received one regiment, two surplus points and the same price. The campaign tests cover both a building upgrade and a third Coach battle in that interval. A genuine unfulfilled request can still be retried on a later turn.

## Louen, Donovan and the Wyverns

[Couronne campaign](logs/bretonnia.log) · [Order before the Eyrie](characters/brt-pegasus-plain.webp) · [Order with the Eyrie](characters/brt-pegasus-eyrie.webp)

In an Immortal Empires campaign as Louen we staged ownership of Languille, the stables and smiths at Couronne, extra treasury, local capacity and shorter training times. We ordered the regiments normally. Louen’s existing Pegasus Knights 916 began with 75 charge. Languille gained an Eyrie between orders for the same units. Louen’s Knights of the Realm stayed at 65 charge both times.

| Training when ordered | Campaign unit | Charge | Speed |
| --- | --- | ---: | ---: |
| No location | [Pegasus Knights 9300](characters/brt-flight-control.webp) | 75 | 105 |
| Eyrie | [Pegasus Knights 9303](characters/brt-flight-trained.webp) | 94 | 105 |
| Eyrie | [Royal Pegasus Knights 9304](characters/brt-flight-royal.webp) | 94 | 105 |
| Eyrie and Chapel | [Pegasus Knights 11163](characters/brt-trained-both.webp) | 116 | 126 |
| Chapel | [Pegasus Knights 11166](characters/brt-trained-chapel.webp) | 98 | 126 |
| Eyrie and Chapel | [Knights of the Realm 11164](characters/brt-ground-chapel.webp) | 85 | 84 |
| Neither class | [Spearmen-at-Arms 11165](characters/brt-foot.webp) | 4 | 30 |

The Grail Knights ordered on turn one arrived on turn two. Louen ended turn two at Couronne. The pilgrims consecrated the site. The trace records Chivalry rising from 146 to 148 and from 175 to 177 when the Chapel paid on turns three and four. Comparing the same city before and after removing the Chapel gave a difference of three Battle Pilgrims, a Grail Reliquae and one regiment of Grail Knights. Two other Grail Knights already belonged to the settlement.

We hired Donovan le Saracen at Couronne. He received one point each in [Raised Amongst Wyverns](characters/brt-lord-1.webp) and [Blessed Lances](characters/brt-lord-2.webp). Only flying regiments gained speed. Cavalry gained Magical Attacks. In his first Pegasus order the charge increases added together before rounding. 75 × 1.55 gives 116.25, displayed as 116. With just the Chapel, 75 × 1.30 gives 97.5, displayed as 98.

For this comparison we staged a new [third hatch](characters/brt-third.webp) between Donovan’s orders and gave the Orcs their pick. The roost held two ordinary Feral Wyverns. The [Crag-Eater](characters/brt-crag-offer-full.webp) cost 1,300. After the loss of both sites, the two Pegasus regiments still showed different charges, [the Wyvern flew at 132 speed](characters/brt-crag-trained.webp) and the Lord retained both traits.

The game had still displayed 75 on the [Royal Pegasus offer](characters/brt-royal-eyrie.webp). Only one Royal Pegasus regiment had been ordered. This shows that a cached offer can also be out of date without a second order of the same unit.

## Two Soulcrushers at Troll Fjord

[Wulfrik’s campaign trace](logs/norsca.log) starts at sea. I moved him to Troll Fjord, raised his rank to open the normal regiment and supplied test funds. I placed the Frozen Mammoth there and set up two attacks on the Dune Kingdoms. I used the ordinary Regiments of Renown panel and auto-resolved the battles.

- Before the thaw, [the first Soulcrusher](characters/soulcrusher-spent.webp) cost 2,150 gold. The treasury went from 56,000 to 53,850 and the extra allowance was zero. [The first battle](characters/mammoth-no-guns.webp) left the ice intact. The location paid 200 on turn two, from 55,316 to 55,516.
- I added an Empire Mortar for [the second attack](characters/mammoth-battle-guns.webp). The Mammoth Graveyard replaced the ice. A War Mammoth joined the garrison and the scripted allowance rose to one. [Buying another Soulcrusher](characters/soulcrusher-extra.webp) took the treasury from 56,615 to 54,465. Wulfrik now had [two Soulcrushers](characters/soulcrusher-both.webp), 8080 and 9244. The next offer was disabled. Both retained their original 75 Leadership.
- The location made no further payment on turn three. The [local Marauder order](characters/nor-recruit.webp) received +10 Leadership. Removing the site left the extra allowance and the regiment’s training in place.

With the site gone, a fresh order showed 70 on the game’s card even though the separate training note had disappeared. On turn four Wulfrik had [the first Marauders at 70](characters/nor-marauder-a.webp) and [the second at 60](characters/nor-marauder-b.webp). The two had identical rank, equipment and commander. This is another case of the game retaining an earlier offer in its numeric preview.
