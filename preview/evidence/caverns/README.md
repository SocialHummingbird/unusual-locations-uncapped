# Mad Cap Mushroom Caverns

[Local preview](../../../dist-preview/uncapped_unusual_locations.pack) · [Released r2.10](../../../dist-preview/r2.10/uncapped_unusual_locations.pack)

Tested on 29 December 2026 in single-player Immortal Empires, Steam build 27229048, under Proton. These are English campaign panels at 2560 × 1440. Each image is a crop of the game screen.

| UI scale | Discovery | Three surplus | Four surplus |
| --- | --- | --- | --- |
| 140% | [Grunburg](140/discovery.png) | [Inactive](140/caps.png) | [Active](140/four.png) |
| 160% | [Grunburg](160/discovery.png) | [Inactive](160/caps.png) | [Active](160/four.png) |

The discovery fits on one panel. The building keeps the court wizard’s second helping and the native Night Goblins (Fanatics) entry. The two Winds bonuses sit above miscast chance and Control. The event line changes from grey to yellow at four population surplus. At three, no event was pending. With four points at the end of turn one, the event opened at the start of turn two.

The [demolition button](140/price.png) showed 625 gold. Demolishing the original Caverns reduced the treasury from 63,928 to 63,303. The building record still holds 2,500, which the game divides by four for removal.

<details>
<summary>Both choices, garrisons and recruitment</summary>

| UI scale | One Cap Too Many | Keep the growers | Flush them out | A Taste for Mad Caps |
| --- | --- | --- | --- | --- |
| 140% | [Dilemma](140/dilemma.png) | [Caverns](140/growers.png) | [Squigs](140/squigs.png) | [Owen](140/trait.png) |
| 160% | [Dilemma](160/dilemma.png) | [Caverns](160/growers.png) | [Squigs](160/squigs.png) | [Gottfried](160/trait.png) |

- Discovering the Caverns at four and at five surplus opened the dilemma immediately. Both choices kept the surplus. Each new building dropped the event prompt. The garrison quantities matched the units in the settlement.
- Karl Franz and the Empire Secessionists both gained 20 reserve capacity and 20 percentage points of miscast chance. Keeping the growers raised both values to 40. The army in Axe Bite Pass received neither effect. A Night Goblin Shaman and Night Goblin Archers (Fanatics) joined the original Fanatics.
- Two Amethyst Wizards hired through Altdorf’s recruitment panel each gained +10 army reserve capacity and +5% personal miscast chance. Gottfried kept the trait after moving to Kemperbad in Talabecland, after demolition and on reload. Owen kept it in Altdorf after another demolition. Both armies lost the provincial effects when the building went.
- Flushing the growers out removed both army effects and replaced the Fanatics with five Squig Herds. The building showed −5 Control and −30 growth. Removing either final building cost 625 gold.

The [campaign measurements](campaign.tsv) list reserve capacity and miscast chance in that order for each army. A dash means the provincial effect was absent. The Wizard column lists the characters with the trait and their regions.

</details>

## Test conditions

We used an isolated Reikland save and a separate test mod to place the Caverns in Grunburg, set population surplus and repeat the choices. Natural discovery still requires a mountain climate or the Badlands, with a 5% roll from turn five when the search reaches this location. These staged tests do not measure spawn frequency.

At 160% a temporary copy exposed the existing campaign functions so the threshold check could run on demand. The 140% run loaded the unmodified preview from the save made after the first demolition and included a normal turn change. The preview contains no test mod or staging code.

The Caverns build tested here changed nine English strings and the tooltip layout compared with r2.10. All database tables, graphics and gameplay Lua matched. Its SHA-256 was `472bfc3c2d5df608dc6d2c64088573f197b36371204645ab2c542b9d789497a8`. The local preview now also includes the [Moon Empress’s Roost review](../roost/README.md).
