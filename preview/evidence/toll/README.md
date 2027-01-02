# The Unpaid Toll

[Gallery preview](site-27.png) · [r2.11 tooltip](../full-art/160/png/27-arrears.png) · [Campaign guide](../../README.md) · [Local pack](../../../dist-preview/uncapped_unusual_locations.pack)

The collectors still have one chance in twenty when the search reaches them. They can now choose from [110 river crossings](crossings/README.md), including 95 additions. The painting, icon, prices and rewards are unchanged.

## Discovery and progress

These are unscaled crops from Immortal Empires at 2560 × 1440, Steam build 27229048, playing Reikland. I used a separate game copy, profile, saves and test script. The [gallery pair](site-27.png) shows only the discovery and full initial building. Both fit at each scale without scrolling. Neither has an eye detail revealing the outcome.

| UI scale | Discovery | Building | Gold collected | Regional account | Captured text |
| --- | --- | --- | --- | --- | --- |
| 140% | [Discovery](140/discovery.png) | [The Unpaid Toll](140/arrears.png) | [1,920](140/partial.png) · [1,999](140/last.png) | [1,831](140/region-start.png) | [140%](logs/140.txt) |
| 160% | [Discovery](160/discovery.png) | [The Unpaid Toll](160/arrears.png) | [1,831](160/partial.png) · [1,999](160/last.png) | [1,831](160/region-start.png) | [160%](logs/160.txt) |

## Where it can appear

I checked [all 110 region keys](logs/eligibility.txt) in the game. For every addition I checked which region contains the bridge and inspected the crossing on the campaign map. The [map record](crossings/README.md) has the original list, the new crossings by area, campaign views and near misses. Eilhart, Castle Bastonne, Great Skull Lakes and the Unicorn Gate all failed the search.

For the [placement trials](logs/sites.txt) I transferred settlements to the test faction, restricted the candidates and controlled the turn and roll result. Turn 14, an occupied site and an ineligible settlement each gave zero rolls. On turn 15 the search rolled once at 5% with one candidate and once with 13 candidates. I placed the building in Altdorf and in one settlement per added area. Each occupied slot then refused a second placement. These checks exercise the search directly. They do not measure discovery frequency over a campaign.

The faction checks used a Dwarf owner, an owner with no contacts and lists of living and dead contacts. Only a non-Dwarf with at least one living Dwarf contact qualified. I also tested actual faction losses in the campaign below.

## Campaign results · spoilers

| UI scale | Paid in full | Choice | First option | Second option |
| --- | --- | --- | --- | --- |
| 140% | [Awaiting a decision](140/outstanding.png) | [Eight Centuries in Arrears](140/choice.png) | [Dwarfen Tollhouse](140/tollhouse.png) | [Free Bridge](140/bridge.png) |
| 160% | [Awaiting a decision](160/outstanding.png) | [Eight Centuries in Arrears](160/choice.png) | [Dwarfen Tollhouse](160/tollhouse.png) | [Free Bridge](160/bridge.png) |

### End turns and movement

I positioned the armies in a test save, held the comparison armies in place and skipped unrelated AI turns. The Empire, its enemies and the neutral army took their turns. The [measurements](logs/movement.tsv) give each general’s movement points at the start of their own turn. Eilhart and Altdorf are in the same province.

| Army at turn start | No building | Unpaid Toll | Tollhouse | Free Bridge | After removal |
| --- | ---: | ---: | ---: | ---: | ---: |
| Each of two enemy armies in Altdorf | 2,309 | 1,259 | 1,259 | 2,309 | 2,309 |
| Enemy in Eilhart | 2,309 | 2,309 | 2,309 | 2,309 | 2,309 |
| Neutral in Altdorf | 2,309 | 2,309 | 2,309 | 2,309 | 2,309 |
| Karl Franz in Altdorf | 2,518 | 2,518 | 2,518 | 3,147 | 2,518 |
| Second Empire army in Eilhart | 2,518 | 2,518 | 2,518 | 2,518 | 2,518 |

The enemy penalty took 1,050 points off a base of 2,100. Existing bonuses still counted. The turn of the choice kept Karl Franz’s 2,518 points. On his following turn he had 3,147. Moving him to Eilhart mid-turn left that allowance intact. Moving the other army into Altdorf left it at 2,518. I used campaign relocation for that entry check.

I tried the direct building effects used by Barriers & Breaches and Ranger Outpost, then other building scopes. The unusual slot belongs to the minor cult. The trials labelled `active-foreign`, `active-town`, `building-enemy` and `building-owner` left the target armies at their control values. In `test-outpost` both Empire armies had the same unrelated +15% bonus. There was no local +30%.

The preview attaches the native movement effect to the settlement’s region. The game selects the owner’s or enemy armies and sets the allowance. The old per-army script is gone. One [regional movement effect](160/region-road.png) remains while the building stands. The separate account disappears when collection ends.

### Payments and faction loss

An r2.11 save with 1,831 paid and 420 local income advanced to 1,999 on the next owner turn. In a [second run](logs/contacts.txt) I removed the lands and armies of the three Dwarf factions Reikland had met. The game marked them destroyed. Losing the first left the account open and the 168 payment went through. Once the last two were gone the next turn returned 1,999 gold before the final 1 could be taken. The treasury went from 84,212 to 86,211 at the refund. [An Empty Tollbooth](160/receipt.png) fired once. The game filled the freed slot with Tilean Traders that same turn.

For the [controlled payment tests](logs/campaign.txt) I supplied income to the collection function and recorded the actual treasury. In these rows the label gives the test input and the income column gives Altdorf’s underlying income. At 1,200 the treasury fell from 85,172 to 84,692, 84,212, 83,732, 83,252 and finally 83,172. Inputs of 0, −55, 4, 0 and 8 took 0, 0, 2, 0 and 3 gold respectively.

### Choices, saves and removal

- I loaded r2.11 saves staged at 1,831, at 1,999 and after each outcome. The 1,999 save lost just 1 gold on a replay of the collection step. Selecting **With interest, if you please** took the treasury from 81,172 to 85,172. Local income rose from 420 to 500, an extra 20% of the underlying 400. The Free Bridge added no defenders.
- **Give them the keys** added 2 Ironbreakers and 1 Organ Gun to both the native list and the actual settlement army. Both later buildings dropped the account and spent prompts. Reloading the settled saves preserved each result without another payout or extra units.
- The game defers a save while a dilemma is open. I delayed the popup in the test script and saved the real pending decision at 2,000. Reloading preserved 90,230 gold. The [choice returned](160/resumed.png) on the next turn with no further charge. Selecting the keys produced the three defenders once.
- I used the removal button on the [initial building](160/initial-cost.png), [Tollhouse](160/tower-cost.png) and [Free Bridge](160/bridge-cost.png). Each cost 500 gold. Even with 1,920 paid there was no refund. The garrison and effects cleared. The next turn used ordinary income and movement.
- I transferred Altdorf to Middenland separately in all three states. The slot, marker, defenders and regional effects cleared without repayment. A [fourth transfer with the decision pending](logs/transfer.txt) cleared the request too. Replaying the owner’s turn left the treasury at 81,172.

**Test limits.** I also [forced three simultaneous copies](logs/forced-copies.txt) by overwriting the one saved region for this location. The first two artificial copies retained buildings on transfer. The normal search cannot create this setup. I repeated the [transfers one at a time](logs/single.txt) and then used the r2.11 saves above. Forcing a phase directly bypasses the actual choice, so the movement measurements use the real choices.

## Verification

The [campaign tests](../../../tests/stories.lua) exercise payment limits, contact loss, both choices, old movement records and unrelated bonuses. The [pack checks](../../check_preview.py) compare the preview with r2.11 and the [tooltip checks](../../check_tooltips.py) cover colour, order, scope, event wording and garrison. I checked every retained UI crop against its full screen capture and compared the gallery pair with both sources.

The original, preview and published gallery checks passed. The test controller is separate from the preview. The archived r2.11 pack and installed Workshop copy remained identical. No release or upload was made.

Local preview SHA-256 `f6e078f86bf7cd3a781819557dee1c519f6efb04daae7799621cbaaaa995e7db`.
