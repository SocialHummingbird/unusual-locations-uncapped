# Discovery rates with all options enabled

The two rates give the chance of any discovery on an eligible turn and the mean wait in eligible turns. The game pauses searches on the turn following a success. The last two columns distinguish the share of discoveries going to older types from the chance of finding one on a given turn. Older types include the vanilla locations.

The first nine cases reuse [the previous eligible rolls](../batch-06/rolls.tsv), with every type unused. The final rows hold up to eight qualifying older rolls fixed and vary the pool of unused types open to the race. Those pools include types without a suitable settlement.

| Location or older types remaining | Turn | Eligible old + new | r2.5 | Preview | Older share | Older per turn |
|---|---:|---:|---:|---:|---:|---:|
| Marienburg, Reikland | 20 | 44 + 9 | 10.79% / 9.27 | 11.04% / 9.06 | 88.61% | 9.78% |
| Marienburg, Lizardmen | 20 | 29 + 9 | 9.21% / 10.86 | 9.90% / 10.10 | 82.41% | 8.16% |
| Marienburg, Dark Elves | 20 | 25 + 9 | 8.64% / 11.57 | 9.49% / 10.54 | 80.23% | 7.61% |
| Marienburg, Greenskins | 20 | 23 + 9 | 8.31% / 12.03 | 9.25% / 10.81 | 78.92% | 7.30% |
| Skavenblight | 40 | 23 + 10 | 8.20% / 12.20 | 9.25% / 10.81 | 76.93% | 7.11% |
| Zanbaijin | 40 | 21 + 10 | 7.78% / 12.86 | 8.96% / 11.17 | 75.12% | 6.73% |
| Yuatek | 40 | 28 + 10 | 8.93% / 11.19 | 9.76% / 10.24 | 79.98% | 7.81% |
| Zharr-Naggrund | 40 | 24 + 10 | 8.30% / 12.04 | 9.32% / 10.73 | 77.38% | 7.21% |
| Altdorf | 40 | 45 + 10 | 10.72% / 9.33 | 11.01% / 9.09 | 87.34% | 9.61% |
| 0 older types | 40 | 0 + 10 | None | 5.91% / 16.92 | 0.00% | 0.00% |
| 1 older types | 40 | 1 + 10 | 1.00% / 100.24 | 6.59% / 15.18 | 12.58% | 0.83% |
| 8 older types | 40 | 8 + 10 | 6.63% / 15.09 | 10.44% / 9.58 | 53.52% | 5.59% |
| 10 older types | 40 | 8 + 10 | 6.63% / 15.09 | 10.44% / 9.58 | 53.52% | 5.59% |
| 11 older types | 40 | 8 + 10 | 6.63% / 15.09 | 8.39% / 11.92 | 53.52% | 4.49% |
| 20 older types | 40 | 8 + 10 | 6.63% / 15.09 | 8.39% / 11.92 | 53.52% | 4.49% |
| 21 older types | 40 | 8 + 10 | 5.32% / 18.81 | 6.34% / 15.78 | 53.52% | 3.39% |
| 30 older types | 40 | 8 + 10 | 5.32% / 18.81 | 6.34% / 15.78 | 53.52% | 3.39% |
| 31 older types | 40 | 8 + 10 | 4.01% / 24.96 | 6.34% / 15.78 | 53.52% | 3.39% |

## Method

For one search, calculate the exact distribution of successful rolls in each group. Shuffling gives every success the same chance to be first. With hit probability H, the chance of either search succeeding is 1 − (1 − 0.08H)(1 − retry × H). The retry drops from 12% to 8% above 20 remaining types, then to 4% above 30. These are calculations with eligibility held fixed. They are not a count of campaign turns played.
