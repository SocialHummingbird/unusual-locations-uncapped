# 32 · The Prophet of Doom

[Discovery and building tooltip in Eilhart](site-32.png) · [140%](140/prophet.png) · [160%](160/prophet.png) · [Eye at 140%](140/prophet-detail1.png) · [Eye at 160%](160/prophet-detail1.png)

The isolated Immortal Empires campaign used Reikland saves in Altdorf and Eilhart. I set Control and corruption directly and forced a successful roll in the normal search. The discovery and full starting tooltip in the gallery come from the same turn in Eilhart. Only those two panels belong in the gallery.

The game made no roll on turn 4. At −26 Control the first roll was on turn 5. At −25 a sack qualified on the day and nine turns later. Ten turns later it no longer qualified. The automated checks also cover the three eligible cultures, the 8% chance, occupied slots and ineligible owners.

## Income and garrison

| Control | Altdorf income | Eilhart income | Extra Flagellants | Unbreakable |
| --- | ---: | ---: | ---: | --- |
| −50 | 300 | 32 | [8](160/prophet.png) | Yes |
| −49 and −25 | 300 | 32 | [6](160/six.png) | Yes |
| −24 and −1 | [300](160/income-control-1.png) | 32 | [4](160/four.png) | Yes |
| 0 and above | [360](160/income-control0.png) | 38 | [4](140/recovered.png) | No |

The [Altdorf readings](logs/altdorf.txt) and [Eilhart readings](logs/eilhart.txt) cover the thresholds in both directions. Setting −50, −25 and 0 in turn simulated the two gains of 25 Control. The campaign check read the garrison effect directly. No battle was fought.

Eilhart kept its seven defenders alongside the congregation. In Altdorf the game displayed 20 units when eight Flagellants joined a 16-unit garrison. Four ordinary defenders dropped out of the displayed roster. The other buildings kept their garrison contributions.

Clicking the [750 gold demolition button](160/price-town.png) took the treasury from 33,162 to 32,412. Eilhart immediately returned to seven defenders and 42 income.

## Dilemma and later states · spoilers

At 99 Control with no corruption and at 100 with one point of Skaven corruption, nothing happened. [100 Control with no corruption](160/at100.png) made the dilemma available. Both choices used the same turn 10 save.

- [The doom was imagined](160/imagined.png) freed the slot and restored seven defenders and 42 income. The treasury stayed at 32,412.
- [The doom is real](140/real.png) gave Eilhart eight Flagellants in total and made the whole garrison Unbreakable, even while the test held back the spawn. Restoring a valid position produced one rank 30 Chaos Lord and 19 units targeting Eilhart. The [active building](160/active.png) replaced the dilemma prompt with the objective. Income still changed with Control. [Reloading](140/active.png) preserved the same Lord, force and target. Transferring Eilhart to Middenland removed the location, extra units and temporary effect.

The test removed the unengaged invader and called the campaign reward handler directly. [The incident](160/reward.png) and the Shrine are staged results. No turn was passed to the invader. No siege, manual battle or autoresolve was run. Combat performance, victory and defeat in battle remain untested.

## Shrine income and existing saves

The first staged Shrine restored Eilhart's income to 42. The original +5% effect targeted the province and had no effect on the income of its settlements. The corrected effect targets the regions in the owner's province. The [160% Shrine tooltip](160/shrine.png) keeps the game's local province label.

| Reikland settlement | Without Shrine | With Shrine |
| --- | ---: | ---: |
| Altdorf | 368 | 385 |
| Eilhart | 42 | 44 |
| Grunburg | 84 | 88 |
| Ubersreik | 63 | 66 |

The [income readings](logs/shrine.txt) compare a saved Shrine with the same towns without it. After Grunburg passed to Middenland, it earned 80 with or without Reikland's Shrine. The other three towns kept the bonus. I forced an income recalculation in neighbouring towns after removing the Shrine, without advancing the turn.

The [r2.11 saves](logs/r2.11.txt) came from a separate turn 1 test in Altdorf. Loading the [queued choice](160/queued.png) presented the dilemma once. Dismissing it returned the original 16 defenders and 400 income, with no change to the treasury.

The accepted r2.11 invasion kept the same rank 30 Lord, army and target through reload and four Control changes. The garrison kept all eight Flagellants and Unbreakable. Its [staged Shrine at 140%](140/shrine.png) raised Altdorf's income from 360 to 420, with four Flagellants and a Warrior Priest. The [migration log](logs/migration.txt) records both saves. The [Eilhart log](logs/transfer.txt) covers the new invasion save and change of ownership.

## Local verification

The base, preview and gallery suites passed 17, 541 and 79 checks respectively. The checks include the location selector, native effect values and rosters, save handling, staged campaign callbacks, both decision paths and the comparison with r2.11. The gallery check covers the published images. The new [local pair](site-32.png) was checked separately against both source panels pixel for pixel. The Workshop pack and public gallery are unchanged.
