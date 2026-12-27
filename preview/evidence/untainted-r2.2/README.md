# Untainted in r2.2

English single-player Immortal Empires, Steam build 27229048, Proton 10, 27 December 2026. The screenshots show two later forms of Unusual Locations.

The game adds the signed building value to each of its seven corruption types. A positive value had been increasing all seven. Each corrected tooltip now shows the reduction in green. Follow the building names below for the full in-game tooltips.

| Building | Settlement | Local contribution in r2.1 | Local contribution in r2.2 | Untainted |
| --- | --- | ---: | ---: | ---: |
| [A Pilgrims’ Encampment](pilgrims.png) | Black Pyramid of Nagash | +2 | −2 | +2 |
| [Grail Chapel](chapel.png) | Altdorf | +2 | −2 | +2 |
| [Lizardmen Quarter](charter_lzd.png) | Marienburg | +8 | −8 | +8 |

## Loading an existing campaign

In an isolated copy of the game, a test script used the mod’s campaign functions to place the three buildings for Nagash. The r2.1 test build exposed those functions for staging. The campaign was saved on turn 1 with the buildings already present, then advanced to turn 2. The same turn 1 save was loaded with the unmodified r2.2 release pack and advanced again. A separate test script read the campaign values and helped select the buildings for screenshots. Neither test script ships in the release.

For each region, subtracting the reading taken before placement isolates the location’s contribution. The table above held for Undivided, Khorne, Nurgle, Skaven, Slaanesh, Tzeentch and Vampiric corruption as soon as the save loaded. The buildings stayed in place.

## After one turn

Skaven and Tzeentch corruption started at 35 and 25 in all three provinces so that the zero floor wouldn’t mask the changes. The table gives the total corruption in each province, including other sources.

| Province | Skaven with r2.1 | Skaven with r2.2 | Tzeentch with r2.1 | Tzeentch with r2.2 |
| --- | ---: | ---: | ---: | ---: |
| Great Mortis Delta | 35 | 31 | 25 | 21 |
| Reikland | 32 | 28 | 22 | 18 |
| The Wasteland | 41 | 25 | 31 | 15 |

The provincial contribution from buildings was 4 points lower in the Great Mortis Delta and Reikland and 16 points lower in the Wasteland for every corruption type. The campaign script log reported no script errors.

The [campaign readings](campaign.tsv) give the regional building contribution (`local`), provincial totals (`levels`) and the previous turn’s provincial building contribution (`buildings`). The initial `empty` rows are the baseline before placement.

## Release checks

- [226 pack and campaign checks](preview.txt) and [17 original settlement checks](original.txt) passed. The new regression check rejected the r2.1 pack.
- Two builds produced the same pack. Of 149 packed files, only the building effects table and English localisation changed. The differences were three signed amounts and two pieces of text for the Lizardmen charter.
- The [offline gallery](../../../workshop/r2.2/preview.html) keeps the launcher first. Only the Encampment image changed. All 48 full-size links, keyboard navigation, wrapping and the layouts at 688 and 390 pixels passed.
- The tested r2.2 pack has SHA-256 `a64a1f2511f2e1a5359f9a6b4034c0e798cb75ee7396f0d45095be27ea02ca6d`.
