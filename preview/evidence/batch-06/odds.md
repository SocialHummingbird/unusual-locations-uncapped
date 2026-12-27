# Discovery rates

Each cell gives **chance of any discovery per turn / mean turns until a discovery / chance per turn of an r2.4 type**. The last figure includes the game's original locations. The alternate calculation keeps the worldwide discoveries in both searches but leaves them out of the count for the second roll. The playable preview uses the full count.

The first four cases use turn 20, Marienburg as the sole free port capital and the four subcultures in [the placement tests](../../../tests/campaign.lua). The next five use turn 40 for Skaven in Skavenblight, Nurgle in Zanbaijin, Lizardmen in Yuatek, Chaos Dwarfs in Zharr-Naggrund and the Empire in Altdorf. Yuatek is a minor inland settlement. Conditions stay fixed at zero Control, zero corruption, 600 regional income, no qualifying buildings, contacts, recent battles, ruins or visitors. All types start unused. These are estimates up to the first discovery, excluding the cooldown.

The last seven rows are examples of depleted pools. Keep up to eight original candidates with Zanbaijin’s chances. Extra unplaced older types in those rows pass the turn and race check but lack a suitable settlement.

| Region or scenario | Eligible | r2.4 | Preview | Alternate count |
| --- | --- | --- | --- | --- |
| Marienburg, Reikland | 33 + 11 | 10.083% / 9.92 / 10.083% | 10.793% / 9.27 / 8.310% | 10.793% / 9.27 / 8.310% |
| Marienburg, Lizardmen | 18 + 11 | 7.218% / 13.85 / 7.218% | 9.208% / 10.86 / 5.685% | 9.208% / 10.86 / 5.685% |
| Marienburg, Dark Elves | 14 + 11 | 6.188% / 16.16 / 6.188% | 8.640% / 11.57 / 4.823% | 8.640% / 11.57 / 4.823% |
| Marienburg, Greenskins | 12 + 11 | 5.586% / 17.90 / 5.586% | 8.309% / 12.03 / 4.331% | 8.309% / 12.03 / 4.331% |
| Skavenblight | 10 + 13 | 4.839% / 20.66 / 4.839% | 8.198% / 12.20 / 3.605% | 8.198% / 12.20 / 3.605% |
| Zanbaijin | 8 + 13 | 4.006% / 24.96 / 4.006% | 7.778% / 12.86 / 2.964% | 7.778% / 12.86 / 2.964% |
| Yuatek | 15 + 13 | 6.294% / 15.89 / 6.294% | 8.934% / 11.19 / 4.756% | 8.934% / 11.19 / 4.756% |
| Zharr-Naggrund | 11 + 13 | 5.048% / 19.81 / 5.048% | 8.303% / 12.04 / 3.767% | 8.303% / 12.04 / 3.767% |
| Altdorf | 32 + 13 | 9.800% / 10.20 / 9.800% | 10.718% / 9.33 / 7.820% | 10.718% / 9.33 / 7.820% |
| 1 remaining, eight or fewer qualify | 1 + 13 | 0.998% / 100.24 / 0.998% | 9.999% / 10.00 / 0.714% | 9.999% / 10.00 / 0.714% |
| 8 remaining, eight or fewer qualify | 8 + 13 | 6.629% / 15.09 / 6.629% | 10.277% / 9.73 / 3.916% | 12.777% / 7.83 / 4.868% |
| 15 remaining, eight or fewer qualify | 8 + 13 | 6.629% / 15.09 / 6.629% | 10.277% / 9.73 / 3.916% | 12.777% / 7.83 / 4.868% |
| 20 remaining, eight or fewer qualify | 8 + 13 | 6.629% / 15.09 / 6.629% | 7.778% / 12.86 / 2.964% | 12.777% / 7.83 / 4.868% |
| 21 remaining, eight or fewer qualify | 8 + 13 | 5.317% / 18.81 / 5.317% | 7.778% / 12.86 / 2.964% | 10.277% / 9.73 / 3.916% |
| 30 remaining, eight or fewer qualify | 8 + 13 | 5.317% / 18.81 / 5.317% | 7.778% / 12.86 / 2.964% | 10.277% / 9.73 / 3.916% |
| 31 remaining, eight or fewer qualify | 8 + 13 | 4.006% / 24.96 / 4.006% | 7.778% / 12.86 / 2.964% | 7.778% / 12.86 / 2.964% |

## Method

[Inputs](rolls.tsv) give the place, second roll with the full count and with the older count, then per-type percentages before and after the additions. [Calculator](odds.py) counts successes among old and new types. With a random search order, each successful type has an equal chance of coming first. When the chance that one search finds anything is *p*, the per-turn chance is *1 − (1 − 0.08p)(1 − bp)*, where *b* is the second roll. The mean waiting time in turns is the reciprocal.

The separate turn-40 map check compared 16,000 paired rows from the installed placement scripts, with identical owners and conditions in the two builds. These included the campaign map’s occupied starting settlements and a sweep across owner subcultures using fixed neutral conditions. Every row gained 13 candidates and retained its earlier set. The test uses a single available settlement at a time. It measures eligibility, not the distribution of discoveries in played campaigns.
