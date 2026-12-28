# r2.8 artwork · Immortal Empires

[Workshop gallery](../../../workshop/r2.8/preview.html) · [Art notes and build instructions](../../../art/pilot/README.md) · [Selected masters](../../../art/pilot/masters/) · [Generation log](../../../art/pilot/requests.json)

## Campaign captures

English single-player at 2560 × 1440. The staged campaign used a private copy of the game and a disposable Proton profile. Test controls placed the four sites, opened the events and made the Hero and both regiments available. The [staging comparison](checks/staging.txt) covers the exact image bytes used for both runs. The shots show how the art appears in the game. These tests do not measure natural spawning or the time taken to earn a reward.

| Discovery | 140% | 160% |
| --- | --- | --- |
| The False Beacon | [Event](140/events/01-beacon-screen.webp) · [Tooltip](140/png/01-beacon.png) | [Event](160/events/01-beacon-screen.webp) · [Tooltip](160/png/01-beacon.png) |
| A Stranded Steam Tank | [Event](140/events/34-tank-screen.webp) · [Tooltip](140/png/34-tank.png) | [Event](160/events/34-tank-screen.webp) · [Tooltip](160/png/34-tank.png) |
| The Storyteller and the Daemon | [Event](140/events/60-inn-screen.webp) · [Tooltip](140/png/60-inn.png) · [Garrison](140/garrison/60-inn.png) | [Event](160/events/60-inn-screen.webp) · [Tooltip](160/png/60-inn.png) · [Garrison](160/garrison/60-inn.png) |
| The Altar of the Unslain Goat | [Event](140/events/68-altar-screen.webp) · [Tooltip](140/png/68-altar.png) | [Event](160/events/68-altar-screen.webp) · [Tooltip](160/png/68-altar.png) |
| The Unslain Goat | [Hero](states/goat-alone-140.webp) · [Portrait](cards/portrait-140.png) | [Hero](states/goat-alone-160.webp) · [Portrait](cards/portrait-160.png) |
| The Last Tram to Nuln and the Witnesses | [Recruitment](cards/recruitment-140.png) · [Army](cards/roster-140.png) | [Recruitment](cards/recruitment-160.png) · [Army](cards/roster-160.png) |

At 140%, the [Steam Tank dilemma](choices/horses1.webp) and the [Goat dilemma](choices/altar0.webp) reuse the discoveries. The [Iron Blockhouse](140/png/34-blockhouse.png) and [Shrine of the Unslain Goat](140/png/68-goatshrine.png) tooltips were staged separately. The [choice log](checks/choices-140.log) records the state reached in this setup. A promoted Goat was already in the army, so this run does not establish a natural transition to the shrine.

At 160%, [a deployment with all four regiments](states/four-before.webp) provided the updated shots for [the Crag-Eater](battles/ulu-ror-33.png) and [Da Last Lap Ladz](battles/ulu-ror-63.png). These units retain their own designs. The new captures show the corrected cards elsewhere in the army row. The [other manual deployment](states/battle-before-160.webp) shows the selected [Last Tram to Nuln](battles/ulu-ror-34.png), [Witnesses](battles/ulu-ror-68.png) and [Unslain Goat](battles/goat.png) with the stat panels open.

## Standalone pack checks

With staging disabled, a campaign was saved on the frozen r2.7 release. Loading an identical copy under the pilot replaced the [Goblin fallback](cards/r27-140.png) with the [correct Hero card](cards/upgrade-140.png). The same drawing is packed at `ui/units/icons/ulu_unslain_goat.png` and `ui/portraits/units/no_culture/ulu_unslain_goat_0.png`. See the full [release](states/release-row.webp), [upgraded campaign](states/upgraded-row.webp) and [army](states/upgrade-army.webp).

With just the pilot enabled, a [fresh campaign](states/pilot-start.webp) was [saved](states/pilot-saved.webp) and [reloaded after a full restart](states/pilot-reload.webp). The [launch record](checks/clean.txt) includes pack and save hashes. The private display and game have been closed.

The [build checks](checks/build.txt) cover the recorded inputs and outputs, rejection tests and two independent exports and builds. The [capture checks](checks/captures.txt) match the events and icons against the four pilots plus 70 released images per family, then compare the five cards and portrait with the corresponding pilot and released designs. They test identity and leave the judgement of style to visual review. The settlement, expanded campaign, original capture and Workshop checks also passed on the unchanged release.
