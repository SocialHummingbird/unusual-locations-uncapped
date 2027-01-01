# A Forgotten Cask of Bugman’s XXXXXX

[Discovery](160/discovery.png) · [Building tooltip](160/cask.png) · [Dilemma](160/choice.png) · [Rangers’ Rest](160/rest.png) · [Recruitment details](160/rest-detail1.png)

The sealed cask and Rangers’ Rest each pay 200 gold at the start of your turn. Two units of Bugman’s Rangers defend either building. The first tooltip gives the trigger and timing. The dilemma explains the two choices. The inn’s new tooltip replaces the event prompt with the recruitment offer.

## The Last Round

These are single-player Immortal Empires tests with Reikland, at 2560 × 1440. A separate test mod placed the cask at Altdorf, opened the discovery message, topped up the treasury and shortened the AI turns. This bypassed the normal roll from turn 15 onwards. We loaded a save made with r2.10 and ended the turn with Karl Franz in the region, outside the settlement. The game opened the dilemma on turn 2. The treasury went from 68,972 to 69,172 before the choice.

### A pint for every soldier

[The trait](140/trait.png) · [Karl Franz](140/karl.png) · [Swordsmen](140/swordsmen.png) · [Recruitment panel](140/without-rest.webp) · [Campaign readings](tests/drink.txt)

Karl gained *A Round of XXXXXX*. The cask disappeared and both garrison units left. The next turn brought no further payment, no second choice and no recruitment entry. We hovered over all nine cards in Karl’s army. Each showed Immune to Psychology. Only Karl had Regeneration.

The first test showed the trait’s flavour text twice. We kept the first line and used the second for how the Lord earned it. After loading the turn 3 save the trait was still there, with both effects and the corrected explanation.

### Send it home unopened

[Rangers’ Rest](160/rest.png) · [Recruitment](160/recruitment.webp) · [One in the army](160/limit.webp) · [Disbanded](160/disbanded.webp) · [One turn left](160/one-left.webp) · [Available again](160/replacement.webp) · [Campaign readings](tests/replacement.txt)

The inn kept both garrison units. The campaign log recorded one 200-gold payment each turn from turn 2 through turn 13, including the turn the building changed. On turn 3 we hired one rank 9 regiment through Regiments of Renown for 1,000 gold. Upkeep was 250. The game blocked a second hire.

We disbanded them that turn. The panel showed ten turns to wait, then one turn left on turn 12. On turn 13 we could spend another 1,000 to hire a fresh rank 9 regiment. The army had a new unit ID and the recruitment pool still had a single entry.

### Demolishing the inn

[Demolition](160/demolish.png) · [Keeping the regiment](160/after-demolition.webp) · [Ten turns later](160/no-rehire.webp) · [Campaign readings](tests/demolition.txt)

Demolition on turn 13 cost 250 gold. Altdorf’s garrison fell from 18 units to 16 and the recruitment offer disappeared. The regiment in the field kept its ID, rank 9 and full strength. We then disbanded it. On turn 23 there was still no offer and no further income from the inn.

The game keeps the original recruitment pool entry. In the readings, `COUNT 1` counts that entry. `RIGHTS` is the adjustment to its capacity of one. It changed from 0 to −1, leaving zero places. The panel confirmed the result.

### Losing Altdorf

[At Grünburg](140/away.webp) · [After the transfer](140/ceded.webp) · [Next turn](140/day-after.webp) · [After taking it back](140/still-closed.webp) · [Both factions’ readings](tests/cession.txt)

We placed a fresh cask in Altdorf for this check, using the same campaign after the drinking test. This let us test a separate inn with an unused offer. We chose to send it home and gave Reikland Grünburg as a second settlement. With Karl in Grünburg the Caskguard were still available.

We transferred Altdorf to Middenland on turn 4. The garrison lost both Rangers, the offer vanished and Reikland lost the rank bonus. Middenland received no recruitment entry. We transferred the town back on turn 5. No inn, income or recruitment rights returned, including on turn 6.

### An existing inn in r2.10

[Old order](160/r210-hired.webp) · [After loading the preview](160/upgrade.webp) · [Save and load readings](tests/upgrade.txt)

In a separate save we used the old 800-gold order to hire ordinary rank 5 Rangers. Loading the preview retired the old order and cleared its counter. The original unit kept its ID, experience and strength. We hired the Caskguard and saved again. After reloading, Karl had both the original rank 5 Rangers and the rank 9 Caskguard. There was still only one recruitment entry.

## The Caskguard

[Battle card](160/ulu-ror-21.png) · [Crossbows](160/crossbows.webp) · [Shields and cloaks](160/shields.webp) · [Ordinary Bugman’s Rangers](160/rangers.webp) · [Artwork and references](../../../art/caskguard/README.md)

The regiment trades four shots per Ranger for +10 Leadership and +6 melee defence. The table compares the two database entries before experience and bonuses. The last two columns give the actual readings during deployment in the same army. The Rangers in that save had already reached rank 5. The Caskguard arrived at rank 9.

| Stat | Bugman’s Rangers | The Caskguard | Rank 5 Rangers | Rank 9 Caskguard |
| --- | ---: | ---: | ---: | ---: |
| Leadership | 75 | 85 | 80 | 95 |
| Melee attack | 24 | 24 | 28 | 31 |
| Melee defence | 38 | 44 | 43 | 54 |
| Speed | 33 | 33 | 33 | 33 |
| Weapon strength | 32 | 32 | 32 | 32 |
| Ammunition | 20 | 16 | 20 | 16 |
| Range | 160 | 160 | 160 | 160 |

The battle screenshots include temporary Leadership modifiers. Both units have Liquid Fortification. Only the Caskguard can buy a round.

### On the House!

[Ability tooltip](160/on-the-house.png) · [First drink](160/swordsmen.png) · [Second drink](160/second-round.webp) · [Empty](160/empty.png) · [Battle readings](tests/battle.txt)

In the first build the button accepted a friendly target and spent a charge, but the phase was set to affect only the caster. The corrected phase applies to the selected ally. The [pack check](../../check_caskguard.py) compares its recipient flags with the game’s Elfish Healing Herbs.

For the retest we reloaded the same save and staged an ambush near Altdorf. The diagnostic script placed the two units of Rangers, the Swordsmen and a unit of Chaos Marauders, held the other enemies, moved the camera and controlled the battle clock. The Marauders wounded the Swordsmen in melee and were moved away for the measurements. Both casts used the game’s ability button and unit cards. No script applied the buff or restored hit points.

- The cursor rejected the Caskguard themselves, Karl Franz, Reiksguard and Mortars. The game accepts another small allied unit and excludes Lords, Heroes, artillery and war machines.
- The first unit of Swordsmen had 7,207 health and 112 survivors. It became Unbreakable and its speed fell from 30 to 22.5. Health rose in steps of 33, the game’s rounding of 0.4% of 8,280. The survivors reached their maximum of 7,728 health. The eight dead soldiers stayed dead. The Caskguard kept their speed of 33.
- After 20 seconds the effect expired and the Swordsmen’s speed returned to 30. The game counted down the 90-second cooldown from the end of the effect.
- The second unit of Swordsmen started at full strength, with its centre 95.5 metres from the Caskguard. The Caskguard walked into range. When the effect was active the game reported 34.37 metres between the formations, with their centres still 51.08 metres apart. Only the selected unit received the second round, even though the first unit was closer. The second unit also returned to speed 30 and lost Unbreakable. The button showed zero uses.

The field test ended after the second drink wore off. Neither choice requires winning a battle.

## Interface and build checks

| UI scale | Discovery | Building | Dilemma | Inn | Details |
| --- | --- | --- | --- | --- | --- |
| 140% | [Image](140/discovery.png) | [Image](140/cask.png) | [Image](140/choice.png) | [Image](140/rest.png) | [Image](140/rest-detail1.png) |
| 160% | [Image](160/discovery.png) | [Image](160/cask.png) | [Image](160/choice.png) | [Image](160/rest.png) | [Image](160/rest-detail1.png) |

The test mod, staging saves and diagnostic scripts are separate from the preview. The campaign and battle checks used the local preview. The only change after the battle was the explanation of *A Round of XXXXXX*. All 387 other files in the pack matched byte for byte. The final build was loaded in game to check the corrected trait and the change of ownership.

To rebuild the local gallery, run `python -B workshop/caskguard_gallery.py` from the repository root. Open `dist-preview/location-review/21-caskguard-gallery/preview.html#slide-28` for the location. The next image shows the Caskguard in battle with their stat card. The launcher thumbnail stays first. The published r2.10 page and gallery remain unchanged.
