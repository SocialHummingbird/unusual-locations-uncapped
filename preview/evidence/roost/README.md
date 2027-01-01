# The Moon Empress’s Roost

[Local preview](../../../dist-preview/uncapped_unusual_locations.pack) · [Public r2.10](../../../dist-preview/r2.10/uncapped_unusual_locations.pack) · [Campaign guide](../../README.md)

We tested Altdorf in a Reikland campaign in Immortal Empires at 2560 × 1440. The painting, building icon and building description match r2.10. The discovery fits without scrolling. The tooltip shows the current chance and the two Onyx Crowmen in the game’s own garrison list.

| UI scale | Discovery | No eligible Heroes | One Hero | Four Heroes | Eight Heroes | Eye detail |
| --- | --- | --- | --- | --- | --- | --- |
| 140% | [Altdorf](140/discovery.png) | [0%](140/zero.png) | [3%](140/one.png) | [6%](140/four.png) | [10%](140/eight.png) | [Progression](140/detail.png) |
| 160% | [Altdorf](160/discovery.png) | [0%](160/zero.png) | [3%](160/one.png) | [6%](160/four.png) | [10%](160/eight.png) | [Progression](160/detail.png) |

The [twelve readings](chance.tsv) include two Heroes at 4% and nine at 10%. With the tooltip open, moving a hostile Bright Wizard from Marienburg into Helmgart changed Altdorf’s chance from 0% to 3%. Moving him back returned it to 0%. A wizard from Middenland, at peace with Reikland, was still in Helmgart.

## Existing saves and removal

We placed the Roost in Altdorf in r2.10 and saved the campaign. The first preview showed both units in the tooltip but left the settlement army at 16 units. The fix refreshes an existing Roost once. The same save then loaded with 18 units, including two Onyx Crowmen. Saving and reloading kept the original discovery turn and both defenders.

The [removal button](140/price.png) charged 750 gold. The treasury went from 65,800 to 65,050. Demolition and a separate call to the settlement sack handler each removed the building, both units and the regional penalty. The garrison returned to 16. We simulated the sack without playing a siege.

The [campaign measurements](effects.tsv) include the settlement’s other modifiers. Each of the seven local corruption contributions went from −2 to 0 with the Roost and back to −2 on removal. Relations with Grand Cathay went from 0 to +10. An enemy Bright Wizard had −45 action success in Altdorf, −5 in Eilhart and −45 back in Altdorf. Refreshing the effect left it at −45. Removal restored −5. The friendly Lord stayed at 0.

The sighting check recorded one request per living Cathayan faction for Karl Franz and for an enemy Lord in Altdorf, 11 each. Putting the enemy Lord in ambush stance and running the arrival check left him in ambush stance.

<details>
<summary>Show the incident, both outcomes and the reloaded event feed</summary>

### A Feather on the Pillow

The Roost was in Altdorf. Both targets were Bright Wizards from the Empire Secessionists in Helmgart. The faction appears above the report. The body gives the Hero’s name, type, location and fate.

| UI scale | Mortal | Immortal |
| --- | --- | --- |
| 140% | [Ryszard Roxburger](140/mortal.png) | [Johann Maier](140/immortal.png) |
| 160% | [Ian von Rees](160/mortal.png) | [Pieter von Wulfen](160/immortal.png) |
| Event feed after reload at 140% | [Ian von Rees](140/reload-mortal.png) | [Pieter von Wulfen](140/reload-immortal.png) |

We repeated the normal chance check until it succeeded with one eligible Hero at a time. Ian’s family record had no living character afterwards. Pieter retained family member 16877, was wounded and had a recovery time of five turns. Neither counted towards a subsequent roll.

We deliberately triggered both outcomes against the same faction in one turn. Initially the later message replaced the details shown when hovering over the older entry. The reports now have separate keys. Both entries showed the correct name and outcome before saving and after reloading. Normal play allows one check per turn.

</details>

## Test conditions

An isolated game copy and a separate test mod supplied the saves, placed the Roost and moved characters. A temporary copy exposed the campaign functions for repeated rolls, the sack handler and the sighting checks. On a normal turn change ten eligible Heroes produced one 10% check at the start of Reikland’s second turn. The final reload and another turn change used the unmodified preview pack. No test helpers are included in it.

The scripted checks use the installed campaign scripts. They cover discovery from turn ten, one shared 8% roll, the provincial capital requirement and the caravan visit window. Staged placement in Altdorf bypassed discovery. We did not estimate the natural spawn rate from campaign turns.

Preview SHA-256 `f8b734f9acd08846cd89bd63b9d3154ebe366ae1b3f981534562bbcfe5e589e5`.
