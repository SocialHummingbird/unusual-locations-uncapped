# Does the Long Range Waaagh! make the guns shoot wide?

**Withhold the proposed −30% accuracy penalty.** We could not establish a reliable penalty to aim. The +90 test also changes direct damage. Neither trial effect ships.

[Compare every position](index.html) · [Campaign orders](../logs/range-orders.log) · [Battle, ammunition and camera](../logs/range.log) · [Flashes](impacts.csv) · [Matched results](range-summary.log)

Six rank-zero Empire Mortar regiments each spent 88 shells aiming at bare ground 274 metres away. We used the same battlefield three times, swapped the batteries between positions and compared their spreads on the same ground. These are real game shots. We staged the orders, enemy, positions, firing orders and camera. We did not use the campaign accuracy number as evidence of spread.

| Battery in the battle log | Campaign unit | Isolated trial at recruitment | Spread relative to ordinary guns on matched ground |
| --- | --- | --- | --- |
| 13 and 19 | 564 and 9379 | Starting unit and fresh control | 1.00 |
| 15 | 9375 | Artillery filter, −30 | 1.07, individual positions 1.13, 0.98 and 1.10 |
| 16 | 9376 | Artillery filter, +90 | 1.01, positions 1.07 and 0.94 |
| 17 | 9377 | Basic effect, −30 | 1.07, positions 1.21, 1.00 and 1.02 |
| 18 | 9378 | Basic effect, +90 | 0.98, positions 0.91, 1.11 and 0.93 |

Battery 14 was an Anvil comparison held back from the firing line. The two test routes used the artillery-filtered `unit_stat_bonus_accuracy` and the stock `wh3_main_effect_force_stat_accuracy` with `unit_stat_bonus_accuracy_mod`. Extra armour identified the four treatment groups without changing their projectiles. Both +90 orders changed direct base damage from 100 to 190. Direct AP stayed 30 and the explosion stayed 60 plus 16 AP. Reload stayed 19 seconds. The two isolated −30 orders left direct damage at 100. This is separate from testing an accuracy change alongside other damage modifiers.

## Measurement and limits

- Runs A, B and C yielded 472, 502 and 479 separable flashes out of 528 shells each. Use the locked B and C sequences and the first controlled A sequence in the log. We discarded a preliminary B recording after detecting a camera height change.
- We captured the middle 2,560 × 540 pixels of the screen at 22 fps, halved each dimension, then separated contiguous orange flashes across frames. The scripts give the exact thresholds and window. We restricted B to its first 330 seconds to exclude the end of the test.
- Each radius is the root mean square distance from that battery’s mean impact in a run, in original screen pixels. We averaged repeats in a position, divided by the control in the same position and took the geometric mean of those ratios. A value above one indicates a wider observed pattern.
- Smoke, merged flashes, a hillside fire and the bounds of the observation window limit the measurement. The intervals in the log resample detected flashes within each run. They all include one and do not capture run-to-run variation. This test does not establish that the setting can never affect accuracy.

To recompute from the included candidates, run `python results.py` then `python report.py` here with NumPy. The local recordings match [these digests](clips.sha256). To analyse a new clip use `python extract.py lanesA.mkv`, then `python hits.py lanesA.npy`, with FFmpeg, NumPy and SciPy. The names A, B and C determine the order of the batteries.
