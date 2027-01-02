# The Pigeon Loft

[Gallery preview](site-25.png) · [r2.11 building](../full-art/160/png/25-loft.png) · [Campaign guide](../../README.md) · [Local pack](../../../dist-preview/uncapped_unusual_locations.pack)

The building tells you who can gain a trait, when to expect an event and what removes the Loft. The discovery is the engineer’s story. The Hero’s own panel explains the reward.

## In-game text

Immortal Empires, Reikland, build 27229048 at 2560 × 1440. Both scales showed the picture, discovery text and buttons in full. The building showed four lines in order, with no scrolling. The regional panel described the garrison ability. Neither panel gave away the siege outcome.

| UI scale | Discovery | Building and icon | Other panels | Recorded text |
| --- | --- | --- | --- | --- |
| 140% | [Discovery](140/discovery.png) | [Building](140/loft.png) | [Regional effect](140/region.png) | [140%](logs/140.txt) |
| 160% | [Discovery](160/discovery.png) | [Building](160/loft.png) | [Hero trait](160/trait.png) · [Removal price](160/demolition.png) | [160%](logs/160.txt) |

## Discovery and recruitment

I used a separate game profile and test saves. A test script placed the Loft in Altdorf, prepared recruitment buildings and opened the discovery incident for the captures. The normal recruitment panel hired the Heroes.

- I called the [campaign search](logs/placement.txt) with the turn number and occupied slots set for each case. Grunburg (tier 3) and Ubersreik (tier 2) qualified. Eilhart (tier 1) did not. Turn 7 gave no roll. Turn 8 gave both towns one shared 5% roll. Reserving Grunburg left only Ubersreik. Reserving both prevented the roll. I forced successful rolls to inspect the candidate counts.
- The [trade checks](logs/placement.txt) passed for Karak Hirn, trading with Averland, and failed for Karak Kadrin, which had no Empire agreement. These checked settlement conditions independently of who controlled the faction. Simulating trade with Reikland switched the Dwarf, Kislevite and Bretonnian examples from ineligible to eligible. The Empire qualified either way. Cathay remained excluded.
- On r2.11, a [Warrior Priest recruited in Grunburg](campaign/legacy-recruit.webp) gained one point of A Bird in Hand. The preview [loaded the save](logs/recruits.txt) with that point intact. Karl Franz and the existing Amber Wizard had none.
- In the preview, an [Empire Captain hired in Grunburg](campaign/inside-recruit.webp) gained the trait. A [Warrior Priest hired in Middenheim](campaign/outside-recruit.webp) and a [Master Engineer recruited as a Lord in Altdorf](campaign/lord.webp) received none.
- [Demolition](logs/recruits.txt) reduced the treasury from 80,123 to 79,748, freed the slot and cleared the regional effect. An Engineer hired afterwards in Grunburg received no trait. The original Priest and Captain kept theirs.

## Personal charges in the field

The Empire’s Master Engineer is a Lord. To test an existing Pigeon Bomb on Heroes, I applied the [vanilla ability effect](logs/vanilla.txt) to both Warrior Priests in the test saves. The Captain had only the Loft trait. I moved the army to Middenheim and held the opposing force in place. The test controller issued ground-targeted orders and waited through the ordinary cooldowns. The figures below come from the battle buttons.

| Hero | Before the first drop | After the last drop | Next battle, at Altdorf |
| --- | --- | --- | --- |
| Priest trained in Grunburg | [3 regular and 1 personal](campaign/field-both.webp) | [Both empty](campaign/field-trained3.webp) | [3 and 1](campaign/reset-both.webp) |
| Priest hired in Middenheim | [3 regular](campaign/field-control.webp) | [Empty](campaign/field-normal3.webp) | [3](campaign/reset-control.webp) |
| Captain | 1 personal | [Empty](campaign/field-captain.webp) | 1 personal |

The [orders and counter readings](logs/field.txt) include the intermediate counts. I ended the first test battle by removing the opposing units after the counts reached zero. I then staged another Loft at Altdorf. For the [Engineer](campaign/reset-existing.webp), I applied the vanilla effect **before** passing him through the recruitment listener. He had three regular uses and one separate use.

### Same Heroes, reversed conditions

I [reloaded the field save](logs/matched.txt), restored the Loft in Altdorf and removed the trait from the Grunburg Priest. I passed the other Priest through the recruitment listener in Reikland with his three ordinary uses already enabled. I moved both back to Middenheim and replayed the same battle. The settlement ability was absent there. The Captain spent his one charge again.

| Same encounter after reloading | Starting allowance | After firing |
| --- | --- | --- |
| Grunburg Priest without the trait | [3](campaign/matched-single0.webp) | [0](campaign/matched-single3.webp) |
| Middenheim Priest with the trait | [3 and 1](campaign/matched-both0.webp) | [Both empty](campaign/matched-both3.webp) |

Both Priests could use exactly one more bomb when they had the trait. The existing ability records already gave the intended result.

## The siege of Altdorf

I gave a Chaos army orders to besiege Altdorf. The game registered a [siege](campaign/besieged.webp). A test wrapper recorded the game’s roll and selected a result on each owner turn. Both original rolls happened to agree with the selected results. The [readings](logs/siege.txt) compare strength immediately before and after the Loft check, excluding ordinary attrition between turns.

| Check | Result |
| --- | --- |
| Turn 11, hit the besiegers | All 17 units lost ten percentage points. Injured units fell from 90% to 80% or 80% to 70%. The Lord went from 80.04% to 70.04%. Building health stayed at 100%. |
| Turn 11, repeat and reload | A second call made no roll. Reloading the mid-siege save restored the same health and unit strengths. Calling the listener again made no roll. |
| Turn 12, [Return to Sender](campaign/return.webp) | I set the main building to 75% health before ending the turn. It fell to 50%. No besieging unit lost strength during this check. |
| Turn 13, siege lifted | After I moved the besiegers away, the owner turn made no roll. The building repaired to 56%. |

In a separate branch from the mid-siege save, I ordered an assault. With the Captain selected, I fired the settlement ability using its button and issued his own ground-targeted order in the same battle. The [two counters](logs/defence.txt) changed independently.

| Stage | Settlement | Captain |
| --- | ---: | ---: |
| [Before firing](campaign/army-three.webp) | 3 | 1 |
| [First settlement drop](campaign/army-two.webp) | 2 | 1 |
| [Captain’s drop](campaign/army-personal.webp) | 2 | 0 |
| [Second settlement drop](campaign/army-one.webp) | 1 | 0 |
| [Third settlement drop](campaign/army-zero.webp) | 0 | 0 |

## Removal and automated checks

I staged Grunburg as a tier 3 Middenland settlement with a Loft and sent Karl Franz to attack. After an autoresolved victory I chose [Sack](campaign/sack-choice.webp). The [campaign event](logs/sack.txt) removed the Loft, its registry entry and the garrison effect. The slot was free and Middenland retained the settlement.

I replayed the sack listeners with the enemy Lord in Altdorf to keep the same owner for the recruitment comparison. The [slot and effect cleared](logs/recruits.txt). The trained Heroes kept their traits. A new Warrior Priest in Grunburg received none. The next [defence of Altdorf](campaign/reset-both.webp) had no settlement bomb button.

The [Lua campaign tests](../../../tests/stories.lua) cover the trade requirement for Bretonnia, Kislev and the Dwarfs, a dead trading partner, an excluded Cathayan owner and the survival of the Loft after trade ends. They also check the 1% floor, dead units, repeated callbacks, scope, recruitment and removal. The [pack checks](../../check_preview.py) and [tooltip checks](../../check_tooltips.py) compare the local build with r2.11 and check the player-facing text.

The tested preview has SHA-256 `4dd0fc798a1b15caa672c0a38a67cfd1107f063d507e8ee13645d073320abb39`. Compared with the local Menagerie preview, only the English text and the two tables controlling the displayed building effects changed. The campaign script, battle abilities and artwork are identical. The test controller and campaign commands were in a separate pack.
