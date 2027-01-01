# An Akshina Safe House

Reikland in Immortal Empires, Bechafen, 29 December 2026. These captures come from a 2560 × 1440 campaign in an isolated Proton profile. The preview ran alongside a separate test script. The script placed the house, set up the armies and recorded campaign calls.

## Discovery and building

| UI scale | Discovery | Building | Eye detail | Demolition |
| --- | --- | --- | --- | --- |
| 140% | [Story](140/discovery.png) | [All effects](140/akshina.png) | [Lord checks](140/akshina-detail1.png) | [Cost](140/price.png) |
| 160% | [Story](160/discovery.png) | [All effects](160/akshina.png) | [Lord checks](160/akshina-detail1.png) | [Cost](160/price.png) |

The discovery and description use the same passage about the innkeeper. The discovery needed no scrolling at either scale. The text ended 25 interface units above the bottom of the panel in both captures. All four effects were visible once each, in green, red, red and yellow order. Only the training line carried an eye. Both percentages displayed correctly and the trait stayed unnamed.

## Campaign observations

* **Save compatibility.** We placed the house with the preceding local preview, including the changes to locations 12–16. Both loads of that save kept the house, its opening turn, the 67,000 gold treasury, the five characters and the original 11 garrison units. We replayed the discovery for the captures. No dilemma appeared.
* **Ambushes.** We set four armies to Ambush stance at the start of the round. On both normal turn changes, with the house open and after demolition, the game exposed the enemies in Bechafen and Kappelburg without any stance commands from the Akshina. The enemy at Altdorf and our Lord in Kappelburg stayed in ambush. The two normal turns alone cannot tell us which ambushes the house breaks.
* **Isolating the Akshina.** We put the armies back in ambush and called the owner’s turn listener directly. With the house open, the mod ordered the enemy Lords in Bechafen and Kappelburg out of ambush and granted Reikland sight of them for one turn each. Kappelburg is across the provincial border in Talabecland. Both Lords appeared on Reikland’s visible character list. After demolition the same check issued neither command and left all four in ambush. The final two columns of the [ambush records](ambushes.tsv) show the commands recorded for each Lord.
* **Kislevite sight.** On opening, the house reported Karl Franz in Bechafen to eight Kislevite factions for one turn each. Moving our Lord from Kappelburg into Bechafen produced eight requests for that Lord alone. At the normal start of turn two in a separate branch, Karl was the only local Reikland Lord and the game sent seven requests. We saw Reikland’s view and recorded [the requests to the game](reports.tsv). We could not inspect the AI factions’ maps. A staged arrival by an Ostermark Lord in Bechafen and one by our Lord in Essen produced no such requests.
* **Training.** Felix Schmid gained a trait in the field at Nagenhof on the normal turn change. In a separate branch we replayed the turn check, resetting its timer between runs. A recorder passed each roll through to the campaign’s random number generator. Karl Franz, Alric Clauz in Essen and Felix received 5%, 20% and 5% checks. The Lord in Kappelburg and the Witch Hunter in Bechafen were excluded. After Alric succeeded, only the two 5% rolls remained. Sending the same turn notification twice produced no extra rolls. See [the replayed checks](training.tsv).

<details>
<summary>After a Lord earns the trait</summary>

[The game’s notification](160/trait-event.png) and [Alric’s character panel](160/character.webp) both show Assassin Training, Vanguard Deployment, +100 experience per turn and −20% enemy Hero action success chance against the Lord. The trait stayed at one point through another check, demolition and reloading.

After reloading the closed house, we read both Lords’ rank tooltips. On the first turn Alric in Essen gained 200 experience while Felix in the field gained none. To compare them under the same conditions we moved Alric into the field in Nagenhof alongside Felix. Over the next full turn Alric went from 200 to 300 and Felix stayed at 0. Both were rank 1 Empire Lords. See [the experience readings](experience.tsv). We checked the other two benefits in the native UI. We did not run a deployment or sample Hero action odds.

</details>

## Search and closure tests

The house was placed for testing. To check natural eligibility we called the live search separately with controlled turn numbers and occupied slots. The [region checks](regions.tsv) include Bechafen bordering Kislev, Kislev itself, Zavastra as a minor settlement and Altdorf as a distant capital. Turn 9 and two blocked capitals returned no location without rolling. On turn 10 the [38 eligible searches](search.tsv) each used one 8% roll, including the three attempts with both capitals free. The automated tests also check that there is no race restriction.

Each closure used a separate campaign branch. We clicked the demolition button in the game. For the other three we supplied event results to the loaded mod’s listeners using campaign characters and settlements. These checks cover how the mod responds to a sack or a Hero action. We did not fight a siege or resolve Hero missions through the campaign interface.

| Cause | Observed result |
| --- | --- |
| Manual demolition | The treasury fell from 67,000 to 66,500. The house stayed closed after reloading. |
| Sack of Bechafen | The house closed and Felix kept his trait. |
| Enemy Hero targeting the settlement | Failure in Bechafen and success in Essen left the house open. Success in Bechafen closed it. |
| Enemy Hero targeting a character | Failure in Bechafen and success in Essen left the house open. A critical success against the Witch Hunter in Bechafen closed it. Alric kept his trait. |

After each closure we reset the ambushes and replayed a turn check and a local arrival. All four armies stayed in ambush. No new sight requests, training rolls or trait awards followed. The [campaign records](campaign.tsv) show the building, region marker, gold and garrison. The five trait columns track Karl Franz (122), Alric (1065), Felix (1066), the fourth Lord (1067) and the Witch Hunter (1068). Each branch starts from its own save.

## Pack checks

All 434 preview checks and 17 base checks passed. Of 321 packed entries, only the English localisation, effect priorities and building effect order changed. Six strings changed. Two priorities swapped places and the building kept the same effect values. All 189 artwork files and the campaign script matched the previous pack byte for byte.

| Local preview | SHA-256 |
| --- | --- |
| Before | `d50c84498b1d4b76f6da492143d840164f50abba499b73d997f7d963daf267e1` |
| Tested | `1e7716ba569c043e21fca0f2f49810c7b7dc31b56b3e8901f34751fb63f265d4` |
