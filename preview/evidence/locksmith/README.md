# Clan Moulder Breeding Pits and The Locksmith

[r2.10 pack](../../../dist-preview/r2.10/uncapped_unusual_locations.pack) · [Building](160/pits.png) · [Battle card](160/ulu-ror-11.png) · [Campaign guide](../../README.md#regiments-of-renown)

Tested 29 December 2026 in single-player Immortal Empires, Steam build 27229048, on Linux with Proton. The release pack is 16,003,499 bytes. Its SHA-256 is `02d516ddc193b70078864706375a108d57788236089e167a0067a50676362881`.

## Captures

Both runs used 2560 × 1440. The discovery and building pictures are crops of the game panels. The larger pictures include the entire recruitment or battle screen. Both building tooltips fit without scrolling. The eye details explain ownership and encampment. The garrison showed two Rat Ogres and a Packmaster in the tooltip and in the settlement's unit list.

| Screen | Clan Moulder at 140% | Host of Nagash at 160% |
| --- | --- | --- |
| Discovery | [Hell Pit](140/discovery.png) | [Black Pyramid](160/discovery.png) |
| Below 100 Skaven corruption | [Building](140/pits.png) | [Building](160/pits.png) |
| At 100 Skaven corruption | [Building](140/active.png) | [Building](160/active.png) |
| Ownership | [Eye detail](140/recruitment-detail.png) | [Eye detail](160/recruitment-detail.png) |
| Minimum attrition | [Eye detail](140/attrition-detail.png) | [Eye detail](160/attrition-detail.png) |
| Regiments of Renown | [Recruitment](140/recruitment.png) | [Recruitment](160/recruitment.png) |
| The Locksmith with its stat card | [Hell Pit](140/ulu-ror-11.png) | [Bhagar](160/ulu-ror-11.png) |

## Campaign

- The registered date and chance are turn 15 and 5%. With the roll forced to succeed for the date check, Hell Pit failed on turn 14 and qualified on turn 15 at zero Skaven corruption. A non-Skaven settlement failed at 19 and passed at 20. Reducing corruption to zero left existing Pits open. The packaged script test checks a single 5% roll with three eligible settlements. The campaign checks staged the date, corruption and discovery to make the boundary repeatable.
- Clan Moulder could [field both regiments](skaven-both.webp). Throt paid 2,400 for a rank 9 Locksmith at zero corruption. The panel showed 600 upkeep. A fresh Host of Nagash campaign confirmed the same offer after corruption fell to zero. Nagash paid 2,160 after his discount. I put The Locksmith and an ordinary Abomination at 61% strength in his settlement, demolished the Pits and ended the turn. Both replenished to 81%. An existing save with an unused foreign Thing-Thing allowance lost just that allowance and offered the paid Locksmith. No free unit appeared.
- Removing the Pits before hiring cost Nagash 1,000 gold and removed the offer. Throt [kept both regiments](after-demolition.webp) after paying 1,000 to demolish. Both were still in his army on reload. After a [transfer](transfer.webp) from Nagash to Sammy Saltsprey, the same rank 9 unit (8078) moved from force 1 to 950. Handing the settlement to Khemri left the unit in that army and removed the recruitment allowance.
- Throt [disbanded on turn 1](cooldown.webp). With the Pits intact the regiment was [unavailable on turn 10](wait-one.webp) and [available on turn 11](rehire.webp). Rehiring cost 2,400 and produced unit 16381 at rank 9. Its death in a manual battle [put it back on cooldown](killed.webp). Reloading the turn 10 save and demolishing for 1,000 produced a different [turn 11 panel](revoked.webp). The Thing-Thing remained, with no offer of The Locksmith.
- The location was forcibly placed a second time in one test after demolition. The game retained the pool cooldown. Ordinary discovery marks a demolished site complete.

### Attrition

We took the normal campaign snapshots and applied the settlement check to real forces in a staged province. The figures below are the first unit's remaining strength in per cent, rounded to two places. The owner encamped. The neutral army had a force bundle with immunity to all campaign attrition. Whole models and hit points account for differences in rounding.

| Force | 99 corruption | 100 | Back to 99 |
| --- | ---: | ---: | ---: |
| Owner, encamped | 100 | 97.75 | 97.75 |
| Ally | 100 | 97.99 | 97.99 |
| Enemy | 100 | 97.75 | 97.75 |
| Neutral, immune | 100 | 98.00 | 98.00 |
| Khemri, outside the province | 100 | 100 | 100 |

When Nagash entered the settlement his unit stayed at 93.24% through another check at 100 corruption. A separate unit already reduced to 84.00% between checks took no additional damage. The packaged Lua tests also cover sea exclusion, partial losses, the last model and the last hit point. See the [campaign measurements](campaign.tsv).

## Manual battles

[Compare the two models in the same battle](pair.webp) · [Second view](other-view.webp)

The Locksmith is on the left in both pictures. I staged both at rank 9 and full health in the same army. Each has 52 melee attack, 38 melee defence, 120 base weapon damage, 400 armour-piercing damage and +20 bonus vs. Large. Both cause Terror. The Locksmith’s card lists Rejected Grafts in the fourth bullet.

A rank 9 ordinary Hell Pit Abomination had 12,100 HP, 50 armour, 5,000 mass, 58 speed, 25 charge bonus and 520 weapon strength. The Pits' unit had the same starting health. The game displays rounded speed and charge values.

| Condition | Armour | Mass | Speed | Charge | Weapon strength | Rampage |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| In irons, including exactly 6,050 HP | 70 | 6,250 | 44 | 13 | 520 | No |
| [First 30 seconds below half](escaped.webp) | 30 | 5,000 | 73 | 25 | 676 | Yes |
| [After 30 seconds](after-rampage.webp) | 30 | 5,000 | 58 | 25 | 520 | No |

The beast lost control under Rampage and regained it afterwards. It regenerated above half and crossed again without another escape. It then entered [another battle wounded](wounded.webp) at 4,368 HP with three uses of Hold Still-Still! and immediately broke free. The [ironwork and unit art](../../../art/locksmith/README.md) were made for this regiment. The cage stays on the model. The phase change, ability icons and statistics convey the escape.

**Rejected Grafts.** Both beasts regenerated at the displayed 12.1 HP per second. At the start of the matched depletion test both had 1,694 HP. The Locksmith had already regenerated 60 HP and then 456 HP during the threshold test. Its [ceiling](hplocksmith.png) was 7,530 HP and the [control's](hpcontrol.png) was 10,769. Total healing was 7,530 − 1,694 + 516 = 6,352 HP against 10,769 − 1,694 = 9,075 HP, a 30% reduction within one hit point. The [samples](healing.csv) include later enemy damage to the capped Locksmith. It never recovered that damage. The vanilla Too Horrible to Die and The Rats Emerge abilities remain attached. The lethal tests consumed the limited use. Neither produced a successful revival.

**Hold Still-Still!** The player interface rejected a [small lord](small.webp) and [Trolls](multiple.webp). A [Giant beyond 15 metres](distance.webp) required movement before the ability could fire. An [in-range Giant](valid.webp) stayed in place for 15 seconds, kept 30 melee defence, and could move again afterwards. The button has three uses with a 90-second recharge after the active phase. A direct scripted ability order can bypass the player interface's target check. Invalid-target evidence therefore uses the actual targeting cursor.

**Twisted Iron and Wallbreaker.** Repeated melee hits reduced a Giant's armour from 50 to 10. It stayed at 10 and returned to 50 after 15 seconds clear of contact. In the siege of Praag the beast [attacked a wall](siege.webp) and [opened a breach](breach.webp). The section's health fell from 1.0 to 0. The game’s [Wallbreaker tooltip](wallbreaker.png) says +50% damage against buildings and the [weapon tooltip](weapon.png) says +75%. The siege confirmed the breach. The precise multiplier remains unverified.

## Scope and reproduction

The [battle measurements](battle.tsv) include the field comparison, siege, armour test, transferred unit and subsequent battles. Battle times are in milliseconds. The first field comparison used the corrected army-scoped modifier. The siege and contact checks preceded the stat-card bullet points. Repeated field battles and both gallery cards use the final unit records. Test scripts placed forces, applied damage, issued orders, sampled live values and expedited campaign turns and victories in isolated copies. The core game resolved abilities, recruitment, wall damage and cooldowns.

For the [migration checks](migration.tsv), I made saves with the preceding local pack (SHA-256 `8a35f63e328c0f09f8ff905855f28842b0b41e68231b54c4ffcc3f8c23a9e4a4`). I loaded them with the current pack and a separate test script. The previous pack gave Clan Moulder two Thing-Things. Both unit IDs, 8088 and 8089, survived, and the Pits' scripted vanilla capacity bonus fell from +1 to 0. [The Locksmith was offered](pair-upgrade.webp) and 2,400 bought [a third beast](three.webp), unit 8090. A non-Skaven [cooling Thing-Thing](old-cool.webp) lost its old offer and gained [one paid Locksmith](cool-upgrade.webp). I also loaded the old foreign save with its original offer unused. The Lua fixtures cover the remaining combinations, including a fielded foreign unit and a Skaven replacement in progress.

The final [unassisted campaign](clean.webp) and [battle](clean-battle.webp) loaded the exact preview bytes with only this mod enabled.

From the repository, use `python preview/build_preview.py`, `python preview/check_preview.py` and `python tests/check.py`. Run `python art/check_full.py --verify-local` with the local reference files. Run `python workshop/full_gallery.py --build` for the [77-slide gallery](../../../workshop/r2.10/preview.html#slide-13). The Pits and The Locksmith occupy slides 13 and 14.
