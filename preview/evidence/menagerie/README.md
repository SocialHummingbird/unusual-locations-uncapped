# The Abandoned Menagerie

[Gallery preview](site-24.png) · [r2.11 tooltip](../full-art/160/png/24-zoo.png) · [Campaign guide](../../README.md) · [Local pack](../../../dist-preview/uncapped_unusual_locations.pack)

The Menagerie pays **200 gold** at the start of your turn, beginning the turn after discovery. The building and the regional effect show the current chance of an event. Hover over the eye to see where the odds change.

## In-game captures

Immortal Empires, Reikland, Altdorf. Game build 27229048 at 2560 × 1440. Both scales showed the full building without scrolling. Each had one yellow event line and the game’s own list of three defenders. The discovery and building use the same paragraph.

| UI scale | Discovery | Full building at −50 Control | Eye | Region at −50 Control | Recorded text and garrison |
| --- | --- | --- | --- | --- | --- |
| 140% | [Discovery](140/discovery.png) | [Building](140/zoo.png) | [Thresholds](140/detail.png) | [Region](140/region-ten.png) | [Readings](logs/140.txt) |
| 160% | [Discovery](160/discovery.png) | [Building](160/zoo.png) | [Thresholds](160/detail.png) | [Region](160/region-ten.png) | [Readings](logs/160.txt) |

| Control | Chance | 140% | 160% |
| ---: | ---: | --- | --- |
| 0 | 0% | [Building](140/stable.png) · [Region](140/region-zero.png) | [Building](160/stable.png) · [Region](160/region-zero.png) |
| −1 | 10% | [Building](140/one.png) · [Region](140/region-one.png) | [Building](160/one.png) · [Region](160/region-one.png) |
| −50 | 10% | [Building](140/zoo.png) · [Region](140/region-ten.png) | [Building](160/zoo.png) · [Region](160/region-ten.png) |
| −51 | 25% | [Building](140/below.png) · [Region](140/region-twenty-five.png) | [Building](160/below.png) · [Region](160/region-twenty-five.png) |

## Placement and payments

These are branches of an isolated test campaign. The test script staged ownership, regional income and Control, skipped AI turns and reopened the discovery for the captures. The game calculated the settlements’ income, Growth, garrisons and treasury. The public r2.11 pack is [archived separately](../../../dist-preview/r2.11/uncapped_unusual_locations.pack).

- **[First turn](logs/first-turn.txt).** With the same two eligible towns, Middenheim and Norden, the game made no roll on turn 9 and one 5% roll on turn 10.
- **[Income and slots](logs/discovery.txt).** In a separate campaign branch, Norden’s port and inland Middenheim qualified at 1,000. Grunburg, an inland minor settlement, failed at 1,002. An occupied Altdorf slot produced no roll when every other candidate was excluded. Norden and Middenheim failed at 999 on the following turn.
- **[Discovery](logs/discovery.txt).** The search tests recorded the real rolls and forced successes to inspect the candidate list. A separate test restricted the search to Altdorf and called it repeatedly. The tenth unforced roll succeeded. Creating the site left the treasury at 84,281 and reduced provincial Growth from 90 to 50. The first payment brought the treasury to 86,624 after 2,143 ordinary income.
- **[r2.11 save](logs/r2.11.txt).** For migration testing only, the script placed the old building one turn early. The old rate paid 1,200 on turn 10. After a separate campaign choice, the save held 83,366 gold. Loading it in the preview preserved that balance, the discovery record, the last check and the last payment. All three defenders remained.
- **[Consecutive turns](logs/turns.txt).** Ordinary turn processing took the treasury from 83,366 to 85,309 and then 87,252. Both increases were 1,743 normal income plus 200. On a separate [demolition run](logs/demolition.txt), the [500 gold button](140/demolition.png) took 83,366 down to 82,866. Growth rose from 30 to 70, the regional effect cleared and all three monsters left. The following turn ended at 84,609, exactly 1,743 more.

<details>
<summary>Event and reward tests · spoilers</summary>

The test script set Control immediately before the real owner-turn callback and logged each probability. It recorded no roll at 0, one 10% roll at −1 and −50 and one 25% roll at −51. The last natural roll missed. Forcing it to succeed triggered [Feeding the Exhibits](campaign/incident.png) after the last 200 gold took the treasury from 94,824 to 95,024. [Turn log and roster](logs/turns.txt)

The site closed, its slot became available and one hostile High Beastmaster appeared with a Feral Manticore, a Feral Carnosaur, a War Hydra and four units of Dreadspears. The saved hunt tracked force 946 through a reload and the arrival of the Halfling’s Kitchen in the same slot.

| Staged encounter | Game result |
| --- | --- |
| [Karl Franz attacks](campaign/owner-fight.webp) | [Pyrrhic victory](campaign/owner-end.webp). The army was destroyed. The Kitchen stayed, the hunt ended and Franz earned [The Last Ticket](campaign/victory.png). [Battle log](logs/hunt.txt) |
| Reload the victory | The [Lord’s trait](campaign/trait.png) showed Causes Fear and +25 Bonus vs Large. He still had one trait point, the hunt was closed and the treasury was unchanged. [Character sheet text](logs/trait.txt) |
| [The Beastmaster survives](campaign/remaining-end.webp) | Franz lost the ambush. Force 946 retained the Beastmaster and four units. The hunt stayed open and no trait was awarded. [Reload and survival log](logs/reload.txt) |
| [Middenland fights](logs/hunt.txt) | With Franz reinforcing, he earned the trait. With only Altdorf’s garrison reinforcing, he earned nothing. At Middenheim with no Reikland forces involved, the hunt closed and neither Lord gained the trait. |

The battles used the game’s autoresolve. The character sheet confirmed the two permanent effects. Manual combat damage and morale changes were outside these checks. The [incident text](logs/incident.txt) and [victory text](logs/victory.txt) came directly from the campaign panels.

</details>

## Reproducing the checks

Run these from the mod repository with the installed game data available.

```sh
python -B preview/build_preview.py
python -B tests/check.py
python -B preview/check_preview.py
python -B workshop/check_gallery.py
```

The automated campaign tests also exercise repeated turn callbacks, a surviving target after a defeat, removal without a qualifying battle and a live tooltip crossing both thresholds. The pack comparison checks the r2.11 assets and unrelated database rows. The 160% discovery and tooltip form the local gallery replacement. Both panels match the original game captures pixel for pixel.

The payment and first battle runs used the preview immediately before the last trait wording change. The final pack loaded that victory and the active hunt, ran the surviving-target, discovery and demolition checks and supplied the UI captures. Its SHA-256 is `c68a4714cf2bd712ac578708cee86392ed73d0e72da56f5ba861ae5bba660fd6`.
