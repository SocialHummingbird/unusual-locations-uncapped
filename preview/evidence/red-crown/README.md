# Red Crown Encampment

The Red Crown review in [r2.10](../../../dist-preview/r2.10/uncapped_unusual_locations.pack) changes the discovery, building text, order of the effects and one choice description. For this location the campaign rules, artwork, garrison and gameplay records match [r2.9](../../../dist-preview/r2.9/uncapped_unusual_locations.pack).

## In Immortal Empires

These are English campaign captures at 2560 × 1440. The discovery fits without scrolling. The removal warning appears above both green modifiers. The native garrison lists two Ungor Herds.

| UI scale | Discovery | Active camp | Decision pending | Hero investigating | After the chance expires |
| --- | --- | --- | --- | --- | --- |
| 140% | [Grunburg](140/discovery.png) | [Both triggers](140/active.png) | [Decision](140/decision.png) | [Investigation](140/investigation.png) | [Hero only](140/spent.png) |
| 160% | [Grunburg](160/discovery.png) | [Both triggers](160/active.png) | [Decision](160/decision.png) | [Investigation](160/investigation.png) | [Hero only](160/spent.png) |

The campaign used an isolated Reikland save and a separate test mod. A temporary copy of the preview exposed the existing campaign functions to stage Grunburg and exercise both decisions. We staged the pending tooltip states before the pop-ups opened. We used the unchanged preview for the 140% reload, normal turn change, payment reload and [Ubersreik tooltip](160/ubersreik.png). The preview contains no test code.

## Checks

- The turn 10 gate and single 8% roll were checked with the packaged Lua. With the date gate lifted in a test copy of the search, Grunburg qualified at −1 Control and 9 Tzeentch corruption, failed at 0 and 9, then qualified at 0 and 10. Altdorf failed the capital check. These tests did not measure the natural discovery rate.
- Both armies had +10% Ambush success chance and +1 Stealth in Reikland. Karl Franz lost both on entering Wissenland and regained them on his return. After a test teleport to Talabecland, the enemy army lost both at the start of its turn. They returned when it marched back into Reikland.
- An absent Hero, a Hero in another region and a Hero embedded in an army left the normal roll available. An independent Witch Hunter in Eilhart triggered the decision at the start of turn two.
- In Ubersreik, ordinary demolition took the treasury from 64,803 to 54,803 gold. Both Ungor Herds left the garrison and both armies lost the provincial bonuses.

<details>
<summary>Event outcomes, screenshots and campaign log</summary>

The [random event](outcomes/event.png) was exercised by repeating the normal 2% check in the test copy. Letting the cult spread reduced Grunburg’s settlement building from 100 to 50 health. The old camp kept its garrison and Hero prompt. [Eilhart](outcomes/second-site.png) received the new camp and its own roll. Both states survived a reload.

Without a destination, [Fight](outcomes/no-destination.png) removed the camp and created a hostile Great Bray-Shaman with seven Marauders, seven Ungor Herds and one Jabberslythe. The orders targeted Grunburg. The test ended before a siege began.

The [Hero decision](outcomes/investigate.png) moved a camp without a charge. At [1,999 gold](outcomes/no-gold.png), the paid option was unavailable. Moving an exhausted camp left its roll disabled. With neither funds nor a destination, the camp remained. Paying exactly 2,000 gold removed it and left the treasury empty.

On a normal [turn change](outcomes/next-turn.png), Eilhart offered the decision once. Payment reduced the treasury from 66,803 to 64,803 gold. The next reload kept the same balance, with no camp, second charge or repeated decision.

The [campaign log extracts](outcomes/campaign.txt) group the staged tests and reloads separately. The final two values of each army line indicate whether the army was at war with Reikland and whether it had the camp bonus.

</details>

The standalone Red Crown test preceded the [Breeding Pits changes](../locksmith/README.md). That intermediate pack had SHA-256 `8a35f63e328c0f09f8ff905855f28842b0b41e68231b54c4ffcc3f8c23a9e4a4`.
