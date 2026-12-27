# Unusual Locations Uncapped · r2.1 · Tooltip overhaul

**Draft goal** · [Public r2 release](workshop/r2/release.json) · [Campaign guide](preview/README.md) · [Location catalogue](LOCATIONS.md) · [Previous campaign checks](preview/evidence/batch-05/README.md)

Give all **47 Unusual Locations** and their later forms building tooltips that read like the ones in Warhammer III. Before paying to demolish a location, a player should be able to see what it does, recognise an impending event and judge whether they can influence it. Keep the story, the choices and undiscovered rewards a surprise.

For example, a player inspecting the Black Coach after two local battles should see the garrison, Vampiric corruption, an event warning and **Blood flasks filled 2/3**. They should know what fills the last flask. They should still have to open the door to find out who’s inside.

Deliver a tested local r2.1 pack, campaign evidence and a refreshed offline Workshop gallery. Keep r2 gameplay, existing saves and the public Steam and GitHub releases intact during this work.

## First prove what the native tooltip can show

1. Compare the installed English game’s Faulty Doomsphere, Homeless Shelter, Sewer Dwelling, Dwarf Construction Site, Peg Street Pawnbroker, Purple Hand Safehouse and Tower of the Cabal. Inspect the building effects, condition headings, additional effect details and the campaign scripts behind them. Record what the player actually sees in the settlement panel.
2. Prototype four cases in an isolated Immortal Empires campaign. Use the Last Loaf for a Control threshold, the Black Coach for a counter, the Gnoblar Scrapheap for changing odds and the Thirteenth Bell for several values changing together. Test a secondary tooltip and a garrison with multiple unit types. Compare the same hover before and after progress, with the panel open, after reopening it and after a reload.
3. Establish which values can update on the native building without replacing it. Check the existing regional effects too. The Bell’s building key encodes its demolition price. Two tolls at 50 corruption and three at 40 both cost 4,800 gold to demolish. The first should show 2/13 and 650 gold income, the second 3/13 and 520 gold.
4. Prefer native conditions, effect rows and secondary tooltips. If a live value cannot be shown reliably on the building, keep the accurate regional counter and put a short pointer to it beside the trigger. Record each fallback with a screenshot. Never print a fixed starting value as current progress, cycle buildings just to refresh text or roll a chance while drawing a tooltip.

## Presentation rules

| Information | What the player should see |
| --- | --- |
| Flavour | A short italic passage about the place. Start with the existing story where it fits. Give transformed buildings text appropriate to their new occupants. |
| Effects | Individual rows for bonuses, penalties, scripted effects, income and costs. Use familiar icons, colours, units, affected armies and geographical scope. Keep a modifier that already displays correctly just once. |
| Thresholds | A vanilla **When…** or **If…** heading with the affected rows beneath it. Show inclusive boundaries accurately. Distinguish replacement rates from cumulative bonuses. |
| Encounters | Reuse the yellow vanilla notice **Chance for events to trigger related to this location** where the encounter itself is a surprise. Put it under the relevant condition when appropriate. Use an explicit warning for guaranteed removal or serious danger. |
| Odds | Give the percentage, what causes the roll and how often it happens when the risk affects a decision. Hide placement rolls, routine encounter odds, hidden deadlines and cooldowns. Distinguish a random recipient from a chance of receiving anything. |
| Visitors | Use the vanilla trait notice where it fits. Otherwise name the eligible Lord, Hero or army and any essential condition, such as ending a turn outside an army. |
| Progress | Show the current value, target and what advances it. Display zero correctly, handle caps and repeatable cycles, and remove completed objectives. |
| Secondary details | Explain exceptions, eligibility and calculations on the relevant effect. Keep immediate costs, severe risks and essential conditions visible on the main tooltip. |
| Defenders and demolition | Show the actual garrison contribution, using native unit cards where supported. Distinguish paid recruitment rights from defenders. Use the game’s costly removal warnings and keep variable prices consistent with the demolition button. |

Keep the discovery messages useful when the mechanical paragraphs leave the building descriptions. Preserve the information a player needs to make an informed choice **when the dilemma opens**. Keep the Last Loaf’s benefactor, delay and eventual fate secret in the discovery, building, secondary tooltips and initial dilemma.

## What to change and verify by location

These are implementation notes. Use the presentation rules above to decide which details belong on the building. Preserve all current effects, including those already displayed correctly. A counter below refers to the live value in that campaign.

### Locations 1–10

| # | Location | Required behaviour |
| --- | --- | --- |
| 1 | The False Beacon | Show 8% attrition each turn for all armies afloat in the associated sea region, including the owner’s. Explain docked armies and protection from Manann. Omit the event notice. |
| 2 | The Last Loaf | Show the extra Control below −50 and the event at +25 or above. Once the bakers stay, drop the income penalty and the +25 prompt. Retain a general event hint. |
| 3 | The Carrion Exchange | Show provincial post-battle loot, wagons filled out of three and the event hint. Explain the effect of victories and the last ruin being resettled. Handle an empty exchange. |
| 4 | The Crooked Observatory | Group the five-turn Winds benefit under 50 or more Tzeentch corruption. Show the independent 3% alignment risk each turn and explain the danger to susceptible Lords. |
| 5 | The Lantern Road | Group ambush defence under 50 or more Control. Flag an enemy arrival until the choice is made. Warn of departure after two consecutive turns below zero, including after the choice. |
| 6 | The Second Muster | Show the three Grave Guard and a general event hint. Keep the deadline and payment hidden until the dilemma. Clear the hint for the permanent company. |
| 7 | Shrine of Stromfels | Explain that one eligible Lord in the province receives the blessing, then the shrine leaves. The selection is random. |
| 8 | A Gnoblar Scrapheap | Show the current chance per turn, starting at 2% and rising one percentage point per subsequent provincial battle up to 100%. On completion show the permanent Scraplauncher and −3 Control. Retire the construction and recruitment rows. |
| 9 | The Black Coach | Show blood flasks out of three, the local battle requirement and the event hint. Check the retinue and the remains separately. Neither should still collect flasks. |
| 10 | Red Crown Encampment | Show that both sides benefit, the event hint, the lone Hero interaction and the extremely costly removal warning. A spent camp loses the uprising hint. Preserve any investigation still available. Check both camps after a spread and the destination after a move. |

### Locations 11–20

| # | Location | Required behaviour |
| --- | --- | --- |
| 11 | Clan Moulder Breeding Pits | Show the defenders and access to the Thing-Thing. At 100 Skaven corruption warn that armies outside settlements in the province suffer at least 2% attrition a turn through immunity. |
| 12 | Mad Cap Mushroom Caverns | Show the provincial spellcasting effects separately. Put the event under four or more population surplus. Check the growers and Squig cave after the choice. |
| 13 | The Moon Empress’s Roost | Show one 1% roll each turn against an eligible enemy Hero in the owner’s lands. Explain immortal targets and what happens on a sack. |
| 14 | A Garden of Morr | Show the correct effects for the current owner. Verify the sealing of graves and Knights of Morr separately from the Vampire Counts’ corpses, corruption, relations and Grave Guard. |
| 15 | A Cult of Sotek Sacrificial Pit | Show current Skink defenders out of three. Explain that every qualifying Skaven army defeated here or in an adjacent province still removes 30 Skaven corruption after the garrison fills. |
| 16 | A Dwarfen Engineers’ Workshop | Separate recruitment, permanent range and defensive ammunition. Follow the Dwarf Construction Site’s general event warning. Hide the inactivity timer. Clear the warning once the engineers settle. |
| 17 | An Akshina Safe House | Use the Assassin’s Hideout style of trait hint with the correct provincial Lord scope. Hide the training odds. Explain the conditions that close the house. |
| 18 | A Temple of Manann | Separate starting movement from sea attrition protection. Explain the affected coastal and adjoining sea regions and the loss of the blessing. |
| 19 | A Blood Dragon’s Challenge | Show the movement penalty and a Lord interaction. Distinguish the unanswered challenge, an active duel and the completed Keep. |
| 20 | A Troupe of Wardancers | Show the first settlement defence as the departure condition. Give no turn limit. |

### Locations 21–30

| # | Location | Required behaviour |
| --- | --- | --- |
| 21 | A Forgotten Cask of Bugman’s XXXXXX | Show the guards and gold. Hint at an event for a Lord ending a turn here. Remove the interaction after resolution. |
| 22 | A Slayer’s Last Stand | Flag the next provincial victory. Update the objective once the hunt begins and clear it when resolved. Keep the enemy and reward hidden beforehand. |
| 23 | A Stranded Dwarfen Gyrocopter | Show defensive bombs separately. Hint at local construction, repairs or artillery at turn end. Reflect the airfield’s changed coverage. |
| 24 | The Abandoned Menagerie | Show mutually exclusive escape chances per turn. Safe at 0 or above, 10% from −50 through −1 and 25% below −50. |
| 25 | The Pigeon Loft | Under siege, show the 80% hit and 20% misfire as alternatives. Distinguish the 10% loss to attackers from 25% damage to the main building. |
| 26 | The Halfling’s Kitchen | Show joints out of three, the wounded army requirement and the need for a farm or tavern. Show repeat progress and when cooking pauses at capacity. |
| 27 | The Unpaid Toll | Show the 40% deduction and gold collected towards 2,000. Flag settlement of the debt and handle loss of the last Dwarf contact. |
| 28 | A Misplaced Plaque of the Old Ones | Show technologies completed out of three, current Lizardmen relations penalty and the event hint. Check both subsequent forms. |
| 29 | The Sleeping Guardians | Explain the wall and settlement defence conditions. Distinguish sleeping, awakened and unavailable defenders, including sallies. |
| 30 | A Squig Infestation | Show broods out of three, the two-turn hatching cycle, growth cost and release once per siege. Show Greenskin recruitment only where applicable. |

### Locations 31–40

| # | Location | Required behaviour |
| --- | --- | --- |
| 31 | The Thirteenth Bell | Show tolls out of thirteen, current Skaven corruption, income and demolition price. At zero the Bell falls silent. Warn prominently that the thirteenth toll at 100 costs the settlement. Explain the two-in-three chance of +13 corruption, otherwise −13, then up to three checks per turn at the current corruption percentage and +5 per earlier toll, capped at 100. Put that calculation in secondary details. |
| 32 | The Prophet of Doom | Show Unbreakable below zero, six Flagellants at −25 or lower and eight at −50 or lower. Group the event under **both** 100 Control and zero total corruption. Clear the prompt during the invasion and at the Shrine of Order. |
| 33 | A Wyvern’s Nest | Show eggs hatched out of three and qualifying victories in this or an adjacent province. Update defenders, growth, Control and trade goods after each of the first two. Flag the third hatch. Both endings keep two defenders. |
| 34 | A Stranded Steam Tank | Hint at ending a turn here with at least two cavalry or chariot units in one army. Keep the options hidden until then. Show the current defensive shots. |
| 35 | The Frozen Mammoth | Separate income, trade goods and snow protection. Hint at artillery fighting here on either side. Clear the hint once thawed. |
| 36 | A Doom Diver Proving Ground | Show attrition through immunity and the owner’s strike allowance. Flag artillery garrisoned here at turn end. Only the Long Range Waaagh! shows the doubled attrition, training, accuracy and income trade-offs. |
| 37 | The Relic of Saint Someone | Hint at a visiting non-player Empire, Bretonnian or Kislevite army. Explain the need for a religious building. Once dedicated, show the correct cavalry and relations for each of the four patrons. |
| 38 | A Field of the Restless Dead | Show the growing Grave Guard garrison out of four and a general event warning. Check the owner-specific resolution after the fourth regiment. |
| 39 | A Shrine to the Great Maw | Show places filled towards twelve, the contributions of farms and armies, and milestones at three, six and twelve. Distinguish one-off rewards from recurring feasts and carry over surplus places. |
| 40 | A Deserted Slave Market | Show the actual payment from trade. Flag a victory anywhere against Dark Elves or Chaos Dwarfs. Show the visiting Lord alternative when both are extinct. |

### Locations 41–47

| # | Location | Required behaviour |
| --- | --- | --- |
| 41 | A Pilgrims’ Encampment | Separate upkeep and defenders. Hint at a successful settlement defence or a later Grail Knight visit. Keep the bill visible at the chapel. |
| 42 | An Abandoned Plague Cauldron | Flag the event at 50 or more Nurgle corruption. Explain triple weighting in eligible Nurgle return draws. Avoid a fixed probability. Check Nurgle and other owners before and after both choices. |
| 43 | A Greenskin Fightin’ Pit | Show eligible recruits towards three and highlight the next champion at 2/3. Reset progress after each champion. Show the first recruitment unlock only once. |
| 44 | A Burnt-out Witch Hunter’s Residence | Display the actual corruption selected and its change. Flag a lone Hero ending a turn here. Check that the chapter uses the recorded corruption and drops the investigation prompt. |
| 45 | A Skaven Burrow Collapse | Show +30 local Skaven corruption per qualifying Under-City destroyed anywhere in the owner’s lands, including the first. Explain the search for another. Add a danger warning at 100. |
| 46 | A Refugee Quarter | Show the bill, growth and event conditions for a settlement upgrade, maximum tier or resettlement of a recorded ruin. Check all nine charters and the end of the bill on either choice. |
| 47 | A Deserted Chaos Warshrine | Show enemy field armies destroyed anywhere out of three. At 3/3 switch to a Lord ending a turn here. Remove the objective after resolution and check the final corruption and relations. |

## Implementation and safeguards

- Start from the [r2 pack](dist-preview/r2/uncapped_unusual_locations.pack). Verify its SHA-256 against the release record and preserve a copy before rebuilding. Keep the original settlement fix, historical packs, artwork and r2 gallery intact.
- Separate flavour, effect rows, conditions, secondary details and discovery text in the [location definitions](preview/locations.py) and [builder](preview/build_preview.py). The current builder shares `item.rules` between the short description and discovery incident. Changing one must not silently strip the other. Keep the existing [event text](preview/events.py) consistent.
- Inspect the installed game’s `building_effects_junction`, `building_effect_context_expressions`, `effects` and `effects_additional_tooltip_details`. Reuse matching vanilla notices such as `wh3_main_minor_cults_chance_of_event_dummy`. Verify that any added display effect has no gameplay bonus or script consumer. Extend [record support](preview/records.py) and [validation](preview/check_preview.py) where needed. Derive displayed numbers from the same values as the campaign logic.
- Preserve the **47 discovery keys and 277 existing variants**, including all 221 Bell price states counting its starting form. Read the current [site state](preview/sites.lua), owner, phase and pending choice. Refresh after relevant actions, ownership changes, demolition, replacement and reload. Keep active risks distinct from spent events even when two buildings share the same key.
- Test each kind of notice against the script that actually fires it. At +24 Control the Last Loaf should show what will happen at +25 without implying the choice is already due. After the player keeps the bakers, crossing +25 a second time must never promise the same decision. At the Workshop, five idle turns should still prompt the engineers even though the tooltip hides their deadline.
- Keep the same placement rules, odds, timing, random draws, recruitment rights, garrisons, costs, rewards and save behaviour. Compare against r2 using identical staged inputs. A hover, reopening the panel or loading a save must never advance a story or grant anything.

## Acceptance tests and delivery

1. Extend the packed-data checks across all **324 existing building records**. Check localisation, formatting tokens, icons, conditions, scopes, duplicate modifiers, obsolete hints, hidden story details and exact garrison references. Exercise [placement](tests/campaign.lua) and [story](tests/stories.lua) regressions, including zero, just below, exactly at and just above each applicable threshold.

   ```sh
   python -B preview/build_preview.py
   python -B preview/check_preview.py
   python -B tests/check.py
   ```

2. Inspect all 47 starting tooltips in English single-player Immortal Empires. Capture each at normal campaign scale. Check the longest examples at a smaller viewport and a second UI scale for clipping, broken icons, unreadable rows and secondary hovers. Test both a fresh campaign and copies of r2 saves with existing sites, partial counters, spent events, transformed buildings and pending choices.
3. Exercise live transitions in each batch. Include the Loaf crossing +25, the Coach going from 2/3 through both answers, active and spent Red Crown camps, the Scrapheap completing, Menagerie risk at −51/−50/−1/0, the Bell at 12 tolls with 99 and 100 corruption, and the Warshrine at 3/3. Reopen the panel, switch settlements, save and reload, and check loss of ownership. Repeat representative checks alongside Ambush, Corruption and Public Order Uncapped.
4. Record results in `preview/evidence/tooltips-r2.1/`. For each location link the starting screenshot, any changed states checked, expected and observed values, game build, test setup and limitations. Distinguish live play, staged conditions and automated checks. Mark unverified behaviour clearly. Fix discrepancies and repeat affected tests.
5. Rebuild twice and compare bytes. Start, save and reload with only the clean delivery pack enabled. Update the campaign guide, changelog and draft Steam change notes. Preserve the approved description unless a player-facing fact needs correction.
6. Refresh the [offline preview](workshop/preview.py) in a separate r2.1 output using genuine full building tooltips in catalogue order. Keep the Marienburg cover, launcher PNG once in slot one, then 47 starting screenshots. Keep the launcher out of the description. Check the archive, navigation and readability at Workshop width. Follow the [artwork notes](art/WORKSHOP.md) and shared Workshop guidance when preparing the gallery.

Report the candidate pack path and SHA-256, offline gallery, test results, evidence and any counters that still require the regional effects panel. Deliver the candidate for review. Publishing the update is a separate step.
