# A Temple of Manann

We tested the local preview in Immortal Empires as Reikland on 30 December 2026. We used a separate game profile at 2560 × 1440, placed the locations by script and added three Lords to compare them with Karl Franz. We kept a copy of the previous preview, including the unreleased changes to locations 12–17.

| UI scale | Discovery | Building | Eye | Demolition |
| --- | --- | --- | --- | --- |
| 140% · Marienburg | [Discovery](140/discovery.png) | [Full tooltip](140/manann.png) | [Sea protection](140/manann-detail1.png) | [625 gold](140/price.png) |
| 160% · Isle of Wights | [Discovery](160/discovery.png) | [Full tooltip](160/manann.png) | [Sea protection](160/manann-detail1.png) | [625 gold](160/price.png) |

We replayed the discovery for the screenshots. The same short passage fitted both displays without a scroll bar. Each building showed the +30% movement line, sea protection and closure once, in green, green and red. Only sea protection carried an eye. The temple adds no garrison units or dilemma.

## Movement and an existing save

The previous pack already granted the movement even though both locations used the same key. The regional record for **The tunnel roads** had replaced the definition for **The Temple Road**. We separated the army effects from the regional effect.

| Effect | Key | Scope | Value |
| --- | --- | --- | --- |
| The Temple Road | `ulu_temple_road` | Army | +30% movement for an army starting in the province |
| Manann’s Blessing | `ulu_manann` | Army | Immunity to attrition while in protected waters |
| The tunnel roads | `ulu_passage` | Region | +40% movement and −40 ambush defence in the Burrow region |

The temple was in Altdorf and the Burrow was in Eilhart. On the first normal turn change, Karl Franz went from 2,518 to 3,147 movement points. The gain of 629 points is 30% of his base allowance after rounding. His earlier total already included other modifiers. The Empire Secessionists’ Lord in Eilhart had a movement modifier of zero. We read the ambush penalty from the regional effect.

We moved two armies across the provincial border by script on turn two and saved with both locations active. On loading the old save, only armies already carrying the old movement effect received its replacement. No new discovery fired. The locations kept their original opening turn, 27 Skaven corruption and the same garrisons. The following table shows movement points and the combined movement modifier reported by the game.

| Lord | Turn two start | Saved position | Before upgrade | After upgrade and reload | Next normal turn |
| --- | --- | --- | --- | --- | --- |
| Karl Franz · 122 | Altdorf | Altdorf | 3,147 · +30% | 3,147 · +30% | 3,147 · +30% |
| 1065 | Eilhart | Eilhart | 4,093 · +70% | 4,093 · +70% | 4,093 · +70% |
| 1066 | Grunburg | Marienburg | 3,254 · +30% | 3,254 · +30% | 2,625 · 0% |
| 1067 | Marienburg | Grunburg | 2,518 · 0% | 2,518 · 0% | 3,147 · +30% |

The next-turn comparison used the first build with separate effects. We loaded the old save directly into the final preview too, saved again and reloaded. The same four allowances survived both loads. In a separate test with just the temple in Marienburg, we called the turn listeners directly. Only the Lord there received +30%.

## Protection at sea

**Normal turn changes.** We placed the fleet in Great Ocean North, at 314, 693. Without a temple in Albion, the Swordsmen went from 100% to 92.5% strength. We placed a temple in the Isle of Wights, then played turn four to turn five twice from the same save. No False Beacon was assigned to this sea.

| Test | Strength at start | Strength at next turn | Manann’s Blessing |
| --- | --- | --- | --- |
| Previous sea check | 92.5% | 85% | Absent |
| Corrected sea check | 92.5% | 100% | Present |

The army was at sea. Its tile identified Great Ocean North even though `has_sea_region()` returned false. We now check the sea tile directly. The map of protected regions is unchanged.

**Staged False Beacon.** With the temple in Altdorf, we moved the army from Marienburg by script, called the movement listener and aimed a False Beacon at each test sea in turn. We called its turn check once per observation. The army had begun outside Reikland.

| Sea | Fleet | Strength before | Strength after |
| --- | --- | --- | --- |
| River Reik · coastal | Reikland | 100% | 100% |
| River Reik · same sea | Empire Secessionists | 100% | 90.91% |
| Southern Sea of Chaos · adjacent | Reikland | 100% | 100% |
| Middle Sea · outside | Reikland | 100% | 91.67% |
| Southern Sea of Chaos · return | Reikland | 91.67% | 91.67% |

The enemy sample was a Mortar. The Reikland sample was a unit of Swordsmen. This check records whether each unit took damage. The exact percentage depends on unit size.

## Removal and saved progress

* **Temple first.** We passed an enemy Lord and Altdorf’s garrison to the sack listener. We did not play a siege. The road and the fleet’s protection disappeared immediately. On a normal turn change Karl Franz returned to 2,518 movement points. In Eilhart, Lord 1065 had 3,463 points and +40% movement. The region kept −40 ambush defence. Reloading the save taken just after the sack also kept the temple closed.
* **Burrow first.** We raised Skaven corruption to 100 and checked the breach in the campaign. Eilhart lost both regional effects and the Lord retained +30% from the temple. The game spawned a Master Assassin, six Gutter Runners and two Death Runners. After saving and reloading, the hunt still pointed at force 1107 in Eilhart with the same nine units. A subsequent staged sack also left the hunt intact.
* **Port health.** We changed the actual port’s health by script and replayed the owner’s turn check. At 28% the temple stayed open. At 0% the temple closed, leaving the Burrow in place. The closed save loaded with no temple or fleet protection. A second owner check kept it closed.
* **Missing building.** We made the port slot report no building for one owner check. This removed the temple, its movement effect and sea protection. The physical port was still present, so the settlement log shows 100% health after restoring the normal slot query. We repeated this test in the branch with the active hunt. The temple stayed closed after reloading and checking another owner turn. The same hunt remained active.
* **Manual demolition.** We clicked the in-game demolition button on the Isle of Wights. The treasury fell from 72,463 to 71,838. The fleet immediately lost protection. The treasury, empty slot and active Burrow survived a reload and another owner check.

Closing a location removes its modifiers immediately. The engine retains movement points already allocated for the turn. We checked the recalculation on the following turn.

## Search and evidence

We called the game’s location search directly with controlled turn numbers and occupied slots. Turn four gave no roll. On turn five, blocking both ports gave no roll. With both ports free, the single 5% roll succeeded and the game chose Marienburg. Each port could also win on its own. The search rejected inland Grunburg, Helmgart and Eilhart. We inspected the live race list and tested eligibility for the Empire, Bretonnia, Kislev, High Elves and the excluded Skaven in the Lua suite. Only Reikland was played.

* [Armies](armies.tsv) records movement points, the percentage remaining, the movement modifier, the sampled unit’s strength and the army’s effects. Each sample is a separate observation. Branches include replays of the same turn.
* [Settlements](settlements.tsv) records both locations, slot markers, opening turns, port health, garrison sizes, corruption, gold and regional effects. A port health of −1 means the probe found no port building.
* [Hunt](hunt.tsv) records the army’s identity and unit keys across the breach, sack and reload checks. [Search](search.tsv) lists each call and the chance used.
* The build now rejects duplicate bundle keys within and across batches. We checked the three names, keys and scopes in the pack. A separate overlap between the Dwarfen Engineers’ Workshop and the Stranded Crew still uses the existing `ulu_guns` record. Its packed definition and gameplay are unchanged.

| Build in the records | SHA-256 of the preview pack |
| --- | --- |
| before · previous local preview | `1e7716ba569c043e21fca0f2f49810c7b7dc31b56b3e8901f34751fb63f265d4` |
| split · separate effects, previous sea check | `e0d0200fd34a6e170d4cda56a9ad157563bfc66a3329a70372bfc88b302d2a6e` |
| preview · final local build | `822a1c6846fddd3fa7b759468723c200a1e9c0c861ce7c7639c3052092a44d90` |

All 443 preview checks and 17 base checks passed. Three of the 321 pack entries changed. The effect bundle table gained one army record, the English text gained two labels and changed five lines, and the campaign script changed. The other 318 entries matched byte for byte, including all 184 PNGs and five DDS textures.
