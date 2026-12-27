# Unusual Locations Uncapped · Event triggers in building tooltips

**r2.3 · Event triggers** · [Results](preview/evidence/event-tooltips-r2.3/README.md) · [Released r2.2](workshop/r2.2/release.json) · [Previous tooltip work](GOAL-TOOLTIPS.md) · [Campaign guide](preview/README.md)

Before demolishing an Unusual Location, a player should be able to tell from the building whether anything else can happen, what will set it off and how close they are. Give them enough information to pursue an event, avoid it or decide to wait. Keep the story and undiscovered rewards a surprise.

Cover all **47 new locations and their later forms** in single-player Immortal Empires. **22 locations can offer a dilemma.** Others change automatically, grant a benefit, pose a risk or simply keep doing what the building says. Describe each accurately. Keep r2.2 gameplay and existing campaign progress intact.

## What the player should see

- **Decisions.** Use a yellow notice with the exact requirement. Say when a dilemma will follow. Reserve “chance” for a genuine roll. If the check happens at turn start or the decision waits until the player regains control, make the timing clear.
- **Automatic events.** Say what sets the event in motion. Use a brief hint such as “The pilgrims will consecrate this site”. Only promise a choice when one exists.
- **Chance encounters.** Show the current odds, who or what gets a roll, how often it happens and what changes the odds. Distinguish a random recipient from a chance of success. Explain weighted draws without inventing a percentage. Leave placement odds out.
- **Progress.** Connect each counter to what happens at the target. Show what advances, resets or pauses it. Replace a completed objective with the next step, a pending decision or the new effects. Remove spent warnings.
- **Consequences.** Keep active modifiers, ongoing costs, closure conditions and serious automatic risks visible. Warn about hostile armies or settlement loss before the player commits. Save the identities, rewards, prices and alternatives of an unopened dilemma for the decision itself. Explain each choice when it opens.

Keep the essential trigger on the main tooltip. Use the game's conditional headings and colours, with the eye for calculations and exceptions. The discovery message can add flavour. A player returning twenty turns later must be able to act without finding it again.

## Examples for review

| Building and current state | Suggested wording |
| --- | --- |
| The Second Muster, two turns left | A dilemma follows in 2 turns, or sooner if you successfully defend this settlement. |
| Dwarfen Engineers’ Workshop, four idle turns | Idle turns 4/5. Complete an artillery order in this province to reset the count. At 5, the engineers will demand a decision. |
| Akshina Safe House | Each of your Lords in this province has a 5% chance per turn of gaining Assassin Training, rising to 20% in a settlement. |
| Black Coach, two flasks filled | Blood flasks filled 2/3. The next battle in this region fills the last flask and triggers a dilemma. |
| Field of the Restless Dead, four regiments | Grave Guard mustered 4/4. An event follows at the start of your next turn. |
| Doom Diver Proving Ground | End a turn with artillery garrisoned in this settlement to trigger a dilemma. |

**Proposed change for the Last Loaf.** At +25 Control, show only that the bakers will ask for a decision. If the player keeps them, replace that prompt with “A further event follows 10–20 turns after you accept the offer.” Keep the precise turn, benefactor and eventual fate secret. The window is measured from the choice, so it must never read like a fresh countdown on every hover.

## Location checklist

Use these checks to review the wording against the campaign rules. Keep existing rows where they already meet the goal. The **Dilemma** column records whether the location can present a player choice at any stage.

| # | Location | Dilemma | What to verify on the building |
| ---: | --- | :---: | --- |
| 1 | The False Beacon | No | Show the recurring danger to all armies afloat, the affected sea and exemptions. No event prompt. |
| 2 | The Last Loaf | Yes | At +25 Control or above a decision follows. After acceptance apply the separate rule above. |
| 3 | The Carrion Exchange | Yes | Each provincial victory fills a wagon. Three wagons or resettlement of the last provincial ruin ends collection. Empty wagons leave without a decision. |
| 4 | The Crooked Observatory | No | Separate the independent 3% risk each turn from the Winds benefit at 50 Tzeentch corruption. |
| 5 | The Lantern Road | Yes | An enemy army arriving or present in the region triggers the first decision. Keep the two consecutive turns below 0 Control departure warning afterwards. |
| 6 | The Second Muster | Yes | Show turns remaining until five turns have elapsed and the earlier successful settlement defence route. Retire both on resolution. |
| 7 | Shrine of Stromfels | No | Explain the random choice of one eligible provincial Lord, the wait if none qualify and the shrine’s departure. |
| 8 | A Gnoblar Scrapheap | No | Show the current construction chance per turn, starting at 2%, rising one percentage point per provincial battle up to 100%. Clear on completion. |
| 9 | The Black Coach | Yes | Every battle in the region fills one flask, regardless of victor. The third triggers a decision. |
| 10 | Red Crown Encampment | Yes | Separate the 2% uprising roll each turn from ending a turn here with a Hero outside an army. A spent camp retains only the investigation. |
| 11 | Clan Moulder Breeding Pits | No | At 100 Skaven corruption warn of attrition through immunity for armies outside settlements. |
| 12 | Mad Cap Mushroom Caverns | Yes | Four or more population surplus triggers the decision, including when already met on discovery. |
| 13 | The Moon Empress’s Roost | No | One 1% roll per turn when there are eligible enemy Heroes in your lands. Explain target selection and closure on a sack. |
| 14 | A Garden of Morr | No | Show the current owner’s effects, including the Vampire Counts’ alternative. No future decision. |
| 15 | A Cult of Sotek Sacrificial Pit | No | Connect each defeated Skaven army in this or an adjacent province to the cohort count. Corruption removal continues beyond 3/3. |
| 16 | A Dwarfen Engineers’ Workshop | Yes | Show idle turns out of five. Completing artillery recruitment in the province resets the count. Check orders completed on the deadline. |
| 17 | An Akshina Safe House | No | Show the 5% field and 20% settlement rolls per eligible Lord per turn, the provincial scope and closure conditions. |
| 18 | A Temple of Manann | No | Explain which seas are protected and when a sack or loss of a working port ends the blessing. |
| 19 | A Blood Dragon’s Challenge | Yes | From the next turn, one of your Lords here can answer. Replace the invitation with the duel objective if accepted. |
| 20 | A Troupe of Wardancers | No | The troupe leaves after the first settlement defence. No expiry timer. |
| 21 | A Forgotten Cask of Bugman’s XXXXXX | Yes | End a turn here with one of your Lords. Make clear that the visit leads to a choice. |
| 22 | A Slayer’s Last Stand | No | Your next provincial victory starts a hunt. Signal the danger and show the active objective afterwards. |
| 23 | A Stranded Dwarfen Gyrocopter | No | Construction, repairs or ending a turn here with artillery get the pilot airborne. Show any subsequent collection deadline while units wait. |
| 24 | The Abandoned Menagerie | No | Show the current escape risk each turn and the threat of a hostile army. Safe at 0 or above, 10% from −50 to −1, 25% below −50. |
| 25 | The Pigeon Loft | No | Explain the single siege roll each turn, the 80% hit and 20% misfire outcomes and closure on a sack. |
| 26 | The Halfling’s Kitchen | No | Start a turn here with a wounded army. Every third joint triggers a feast. Show the first and subsequent cycles, capacity pause and need for a farm or tavern. |
| 27 | The Unpaid Toll | Yes | Connect the 40% deduction and live total to the decision at 2,000 gold. Explain what happens if the last known Dwarf faction disappears. |
| 28 | A Misplaced Plaque of the Old Ones | Yes | The third completed technology triggers a decision. Keep the current relations penalty visible. |
| 29 | The Sleeping Guardians | No | Explain the walls requirement, successful settlement defence and when the statues can sally. |
| 30 | A Squig Infestation | No | Show one brood every two turns up to three, the automatic release once per siege and any applicable hiring options. |
| 31 | The Thirteenth Bell | No | Retain live tolls, price, income and corruption. Explain the changing rolls in the eye. Warn of disappearance at zero and settlement loss on toll 13 at 100 Skaven corruption. |
| 32 | The Prophet of Doom | Yes | A decision requires both 100 Control and zero total corruption. Show the defence objective only if an invasion follows. |
| 33 | A Wyvern’s Nest | Yes | Each of your victories in this or an adjacent province hatches an egg. The third hatch triggers a decision. |
| 34 | A Stranded Steam Tank | Yes | End a turn in the region with at least two cavalry or chariot units together in one army to trigger the decision. |
| 35 | The Frozen Mammoth | No | Artillery fighting on either side in a local battle breaks the ice. Clear the prompt when thawed. |
| 36 | A Doom Diver Proving Ground | Yes | End a turn with an army containing artillery inside the settlement. Remove the prompt after the decision. |
| 37 | The Relic of Saint Someone | Yes | A non-player Empire, Bretonnian or Kislevite army visiting the region triggers a decision. Keep the religious building requirement after dedication. |
| 38 | A Field of the Restless Dead | No | One regiment arrives each turn. At 4/4 the event follows on the next owner turn. Warn susceptible owners of the danger and check the Vampire Counts separately. |
| 39 | A Shrine to the Great Maw | No | Explain how places fill. Show one-off events at 3 and 6, a recurring feast at 12 and any surplus carried forward. |
| 40 | A Deserted Slave Market | Yes | Defeating a Dark Elf or Chaos Dwarf army anywhere leads to a decision. Show the Lord visit when required, including when both races are extinct. |
| 41 | A Pilgrims’ Encampment | No | Successful settlement defence or a later turn ending here with Grail Knights consecrates the site automatically. Clear the trigger at the Chapel. |
| 42 | An Abandoned Plague Cauldron | Yes | At 50 or more Nurgle corruption a decision follows. Explain triple weight in eligible return draws separately. |
| 43 | A Greenskin Fightin’ Pit | No | Every third local melee infantry recruit becomes a champion. Reset the counter and retire the first reward notice. |
| 44 | A Burnt-out Witch Hunter’s Residence | Yes | A Hero ending a turn in the region outside an army earns 4,000 XP once and prompts a decision. |
| 45 | A Skaven Burrow Collapse | No | Explain the first and subsequent +30 increases per Under-City destroyed in your lands. Warn that a hostile army emerges at 100 Skaven corruption. |
| 46 | A Refugee Quarter | Yes | A settlement upgrade, maximum tier or resettlement of a recorded neighbouring ruin triggers the decision. Check all nine charters. |
| 47 | A Deserted Chaos Warshrine | Yes | Destroy three enemy field armies anywhere. At 3/3 replace the counter objective with the Lord’s end-turn visit that triggers the decision. |

## Implementation and acceptance

1. Verify and archive the [r2.2 pack](dist-preview/r2.2/uncapped_unusual_locations.pack), its gallery and release record before rebuilding. Trace the conditions from the packaged campaign scripts. Treat this checklist as the expected behaviour. Record any discrepancy and match what the game actually does.
2. Update [building notices](preview/tooltips.py), [live values](preview/tooltips.lua) and relevant [discovery text](preview/locations.py). Keep the game’s own notices where accurate. Derive numbers from existing rules and saved state. A hover must never advance time, roll a chance, change a building or issue an event.
3. Extend [tooltip checks](preview/check_tooltips.py) and [campaign tests](tests/stories.lua). Replace the old checks that require hidden deadlines and training odds. Keep spoiler checks for the Last Loaf, allowing the time window only in the retained building’s notice. Verify all 324 building records, all 22 dilemma locations and the three r2.2 Untainted corrections. Check just below, at and above each threshold. Test successful and failed rolls with controlled inputs. Compare against r2.2 for unchanged placement, timing, rolls, choices, rewards, costs, defenders and save behaviour.
4. Run the repository checks from the mod root. Build twice and compare the packs byte for byte.

   ```sh
   python -B preview/build_preview.py
   python -B preview/check_preview.py
   python -B tests/check.py
   ```

5. Inspect all 47 starting tooltips in English single-player Immortal Empires. Exercise both sides of each changed trigger, including early and timed Muster, Workshop reset at the deadline, both Akshina rolls, a retained Loaf, Kitchen cycles, the turn after 4/4 Grave Guard and the Warshrine’s second step. Verify pending, spent, transformed and repeatable states, then reopen the panel, switch towns and reload a copy of an r2.2 save. Check long rows at two UI scales. Run a final save and reload with only the clean candidate enabled.
6. Record the pack hash, game build, expected and observed results, screenshots and any unverified cases in `preview/evidence/event-tooltips-r2.3/`. Separate staged campaign tests from ordinary play and automated checks. Refresh changed starting screenshots in a local [offline gallery](workshop/preview.py) using complete in-game tooltips. Keep the cover, launcher first and 47 locations in order. Put later forms in the test record.

Deliver the local candidate, evidence, updated campaign guide, changelog and draft change notes for review. Preserve the approved Workshop description. Publishing to Steam and GitHub is a separate step.
