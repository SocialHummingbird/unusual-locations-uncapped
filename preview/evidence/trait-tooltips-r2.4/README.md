# Trait warnings in r2.4

[r2.4 pack](../../../dist-preview/uncapped_unusual_locations.pack) · [All 47 opening tooltips](../../../workshop/r2.4/preview.html) · [Text read from the game](screen-text.txt) · [Change notes](../../../workshop/r2.4/change-notes.txt)

English single-player Immortal Empires, Warhammer III 9.0.6.0, Steam build 27229048, Proton 10, 27 December 2026.

## The Crooked Observatory

The [r2.3 building](../../../workshop/r2.3/gallery/ulu-tooltip-04.png) showed the corruption roll. The trait was tucked away in the extra detail behind the eye. A check for the roll and the Winds threshold could pass even if a player never saw the risk to their Lord.

The [r2.4 building](../../../workshop/r2.4/gallery/ulu-tooltip-04.png) names Corrupted by Tzeentch on the same line as the 3% chance. At the start of the settlement owner’s turn, one roll covers every susceptible Lord leading an army in that region, including enemies. A success adds a +100 Tzeentch corruption source for one turn and grants the trait. Other regions in the same province are outside its reach.

| In the game | Observed |
| --- | --- |
| [Zero Tzeentch corruption](states/observatory-low.webp) | The warning was active and the Winds bonus was grey. The first successful roll gave Nagash rank 1 of the trait with 20 points and applied the +100 regional effect. His army had no Winds bonus. |
| [50 Tzeentch corruption](states/observatory-high.webp) | The warning remained visible. Nagash’s army gained the Winds bonus and his trait stayed at 20 points. The threshold governs +30 reserve capacity for the owner’s armies starting here for five turns. |
| [Reload with the playable pack alone](states/clean-reload.webp) | The full warning and the separate, inactive Winds condition fitted at 140% UI scale. [Launch settings and pack hash](clean-start.txt) |

For the [campaign log](alignment.txt), the test advanced the site’s turn check with the game’s own random roll at zero corruption. It succeeded on check 50. That number is incidental. The rules give a 3% chance on each turn, with no countdown. The test then set corruption to 50 for the next check. The Lua suite covered failed rolls, multiple Lords, an enemy, immune cultures, a Lord already carrying the trait and an army elsewhere in the province.

## Which buildings can grant traits?

All 13 sources now mention a trait on the main building tooltip. The checks cover the 11 traits added by this mod and four from the base game. A decision can still keep the outcome a surprise.

| Location | What the player can tell before committing | Later checks |
| --- | --- | --- |
| [Crooked Observatory](../../../workshop/r2.4/gallery/ulu-tooltip-04.png) | One roll can affect both sides in this region. | [Below](states/observatory-low.webp) and [at the Winds threshold](states/observatory-high.webp) |
| [Shrine of Stromfels](../../../workshop/r2.4/gallery/ulu-tooltip-07.png) | One eligible Lord in the province gets both traits at full rank. | The shrine waits for a candidate, then closes. |
| [Mad Cap Mushroom Caverns](../../../workshop/r2.4/gallery/ulu-tooltip-12.png) | A choice at four surplus can affect newly recruited spellcasters. | [Growers](states/growers.webp) and [Squigs](states/squigs.webp) |
| [Akshina Safe House](../../../workshop/r2.4/gallery/ulu-tooltip-17.png) | Each Lord rolls for Assassin Training at 5% in the field or 20% in a settlement. | Field and garrison rolls checked in Lua. |
| [Bugman’s cask](../../../workshop/r2.4/gallery/ulu-tooltip-21.png) | The visiting Lord can gain a trait. | [After the choice](states/rest.webp) |
| [A Slayer’s Last Stand](../../../workshop/r2.4/gallery/ulu-tooltip-22.png) | The Lord who destroys the hostile army earns The Second Ghorgon. | [Hunt](states/hunt.webp) and [oath](states/oath.webp) |
| [Abandoned Menagerie](../../../workshop/r2.4/gallery/ulu-tooltip-24.png) | Destroying the escaped army earns The Last Ticket. | Lua tests cover victory, a retreat, a lost target and a third party winning after the site has closed. |
| [Pigeon Loft](../../../workshop/r2.4/gallery/ulu-tooltip-25.png) | Newly recruited Heroes in the province keep A Bird in Hand. | The building explains the extra Pigeon Bomb. |
| [Field of the Restless Dead](../../../workshop/r2.4/gallery/ulu-tooltip-38.png) | When a hostile army can rise, destroying it earns Keeper of the Pyre. | [Fourth regiment](states/field4.webp) and [Barrow](states/barrow.webp). The Vampire Counts’ exception was tested in Lua. |
| [Deserted Slave Market](../../../workshop/r2.4/gallery/ulu-tooltip-40.png) | The victorious Lord can gain a trait. If there are no slavers left, a Lord can visit instead. | [Convoy](states/convoy.webp) and [Quarter](states/quarter.webp) |
| [Witch Hunter’s Residence](../../../workshop/r2.4/gallery/ulu-tooltip-44.png) | A visiting Hero outside an army gets experience and can earn a trait. | [Chapter](states/chapter.webp) |
| [Skaven Burrow Collapse](../../../workshop/r2.4/gallery/ulu-tooltip-45.png) | At 100 Skaven corruption, destroying the resulting army earns Through the Rat Runs. | Lua tests cover victory and defeat after another building has taken the slot. |
| [Deserted Chaos Warshrine](../../../workshop/r2.4/gallery/ulu-tooltip-47.png) | After three army kills the visiting Lord will gain a trait. | [Third favour](states/shrine-3.webp) and [consecrated shrine](states/consecrated.webp) |

## Other findings

Compared with the [r2.3 text](../event-tooltips-r2.3/screen-text.txt), 29 of the 47 opening tooltips changed. All 47 have fresh captures. The [offline gallery checks](gallery.txt) cover both the page and the portable archive. The launcher thumbnail is first and the cover and description are unchanged.

- The [lit Lantern Road](states/lights.webp) shows the remaining duration and both penalties. [One Wyvern](states/chick.webp) tells you what the next egg will cost. [Two Wyverns](states/pair.webp) retire the extra defender and its costs.
- At the Great Maw, the [sixth place](states/maw6.webp) retires the one-off notices. The [first full table](states/maw12.webp) shows the recurring heal, spare places and battle ability.
- The [Cauldron](states/strain.webp), [Kitchen](states/regulars.webp) and [Scraplauncher](states/launcher.webp) drop spent triggers. The [Lizardmen Quarter](states/charter_lzd.webp) and [Grail Chapel](states/chapel.webp) retain their corruption reductions.

## How the checks were run

The test used a disposable Nagash campaign and a separate game directory and Proton profile. A temporary script placed sites at the Black Pyramid of Nagash, advanced counters and selected later forms. The game displayed all 47 starting buildings and 22 later states at 2560 × 1440 and 160% UI scale. The camera background does not establish where a site can spawn. Some forms were set directly. Their screenshots document the displayed text, while the Lua tests exercise the routes to them.

The final reload used the candidate alone without the staging script. Two builds were byte-identical. The [251 campaign and pack checks](preview.txt) cover 324 building variants, including the main trait rows. A secondary detail or discovery message cannot satisfy those checks. The pack comparison retained the r2.3 gameplay, artwork, dilemmas and save definitions. The [17 original settlement checks](original.txt) also passed.

These checks did not run a complete campaign, every faction branch, multiplayer or other languages.
