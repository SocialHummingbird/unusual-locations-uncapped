# The Wretched Wreck · Immortal Empires

[How to play](../../README.md#location-71--the-wretched-wreck) · [Catalogue](../../../LOCATIONS.md#all-71-locations) · [Artwork record](../../../art/batch-08/README.md)

r2.11 release tests, game build 27229048. The Wreck supplies real port income and supports Pirate Coves inland. An inland settlement still has no port slot or navigable water. The mod also lets the Blessed Dread count a capital with a Wreck towards Black Ark recruitment.

## What was tested

These were separate single-player campaigns in isolated copies of the game. A separate test pack set up positions, read campaign state, advanced turns and supplied repeatable test sites. The screenshots show the game UI. The logs are selected lines from those runs. Cases with several Wrecks, AI owners or early placements deliberately bypass the normal search. Pirate actions, construction, demolition and the two post-battle choices used the campaign UI. Settlement battles were autoresolved.

| UI scale | Discovery | Building | Eye details | Settlement defence |
| --- | --- | --- | --- | --- |
| 140% | [Incident](140/discovery.png) | [Full tooltip](140/wreck.png) | [Income](140/wreck-detail1.png) · [Pirates](140/wreck-detail2.png) | [Garrison](140/garrison.webp) · [Crew](140/crew.webp) |
| 160% | [Incident](160/discovery.png) | [Full tooltip](160/wreck.png) | [Income](160/wreck-detail1.png) · [Pirates](160/wreck-detail2.png) | [Garrison](160/garrison.webp) · [Crew](160/crew.webp) |

**Earlier save.** A copy of the previous 70-location campaign loaded on turn 3 with Altdorf’s Gyrocopter Landing Ground in place. The Wreck started unused. Its eligibility check returned nothing on turn 4. On turn 5 the third explicit call succeeded and selected Eilhart. The game’s placement function installed the new slot alongside the existing Altdorf story. This exercises the real roll and placement separately from the chance of a search starting. [Owner and port readings](logs/owner.txt)

**Automated cases.** The packaged campaign scripts got no roll with all slots occupied, one 4% roll for two eligible regions, a random choice on success and no choice on failure. The simulations also exercised the other 70 locations, removal and reuse, old records and cooldowns. Reversing only the Wreck additions recovered the previous local pack byte for byte. The live save was a sample of ongoing stories and rights.

## Port behaviour

| Test | Result |
| --- | --- |
| Native port wealth | Grunburg went from 40 to [240](campaign/flat.webp). Giving the province +20% port income raised it to [280](campaign/port-bonus.webp). Unrelated inland Ubersreik stayed at 40. Altdorf’s real port took the same modifier, raising settlement wealth from 400 to 420. |
| Native technology | In a separate run the Empire immediately researched `wh2_dlc13_tech_emp_economy_1_a`. The +10% raised Grunburg from 240 to 260, Altdorf from 400 to 410 and Marienburg from 399 to 419. Faction income went from 4,472 to 4,522. |
| Existing port | With +5% general income and +20% port income, Marienburg went from 439 to 689. The increase of 250 matches one ship. It kept its port slot. [The Awakening](campaign/coast-owner.webp) retained its port and had four pistol mobs including the two already there. |
| Growth and trade | At installation Grunburg’s provincial growth went from 105 to 135, production from 0 to 5 and the garrison from zero to two pistol mobs. Golden Idols appeared in the faction’s trade resources on recalculation. Production is independent of finding an export buyer. |
| Removal | [Demolition](campaign/demolish.webp) took 118,805 gold to 117,805. Growth dropped by 30, the two mobs left and production went to zero. After the economy refreshed the town was back at 40 and the faction had lost access to the resource. A second demolition with a Cove present cost the same. |
| Campaign geography | Inland settlements retained a false `is_port()` result and an empty port interface. No dock slot, sea lane, embarkation, automatic sea trade route or adjacent sea region was added. The Wreck leaves the Temple of Manann and water checks alone. |
| Scripted major ports | A staged Blessed Dread faction held two real major ports. Giving Karaz-a-Karak a Wreck added one entry to Lokhir’s own list. His AI counter changed from 0 to 1 at the third qualifying major port, stayed 1 after reload, and reverted to 0 on removal. A minor settlement added nothing. An existing major port counted once. No Black Ark was spawned in the test. |
| Other checks | The installed Tilean Traders and Nagash Mortarch scripts check the underlying port flag. Those checks are unchanged. The test did not play through the objective or test every port-based campaign bonus. |

The initial flat wealth effect on the foreign building failed to pay the host. The final pack uses a regional marker and a conditional port wealth effect on the host’s primary building. The 1,135 records are alternatives for different settlement chains and levels. They have no effect without the marker. The single green income line on the Wreck describes this contribution. The amount in the settlement breakdown can lag until recalculation.

## Pirate Coves

**Real ports.** At [Altdorf](campaign/port-captain.webp) the Captain paid 2,100, went from rank 1 to 2, spent all movement and received 15 turns of exhaustion. The faction received the 15-turn price increase and the target gained one turn of security. In upgraded Altdorf a second pirate faction could establish a Cove beside Noctilus’s Cove and Clan Gnaw’s undercity. The [Marienburg victory panel](campaign/port-sack-cove.webp) offered 1,949 for establishing a Cove against 3,898 for an ordinary sack. The town stayed with its previous owner. The vanilla inland controls offered neither founding route. [Captain readings](logs/captain.txt) · [Occupation readings](logs/sack.txt)

**Inland.** The installed actions require a coastal target. The Wreck supplies a separate button and uses the game’s own Pirate Cove slot and building panel. A discovery alone creates no Cove. Normal single-player discoveries belong to the human player, so the following player-side purchases used staged foreign Wrecks.

1. **Captain at Grunburg.** A Captain in reach with 1,699 gold saw a [disabled order](campaign/poor.webp). With funds the [1,700 gold order](campaign/certified-captain.webp) reduced the treasury from 28,000 to [26,300](campaign/certified-paid.webp). Movement fell to zero. The character went to rank 2 and received the same exhaustion, price increase and security effects. Another Captain’s [quote](campaign/recent.webp) at an equivalent site rose to 2,550.
2. **Construction.** In a separate run, [ordering a Smugglers’ Cove](campaign/cove-construction.webp) cost 2,500. [One turn later](campaign/smugglers.webp) its own wealth was 200 and the pirate’s income had risen from 3,590 to 3,790. Reload preserved the Wreck and the working Cove.
3. **Removal in either order.** Removing the Wreck ended its benefits. The [existing Cove](campaign/surviving-cove.webp) remained usable. Dismantling its building left the pirate’s empty native slot. Placing a Wreck over that slot worked. Removing the Cove manager separately by test command left the Wreck intact.
4. **Sacking Ubersreik.** [The defenders](campaign/battle.webp) included the two pistol mobs. Harkon chose [Sack](campaign/sack.webp). The game reported 477 base loot. Accepting the [239 gold offer](campaign/sack-price.webp) reduced 26,681 to [26,442](campaign/sack-paid.webp). A new empty Cove appeared. The Empire kept the town. Other loot and post-battle modifiers can change the net proceeds.
5. **AI admiral.** A Dreadfleet Captain was placed at the player’s Grunburg. On its own unskipped AI turn the faction paid 20,308 → 18,608 and acquired a Cove and the cooldown. [Player demolition](campaign/price-ai.webp) cost 118,911 → 117,911 and left the AI’s Cove intact. The test supplied the Captain’s position. The mod does not direct pirate armies or Heroes to travel to a Wreck.

**Differences from the native actions.** A pirate must be acting on its turn against a foreign, targetable inland Wreck and have no existing manager of its own there. The Captain must be free, in the region, have an unused action and be able to reach the settlement. The script uses 375 plus 50 per built tier, counting tier zero as one, then applies the game’s action cost modifier. This reproduces the sampled prices. It spends movement and awards 1,000 experience to match the observed rank change. The engine did not expose the precise native experience award. The button does not issue a pathfinding order or replay every native agent action callback. The army option is a same-turn purchase after Sack for half the reported base loot rounded up. It belongs to the victorious Lord. Eligible AI characters buy automatically if they can afford it.

The packaged listener tests also reject stale prices, a different faction or Lord, an expired sack, a wounded or embedded Captain, a Captain at sea or out of reach, exhaustion, a spent action, insufficient funds, a second purchase, a failed slot allocation and an order after demolition. The AI sack route, multiplayer synchronisation and interaction with every third-party outpost were not played through.

## Visibility and loss

[Visibility readings](logs/vision.txt) include region visibility, character visibility and the character’s hidden flag. The player test used a distant Vampire Coast faction.

- [Praag](campaign/line-of-sight.webp) and both Boyars became visible. [After removal](campaign/vision-ends.webp) the town stayed explored and both Lords dropped out of current sight on the following turn.
- The [Silver Road](campaign/silver-road.webp) appeared across three regions held by Dwarfs and Greenskins. A moving Warboss stayed visible. Mount Squighorn changed hands without breaking sight. The neighbouring province stayed outside the effect.
- Transferring the Wreck’s own settlement away and back left it without the ship, production, garrison or port marker. Forced abandonment of Nan-Gau also cleared the site. Sight can introduce previously unknown factions. The player met both Cathayan factions in that test. There is no separate diplomacy command.
- Reviving the Dread Rock Privateers and changing ownership in Reikland produced four region visibility calls for the returning faction. The AI’s internal map could not be inspected through the player visibility lists. A separate simulation checked that dead factions were skipped. The mod never reveals individual characters or resets other sources of intelligence. No live ambush test was completed.

## Build and review

The r2.11 pack SHA-256 is `21bcc9e0c9968d60a8ca8cd881654cc6e16687550336c19803d0ff210302ad0e`. It contains the gameplay pack only. Local test commands, saves, source paintings and the game’s reference art are excluded. The final build was used for the two tooltip scales, legacy save and technology test. The earlier controlled trials informed the implementation and were run during development.

Run from the repository root with the installed game data available.

```sh
python -B preview/build_preview.py
python -B tests/check.py
python -B preview/check_preview.py
python -B art/check_full.py --verify-local
python -B workshop/wreck_gallery.py
```

The [release gallery](../../../workshop/r2.11/preview.html#slide-84) contains 84 slides. The launcher stays first, all nine regiments retain their positions and the Wreck closes the gallery. The previous 83 images and the cover matched the preceding offline review byte for byte. The [reference record](../../../art/batch-08/requests.json) identifies the five vanilla originals used for the local comparison.
