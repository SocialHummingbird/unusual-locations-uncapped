# The Halfling’s Kitchen

[Gallery preview](site-26.png) · [r2.11 tooltip](../full-art/160/png/26-kitchen.png) · [Campaign guide](../../README.md) · [Local pack](../../../dist-preview/uncapped_unusual_locations.pack)

A Windmill in Couronne will tempt the cook. The Farm on its own won’t. Once the cook has unpacked, you can put up a barracks in its place and keep the Kitchen.

## Discovery and progress

Immortal Empires, Reikland, game build 27229048 at 2560 × 1440. The Kitchen keeps its painting, building icon and 250 gold removal price. The [gallery image](site-26.png) pairs the discovery with the first tooltip. The discovery contains only the story. Both UI scales showed the whole tooltip and the event buttons without scrolling.

| UI scale | Discovery | Building and progress | Regional effect | Recorded text |
| --- | --- | --- | --- | --- |
| 140% | [Discovery](140/discovery.png) | [0/3](140/kitchen.png) · [1/3](140/one.png) · [2/3](140/two.png) | [Altdorf](140/region-start.png) | [140%](logs/140.txt) |
| 160% | [Discovery](160/discovery.png) | [0/3](160/kitchen.png) · [1/3](160/one.png) · [2/3](160/two.png) | [Altdorf](160/region-start.png) | [160%](logs/160.txt) |

## Where the Kitchen can appear

The [placement checks](logs/placement.txt) used a separate profile. I placed buildings in campaign settlements and called the Kitchen’s actual eligibility check. For the other five races I checked the existing owner’s eligibility and the settlement condition separately. I ran the full search as Reikland.

| Settlement | What qualified | What didn’t |
| --- | --- | --- |
| Altdorf | Empire farm at both tested levels | Main building, port and Tavern |
| Ubersreik | — | Minor settlement building and Growth from elsewhere in Reikland |
| Couronne | Windmill | Farm |
| Nan-Gau | All three levels of both Growth chains | Main building alone |
| Karaz-a-Karak | Brewery | Main building alone |
| Castle Alexandronov | Roadhouse | Main building and port together |
| Karak Krakaten | Big Slab | Main building alone |

I set the search turn and reserved other slots. Turn 4 gave no roll. On turn 5, two qualifying buildings in Altdorf and one in Eilhart produced two candidate towns and a single 5% roll. Reserving Altdorf left Eilhart. Reserving both removed the roll. I forced success after recording each roll to inspect the candidate list. Both towns stayed eligible when I brought provincial Growth down to zero. Ubersreik stayed ineligible.

## When the cook counts casualties

I [ended turns in matching saves](logs/turns.txt) with Karl Franz’s Halberdiers at 25% strength. A test script injured the units, placed the Kitchen in Altdorf for one branch and skipped AI turns. The game handled replenishment and the owner turn.

| Where Karl Franz started | Without the Kitchen | With the Kitchen in Altdorf |
| --- | ---: | ---: |
| Altdorf | 36.67% | 56.67% |
| Eilhart, also in Reikland | 35% | 35% |

The Kitchen added **20 percentage points** in Altdorf. The Halberdiers reached 88.33% on turn 11 and full strength on turn 12. The counter stayed at 2/3 on turn 12. The cook checks **after replenishment**. Both injured armies in Eilhart earned nothing for the Kitchen in Altdorf.

<details>
<summary>Feasts, hiring and existing saves · spoilers</summary>

### The garrison and the next event

I [replayed owner turn checks](logs/kitchen.txt) to stage the two feasts. Two injured armies earned one joint between them. The first three added three units of Ogre Bulls, reset the counter and brought Growth down from 160 to 130. The second three made one unit available for hire. Upgrading and removing the farm left progress intact in both stages.

| State | 140% UI | 160% UI |
| --- | --- | --- |
| Room for One More? | [Incident](140/feast.png) · [Garrison](140/regular.png) | [Incident](160/feast.png) · [Garrison](160/regular.png) |
| The Late Sitting | [Incident](140/dinner.png) · [Waiting](140/waiting.png) · [Region](140/region-waiting.png) | [Incident](160/dinner.png) · [Waiting](160/waiting.png) · [Region](160/region-waiting.png) |
| Two waiting | [Paused](140/cap.png) | [Paused](160/cap.png) |
| One waiting, one in service | [Hiring available](140/mixed.png) | [Hiring available](160/mixed.png) |
| Both in service | [No hiring prompt](140/fielded.png) | [No hiring prompt](160/fielded.png) |
| One place free | [Cooking again](140/resumed.png) | [Cooking again](160/resumed.png) |

### The two places

I [selected Karl Franz](campaign/enlist.webp) and used the [hire button](campaign/hire.webp). His army grew from 9 to 10 units. The treasury stayed at 89,075. The [next hire](logs/hiring.txt) raised this faction’s upkeep from 4,640 to 5,019. A Lord in Eilhart and a full army in Altdorf could not spend a waiting unit. A unit of Maneaters from another source took no place.

A hired unit still occupied a place in Eilhart. Removing one hired unit let the cook roast another joint on the next qualifying check. In a separate test, a second Lord hired unit 8125. I used the campaign script to [destroy his army](logs/lost-army.txt). The next check moved the counter to 1/3 while unit 8122 remained in Karl Franz’s army.

### Save compatibility and demolition

The [comparison](logs/transfer.txt) uses three saves staged on the published r2.11 pack. The preview retained [two joints](160/two.png), [the first feast](140/legacy-regular.png) and [one unit waiting alongside one in service](160/legacy-late.png). The first two kept the later reward hidden. Repeating the owner turn callback left progress unchanged.

I also [saved the preview at 2/3 and again just after the next feast](logs/lost-army.txt). The first save awarded one unit on the next qualifying check. Reloading the second and repeating the same turn left one unit waiting, one in service and the counter at 0/3.

[Demolishing the Kitchen](160/demolition.png) lowered the treasury from 82,073 to 81,823. The slot cleared, the garrison lost all three Bulls and Growth returned to 160. The pantry effect and waiting unit disappeared. Unit 8118 remained in Karl Franz’s army. A further hiring request produced nothing.

</details>

## Verification

The test controller ran in a separate pack. The [campaign tests](../../../tests/stories.lua) cover placement, the counter, local hiring, the two places and removal. The [preview checks](../../check_preview.py) compare the pack with r2.11 and [check the wording and garrisons](../../check_tooltips.py). The original mod and published gallery have their own checks.

The turn comparison and hire button used the first working preview. The final build adds the observed timing to the tooltip and separates the two hiring counts. Its campaign mechanics are unchanged. The final preview has SHA-256 `f67446dce89d83bb5a6cb6be253063c6061478d4efe725eeafef2ec5bc19d061`.
