# Locations 11–20 in Immortal Empires

These are single-player checks on Warhammer III 9.0.6 under Proton. I used a separate game directory, Proton prefix, display and saves. The [preview pack](../../../dist-preview/r1/uncapped_unusual_locations.pack) includes the settlement fix. The [original pack](../../../dist/uncapped_unusual_locations.pack) stayed unchanged.

[Campaign readings](campaign.txt) · [Automated checks](checks.txt) · [Placement and endings](../../../LOCATIONS.md#all-47-locations) · [Artwork](../../../art/batch-02/overview.png)

## How I tested

A private companion and an instrumented copy of the preview let me stage ownership, battles, dates and resources. The companion logged actual game interfaces. The delivery build excludes both the companion and its test entry points. UI choices, battle results, unit cards, skills, corruption, corpses, garrison rosters and money below are game readings. The automated tests use simulated interfaces.

- On loading the ten-location Reikland save, the Carrion Exchange at Altdorf still had two wagons. The game registered 60 types, including its original 40. I closed the Exchange and placed the Challenge in its settlement.
- I ran all ten selectors on real Immortal Empires regions with their earliest dates brought forward and chances set to 100% for the calls. The conditions still applied. Reikland held settlements across the map, including a tier-three Marienburg with Dwarf trade. I supplied the Skaven victory for Hexoatl. The Challenge needed a Lord at the crossing.
- A separate unforced search found the [Shrine of Stromfels at Marienburg](discovery.png) on turn 26. I skipped most AI turns from turn three to advance the clock. The sites, extra territory and short campaign make this unsuitable as a measurement of normal discovery frequency.
- I staged the three dilemmas on turn one, selected all six answers through the UI on two branches, and loaded the resulting saves. I repeated the Wardancer defence and the Pits damage test with Ambush Uncapped, Corruption Uncapped and Public Order Uncapped loaded together. This covers specific interactions in those versions.

## What happened

| Location | Observation |
| --- | --- |
| 11 · Breeding Pits | The Altdorf garrison gained two Rat Ogres and one Packmaster. Reikland recruited The Thing-Thing. The upgrade save already had a test pool entry. A [fresh non-Skaven campaign](nag-pits.png) confirmed one available copy and recruitment for 1,980 gold. At Skavenblight, both the faction cap and stock went from 1 to 2. I also started a fresh Clan Mors campaign, raised the Lord to rank 41 and gave the faction spending money. The panel showed [2/2 available](mors-cap.png) at Misty Mountain. I [recruited both](mors-double.png) for 4,400 gold. Both survived a reload on turn two. Closing the Pits took the cap back to one without killing either unit. |
| 12 · Mushroom Caverns | Grunburg had one Fanatics unit at three surplus. At four I chose both answers to [One Cap Too Many](caverns.png). The surplus stayed at four. The growers gave both Fanatics units and one Shaman. A newly created [Bright Wizard](trait.png) gained the trait and kept it in Marienburg. The other branch had five Squig Herds and no army magic bundle. Both rosters survived reloading. The decision also triggered immediately on discovery at four surplus in the Clan Mors run. |
| 13 · Moon Empress’s Roost | The [Roost in Altdorf](crow-live.png) killed an enemy Bright Wizard in Marienburg. Repeated calls to the one-per-cent check accelerated the wait. A second test with an immortal wizard left family member 16876 wounded. Calling the sack handler cleared the site. |
| 14 · Garden of Morr | One Knights of Morr unit at Eilhart. The seal applied to a Vampire Counts army entering the region and fell away in Altdorf. In a [battle at Grunburg](garden-armies.png), the individual casualties would have yielded 1,875 corpses. The game distributed zero and the pool stayed at 100. At Ka-Sabar the Counts received three Grave Guard and a tick increased their real corpse pool from 500 to 600. |
| 15 · Sacrificial Pit | At Eilhart the first sacrifice cut Skaven corruption from 99 to 69. With two simulated army defeats across the border in the Wasteland it fell to 9. The fourth cut it to 0. The real garrison went from one Red Crested Skinks unit to three and stayed there. |
| 16 · Engineers’ Workshop | Both [Idle Hands](idle-hands.png) outcomes worked at Eilhart. Dismissal freed the slot. Paying reduced the treasury from 6,000 to 5,000 and the endowed workshop survived a reload. Completing artillery in Altdorf on turn two updated the last order and granted four ranks and extra range. A mortar in a garrisoned army showed [44 ammunition](powder.png) against the usual 22. The last check covered both the visiting army and the armed citizenry. Both received the bundle and both lost it on closure. |
| 17 · Akshina Safe House | Repeated training checks at Eilhart gave the Reikland Lord rank one of the native Assassin Training trait. It survived the staged sack and the later reload. |
| 18 · Temple of Manann | In Reikland, movement went from 2,518 to 3,147 with the blessing active, a gain of 629 on a base allowance of about 2,098. I moved the army by script. It took no False Beacon losses on the River Reik or in the Southern Sea of Chaos. In the Middle Sea its test unit fell from 100 to 91.67%. Reducing the Altdorf port to 0% health closed the Temple on its next check. |
| 19 · Blood Dragon’s Challenge | At Altdorf, [paying](gauntlet.png) reduced 6,000 gold to 3,500, lifted the toll and left an empty slot. Accepting produced one hostile eight-unit [Blood Dragon army](dragon-battle.png). Force 949 was still present after loading. A real victory over that force produced [the Keep](empty-saddle.png), one Blood Knights unit and no toll. |
| 20 · Wardancers | Both [Wardancers](wardancers.png) waited at Ubersreik from turn one through turn eight and the reload on turn nine. The army bundle followed the regional boundary. Defending Helmgart left the troupe in place. I resolved the turn-12 defence at Ubersreik by [autoresolve](ward-panel.png) and [manually](manual-combat.png) from separate copies. Both ended in defeat. The story ended, the slot cleared and I could place another location after retaking the town. |

## Permanent training

I recruited a mortar and Swordsmen in Reikland on turn two, then ordered the same two units in the Wasteland on turn three. I removed the Keep, Workshop and Caverns and reloaded on turn four. The four units served in [one army](comparison.png). The [unit cards after reloading](after-reload.png) showed 35 melee attack and defence for the trained Swordsmen against 32 for the others, and 399 range for the rank-four mortar against 380. The original [isolated stat test](recruitment.png) gave the same figures. A campaign camera experiment in the private test harness ended one game session. I repeated the duel and recruitment from the saved challenge with ordinary UI selection.

## Attrition and movement

The first attrition test left 118 of 120 infantry alive. I changed the damage calculation to round up to the next casualty where necessary. The revised check took ten units from 100% to between 96.67% and 98% at full corruption. None took losses at 99, either before or after. A unit already reduced to 83.33% kept that strength. At 100 in Blightwater, the encamped Clan Mors and allied Clan Skryre samples both fell to 97.5%, as did a neutral Empire unit with an explicit immunity effect. A Dwarf enemy fell to 98%. A distant Clan Pestilens unit stayed at 100% and the garrisoned test unit stayed at 95%. The script preserves the last model and the final hit point. At small unit sizes a whole casualty can cost considerably more than 2%.

A one-turn movement effect expired before normal orders. The preview now sets the allowance when an army ends its turn and updates it at the next start. Moving across a provincial boundary during the turn leaves that turn’s movement alone. Sea protection follows the fleet separately.

## The Garden and Raise Dead

An earlier test of the force mercenary cap let Vlad raise Zombies for 160 corpses and affected his Regiments of Renown instead. I removed that modifier. The preview now disables the selected army’s Raise Dead control in a living Garden. The additional cost applies only to the unit records in the four Vampire Counts and Coast Raise Dead pools. It covers an open panel and acts as a deterrent for the AI. An army with unlimited resources or free recruitment could bypass that safeguard.

At Castle Drakenhof, the Counts received the open crypt as usual. I temporarily switched that site to its living version to compare the same Lord, turn and pool. Both the button and 5 shortcut were [blocked](v-proof.png), including after reselecting Vlad. The [Regiments of Renown panel](v-renown.png) was still accessible. Manually enabling the button through the test tool exposed [the backup costs](v-backup.png). Closing the site [restored recruitment](v-restored.png) with 2,340 corpses left. I simulated the Vampire Coast button separately. I did not observe the AI attempting to raise an army there.

## Delivery build

The [build and check log](checks.txt) contains 80 passing preview checks and 17 passing settlement checks. The pack matches a rebuild from source. I removed the other mod packs and the test companion from the test installation and loaded the Reikland save with just the delivery pack. The 9.0.6 loader reports the script loaded successfully. The later “not found, continuing” line is a check for an optional function named after the file. This script registers callbacks directly.

The settlement panels showed [the live challenge in Altdorf](solo-challenge.png), [the endowed workshop in Eilhart](solo-workshop.png), [the waiting Wardancers in Ubersreik](solo-wardancers.png) and [the growers in Grunburg](solo-mushrooms.png). Grunburg displayed −10 Control and +40% chance of stronger Winds.

The delivery pack’s SHA-256 is `5995e69cd87c1a731d6e89dba2ea14598ab80970575e11e451d5bca38e1146f0`.

## Effects with the other Uncapped mods

I used a separate test pack to make the game's existing effects readable through its scripted bonus values. These are the [startup records](compatibility.txt) and [readings](effects.txt). On turn one Reikland held only Altdorf in its province. The Empire Secessionists held the other three settlements. I placed each location in turn at Altdorf, bypassing the search, and switched its variants in place. The measurements are contributions to the relevant totals. Control and corruption can also change for other reasons.

| Test | Result |
| --- | --- |
| Pits | The province’s growth modifier went from 20 to 60 and Control went from +1 to −9. Local Skaven corruption gained a source worth 6. Removing the Pits reversed all three. |
| Caverns | The first stage added 20 to each of stronger Winds, army reserves and miscast chance and took 5 Control. The growers doubled each change. Squigs cleared all three magic effects, cost 5 Control and reduced the growth modifier from 20 to −10. I used the signed modifier here because the raw growth-per-turn getter returned an out-of-range value when net growth was negative. |
| Mad Cap trait | After embedding a new Bright Wizard in Karl’s army, its reserve bonus reached 50 and the wizard’s miscast bonus reached 45. Closing the Caverns left the trait’s +10 reserves and +5 miscast chance. |
| Roost | All seven local corruption contributions read +2 and Cathayan relations read +5. The building’s original penalty gave an enemy Bright Wizard zero. I moved it to a regional effect based on the settlement owner’s enemies. |
| Garden | The closed gate gave −10 Vampiric corruption. The crypt gave +4 instead, with a provincial spread contribution of 1 and −10 to each of the three diplomatic modifiers. That measures the source of spread. I did not measure a neighbouring province’s net corruption on its next turn. |
| Safe House | Two hostile Lords began in ambush stance, one at Altdorf and the other in adjacent Eilhart. Calling the Safe House turn check took both out of ambush and both were visible to Reikland. |
| Temple, Challenge and troupe | The Temple added 30 to movement. Razing the town cleared the site and the movement effect. The Challenge gave −50 movement and the Keep added 10 Vampiric corruption. The Wardancers gave 40 ambush defence and removal returned it to zero. |
| Workshop | The province gained 4 ranks for artillery. When Karl stood outside Altdorf, the town’s ammunition modifier was 100 and his army’s was 0. Inside, both read 100. Dismissal took both to 0. |
| Transfer | Passing Grunburg with the Wardancers back to the Secessionists removed the site and the foreign building. |

I repeated the Roost check with the revised pack. Enemy Bright Wizard 1061 went from 0 to −40 in Altdorf, back to 0 in Eilhart, then −40 in Altdorf and 0 after a simulated sack. Reapplying it left the value at −40. The friendly Lord and an enemy outside the region stayed at zero. At Ka-Sabar, the Counts’ own crypt produced the same +4, +1 and three −10 modifiers as the staged version in Altdorf.

The separate Keep reading in the effects log comes from swapping the building directly. That skips the victory callback. The actual battle in the campaign log took the toll off the army. The enemy Hero action at the Safe House was a simulated success passed to the handler. It cleared the site.

## Limits and balance

- **Visibility.** The Roost and Safe House use the game’s one-turn visibility command. Running it on a distant Lord made him appear in Reikland’s list of visible characters. I could not inspect the equivalent view from an AI player’s seat. Armies hiding in ambush still reported hidden after the Roost’s reveal. The Safe House explicitly ends nearby enemy ambushes.
- **Recruitment.** The unit upgrades cover the 9.0.6 roster. A mod that adds units needs matching upgrade records. I compared recruits from two provinces in the same army and reloaded outside the province. I did not transfer them between two Lords. The Thing-Thing tests used an installation with access to the unit. I did not test missing DLC.
- **Battle coverage.** Both [manual](ward-manual-report.png) and [automatic](ward-outcome.png) Wardancer defences ended in defeat. The tests cover waiting, an unrelated defence, combat and reuse after recapture. A local victory, a lifted siege and every native sea attrition source still need live checks. The Pits' minimum damage is limited by the last surviving model or hit point.
- **Compatibility.** A Clan Mors save with 72 other mods failed to load in isolation. I used a fresh campaign instead. An invalid attempt to move a garrison in the test tool interrupted a measurement. I repeated it after a clean reload. No such movement commands are in the mod. The tests cover selected single-player interactions. Multiplayer and other mods that replace the same systems remain untested.
- **Placement.** The [catalogue](../../../LOCATIONS.md) lists all chances and provisional settings. River crossings use a curated list and named pass provinces. Sea coverage uses 132 coastal province entries from the Immortal Empires grid. The [fixed Marienburg example](../../README.md#how-often-they-appear) puts Reikland at 9.9 turns per first discovery against 15.6 in vanilla. The extra types move Lizardmen and Greenskins into lower second-roll bands, so they wait longer than in the ten-location preview under those conditions. I kept the agreed thresholds. These estimates do not establish long-campaign balance.
