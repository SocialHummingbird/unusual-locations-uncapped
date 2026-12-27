# Unusual Locations Uncapped · Batch 6 · Draft goal

[Previous batch](GOAL-BATCH-05.md) · [Campaign guide](preview/README.md) · [Event tooltip rules](GOAL-EVENT-TOOLTIPS.md) · [r2.4 trait checks](preview/evidence/trait-tooltips-r2.4/README.md) · [Release record](workshop/uncapped_unusual_locations.json)

Give players in parts of the world with few eligible Unusual Locations **13 new places they can find in any settled region**. Implement locations 48–60 in single-player Immortal Empires. Take the mod from 47 to **60 discoveries** alongside the 40 original types on the r2.4 game build. Check the installed game’s count before building.

Across **all 60 locations and their later forms**, show every unit a building adds to the garrison in the game’s **Provides garrison** section. This includes 30 existing locations and eight in this batch. Keep the actual defenders and recruitment rules of locations 1–47 unchanged.

Play **all 19 answers to nine new dilemmas** through the campaign interface. Test the Cellars, Roost and Black Grail Knight through their automatic events. Spend several turns at the inn with Judy and Luna and fight a settlement defence with them. Measure whether players find locations more often in previously quiet provinces.

Deliver a local pack, reproducible source, original art, an updated guide and evidence from Warhammer III. Keep r2.4 available and leave Steam and GitHub unchanged. This draft covers implementation and testing only.

## Discovery

Every new type can appear for **any playable race** in any occupied settlement the human player owns with a free Unusual Location slot. Use the active player’s turn. There are no requirements for climate, continent, settlement tier, port, local race, buildings, Control, corruption, visitors or recent events. A condition in the last column matters only **after discovery**.

The proposed opening turns and chances below are for balance testing. The first turn is inclusive. Roll once per type when a search reaches it and at least one settlement qualifies. On success choose one eligible settlement at random. Having ten settlements gives the type one roll. The event percentages in the last column are separate rolls.

| No. | Location | From turn | Discovery chance | Answers | What happens next |
| --- | --- | --- | --- | --- | --- |
| 48 | The Sleeping Giant | 8 | 5% | 2 | 5% chance each turn that he wakes. |
| 49 | The Troll-Fat Renderers | 10 | 5% | 2 | 3% chance each turn of a Troll army. Defeat it to hear the offer. |
| 50 | Blackpowder Cellars | 8 | 6% | 0 | Sacking or razing the settlement sets off the powder. |
| 51 | A Cracked Waystone | 12 | 5% | 2 | Start a later turn with every local corruption at zero. |
| 52 | The Gnoblar Curiosity Market | 5 | 6% | 2 | The third item arrives after 15 turns. |
| 53 | The Gallows Tree | 5 | 6% | 2 | Reach +50 Control or higher. |
| 54 | A Runaway Hellcannon | 15 | 4% | 2 | 2% chance each turn, rising by 1 percentage point per defensive battle. |
| 55 | The Anvil That Hammers Itself | 25 | 4% | 2 | Complete the tenth unit of local recruitment in the province. |
| 56 | The Harpy Roost | 5 | 5% | 0 | Each successful settlement defence attracts another flock, up to six. |
| 57 | Door Without a Wall | 30 | 4% | 3 | An unembedded Hero of yours ends a turn in the region. |
| 58 | The Black Grail Knight | 15 | 5% | 0 | Ten consecutive turns without a battle in the province and a Lord of yours in the settlement. |
| 59 | A Bickering of Horrors | 10 | 6% | 2 | Complete your next technology. |
| 60 | The Storyteller and the Daemon | 5 | 4% | 0 | A fresh story changes Control each turn. No dilemma. |

### Keep the search fair

- Register IDs `63732048`–`63732060` in [the catalogue definitions](preview/locations.py). Give later forms separate keys in the same slot, outside the discovery pool. Honour campaign options, existing slot exclusions and the one-turn pause after a discovery, including across reloads. Keep each normal discovery to once per campaign. Clearing a slot lets a different type appear there on a later search.
- Start with [r2.4 placement](preview/expansion.lua). From turn 5, keep the 8% initial attempt. After a miss, allow a second search at 12% for 1–20 unused types open to the race and turn, 8% for 21–30 and 4% for 31 or more. Skip it at zero. Keep all types in the shared pool. Test 0, 1, 20, 21, 30 and 31, including a campaign where only these new types remain.
- Adding universal types can reduce how often some races get a second search. Compare r2.4 with the expanded pool. Measure eligible types, chance of a discovery, mean wait and frequency of existing local or racial discoveries. In a separate calculation, exclude the 13 from the count that sets the second search chance. Keep them eligible for both searches and use 12% when only they remain. Report the trade-off. Keep r2.4’s counting rule in the playable build.
- Repeat the [turn 20 Marienburg comparison](preview/README.md#how-often-they-appear) for all four owners. With everything unused, expect **11** extra candidates there. On turn 40 expect **13** more for Nurgle in Zanbaijin, Skaven in Skavenblight, Chaos Dwarfs in Zharr-Naggrund and the Empire in Altdorf. Hold settlement and campaign conditions fixed between runs. Include a minor inland settlement outside the Old World. Record the settings, sample size or calculation and results.

## Show the garrison the way Warhammer III does

Hovering over an Unusual Location should give the player the same **Provides garrison** list they see on an ordinary garrison building. Capture an unmodified building with several unit types as the reference. Match its heading, position below the effects, unit icons, counts, localised names, spacing, wrapping and unit details on hover.

The [Pilgrims’ Encampment in r2.4](workshop/r2.4/gallery/ulu-tooltip-41.png) splits the defenders between two places. Show **3 Battle Pilgrims** and **1 Grail Reliquae** together under the same heading. After consecration, the Grail Chapel adds **1 Grail Knights** to that list. Remove the separate green **Garrison** and **Additional garrison** lines throughout the mod.

| When defenders first appear | Existing locations | New locations |
| --- | --- | --- |
| On discovery | 6, 9, 10, 11, 12, 14, 15, 20, 21, 22, 24, 29, 32, 39, 40, 41, 43 | 48, 50, 54, 56, 58, 60 |
| Only in a later form | 8, 19, 26, 27, 28, 33, 34, 35, 36, 37, 38, 46, 47 | 53, 59 |

- List the **current building’s contribution**. Group identical unit keys into one entry with the correct count. Keep distinct variants and named Heroes separate. Omit the section when the building contributes nothing. Keep the settlement’s other defenders, field armies, recruitable units and future rewards out of the list. Retain trigger notices that explain how the garrison can change.
- Use the [building’s armed citizenry records](preview/build_preview.py) as the source for each form. Reuse the game’s `building_info_garrison_effects` list and unit entries. Check what the game supplies for different owners. Where it supplies only some entries or none, fill the gaps using the same in-game unit rows. Reconcile by unit identity and quantity. Do not add troops, grant recruitment permissions or alter a faction’s roster to make its icons appear.
- Replace the [generated text list](preview/tooltips.py) and [partial-list workaround](preview/tooltips.lua). Keep changes confined to the mod’s building tooltips. A renamed text line or a second list does not meet the goal. If the engine prevents a unit from displaying correctly, record the unit, owner and screenshot as an unresolved gap.

### Garrison checks in game

1. Derive a checklist from every building level with defenders. The r2.4 baseline has **65 levels across 30 locations**, comprising 17 starting buildings and 48 later forms. Include every new level with defenders and test transitions to empty levels. Extend [packed tooltip checks](preview/check_tooltips.py) and [UI tests](tests/stories.lua) for complete, partial and absent native lists, repeated units, mixed rosters and repeated hovers.
2. Compare the visible counts, icons, names and unit details with the building records and its actual contribution to the settlement garrison. Test owners with and without native access to the units. Recheck the [Breeding Pits](workshop/r2.4/gallery/ulu-tooltip-11.png), [Menagerie](workshop/r2.4/gallery/ulu-tooltip-24.png), Encampment and Chapel, all four guns of the Long Range Waaagh! and all nine Refugee Quarter charters. Verify a recruitment allowance alone produces no garrison entry.
3. Watch the list change as the Harpies grow from three to six, the Sleeping Guardians lose and regain their walls, and the Knight leaves the defence and is succeeded by the Grave. Check both Gallows and Horrors outcomes. Verify Judy and Luna each have their own entry and that the Cave lists three separate Horror units.
4. Switch settlements, reopen the panel, save and reload, transform or remove the building and change owner. Check for missing, stale or duplicate rows, empty headings and clipping at both UI scales. Capture the full tooltip for every affected form, including the older locations. Record the results alongside the vanilla reference in the batch evidence. Update the [guide’s garrison explanation](preview/README.md#reading-a-location) once the unified list is verified.

## What to build and prove in Warhammer III

Unless a rule says otherwise, make recurring checks once at the start of the settlement owner’s turn, beginning on the next turn after discovery. Count completed turns from discovery. Apply Control and growth in the province, corruption in the region, and research and diplomacy to the owner’s faction. For provincial revenue at 58 and 60, measure the change in the income breakdown and identify any sources the modifier misses. A permanent building form has no expiry. Benefits tied to a building end when it goes. Earned rewards follow the rules below. **†** marks a proposed detail to test.

### 48. The Sleeping Giant

All armies starting their turn in the region lose 25% campaign movement. The province loses 20 growth. One Giant defends the settlement. Roll **5% each turn** for **Let Sleeping Giants Lie**. Stop rolling when he wakes.

- **Feed him.** Keep the Giant in the garrison and −20 growth permanently. Remove the movement penalty.
- **Get him drunk.** Spend **500 gold** once. He recounts tales from the collective memory of the Giants, giving the faction **+20% research rate for 10 turns**. He leaves and the slot clears.

Test a failed roll, 499 and 500 gold, both sides of the regional boundary, the first turn after feeding him and the exact expiry of the research bonus.

### 49. The Troll-Fat Renderers

Lose 30 growth. **Every army in the province** gains Regeneration and 25% weakness to fire, including enemies and passing armies. Apply both on entry and remove both on exit. Check a battle immediately after crossing the border in each direction. Preserve any Regeneration or weakness a unit already had.

On a **3%** roll, **Some Assembly Required** spawns one hostile army of Trolls, River Trolls and Stone Trolls. Suspend further rolls. When the owner defeats that army, a representative of Altdorf’s **Grandmarkt Gourmand Club** arrives, having heard particularly good things about the Trolls. Use **A Matter of Taste** for the dilemma. The club appears in [*WFRP · Altdorf, Crown of the Empire*, p. 191](https://fliphtml5.com/jtnuh/lzpl/Warhammer_Fantasy_4e_-_Altdorf_Crown_of_the_Empire/191/).

- **Accept the offer.** Gain **10,000 gold** and close the renderers.
- **Turn them down.** Pay **2,000 gold** once. Keep the original growth penalty and provincial battle effects permanently. Remove the 3% roll.

Track the actual invading force. Test an unrelated victory, a surviving invader and a third party destroying it. † If a third party removes the army, resume the roll without granting the offer. Check that the dilemma cannot pay twice.

### 50. Blackpowder Cellars

Give defending troops **+100% ammunition** in settlement battles, increase local recruitment cost by 5% and add two Great Cannons to the garrison. **A Particularly Loud Goodbye** is automatic.

- **Sacked.** Destroy the Cellars, deal 50% damage to each surviving building and inflict 25% casualties on the sacking army.
- **Razed.** Destroy the **entire army that razed the settlement**. The settlement stays in ruins. Apply the game’s normal rules for wounded or immortal characters. Spare reinforcements and bystanders.

Identify the acting force and site before the game clears the slot. Test sack, raze, ordinary occupation and a later raze after the powder has already gone. Check casualties, surviving buildings and the campaign map after reload.

### 51. A Cracked Waystone

Give **+10 Untainted** against every corruption and −30 Winds of Magic reserve capacity to all armies in the province. At the first later turn start when every local corruption is zero, offer **The Great Vortex**. Test a clean settlement at discovery and a single remaining point in any corruption.

- **Restore it.** Increase cleansing to **+15 Untainted in total** and end the Winds penalty.
- **Shatter it.** Replace it with a permanent magical fissure. Remove cleansing and the penalty. Give all provincial armies **+40 reserve capacity**. Each turn pick one corruption at random and apply a **+10** source for that turn. Replace the previous source. Leave accumulated corruption to the game’s normal rules.

Check the actual direction of change in the corruption panel. Check consecutive identical draws, a changed type, removal and reload.

### 52. The Gnoblar Curiosity Market

Pay **200 gold per turn**. Draw three distinct trade resources once. Produce three of each per turn and award a random magical item after 5, 10 and 15 turns. Award the third item before **Everything Must Go!** opens.

- **Keep the market.** Produce six of each original resource. Upkeep becomes **300 gold per turn in total**. Give another random item every ten turns from the decision.
- **Send them away.** Gain one additional rare item and clear the slot.

Check output with no trade partner, the treasury on either side of the decision and item delivery on the due turn only. Reload before and after each award. Keep all items already received.

### 53. The Gallows Tree

Give **+15 Control, −40 growth, +20 Vampiric corruption and +10% ambush success chance for friendly armies in the province**. At +50 Control or higher, offer **A Shortage of Criminals**.

- **Stop the executions.** Clear the slot and remove all four effects.
- **Keep the Haunted Gallows.** Retain the corruption and ambush bonus. Remove the Control and growth modifiers. Add three Cairn Wraiths and two Hexwraiths to the garrison.

Test +49, +50 and a jump past +50. Compare friendly and enemy armies on either side of the province boundary. A later fall in Control cannot reopen the dilemma.

### 54. A Runaway Hellcannon

Apply −5 Control, +5 Chaos Undivided corruption and **−5 relations with Chaos Dwarfs**. Add one Hellcannon to the garrison. Start **Off the Chain** at **2% per turn**. Each defensive battle at the settlement adds one percentage point permanently, up to 100%. Show the current chance.

- **Reinforce the chains.** Spend 50 gold per turn. Keep the gun and all three modifiers. End the risk.
- **Let it loose.** Remove the building, including its diplomacy penalty. Spawn a hostile army with Hellcannons. Defeat that force to unlock one recruitment place for **The Soul of Damnation**, or add one if the faction already has access.

Check the roll before and after a defence and at the cap. Track the released army independently of the cleared slot. Hire the Regiment of Renown with both a foreign faction and a faction with existing access. Check cost, upkeep, disbandment, recovery and rehiring. The campaign-long place survives reloads and changes of settlement owner. The garrison gun uses no allowance.

### 55. The Anvil That Hammers Itself

The local smiths are out of work. Apply **−2 Control and −10% provincial building income**. Units the owner recruits locally in the province permanently gain **+10 armour and +10% weapon strength**. At ten completed recruits, offer **The Smith’s Due**.

- **Pay the smiths.** Keep the Anvil and its original effects for an additional 100 gold per turn. End the count.
- **Destroy the Anvil.** Gain a rare weapon and clear the slot.

Verify that the tenth recruit receives the improvement. Complete two units at nine and trigger one dilemma. Exclude cancelled orders, transfers, garrisons and recruits raised elsewhere. Compare actual unit cards before and after moving, transferring and closing the site. Units trained earlier keep their bonuses.

### 56. The Harpy Roost

Apply −10% local building income and start with three Harpy units in the garrison. **A Growing Flock** adds one for each successful defence of this settlement, up to six. Besieging armies suffer **8% attrition each turn, bypassing attrition immunity**. There is no dilemma.

Test three, four, five and six flocks and another win at the cap. Measure troop losses on an ordinary besieger and one with active immunity. Compare against the same siege without the Roost. Check that lifting the siege stops the damage and that an unrelated army in the region takes none.

### 57. Door Without a Wall

Give +20% research rate, +5 Tzeentch corruption and −5 Control. When one of the owner’s unembedded Heroes ends a turn in the region, remember that Hero and offer **What’s on the Other Side?**

- **Open it.** The visiting Hero gains five ranks, a permanent +15% Hero action success chance and +20 Winds of Magic reserve capacity for the army they join. Clear the slot.
- **Seal it.** Replace the Door with the **Sealed Threshold**. Replace the original effects with +5 Untainted and −30% enemy Hero action success chance in the province.
- **Best Leave It Alone…** Keep the Door and all three starting effects indefinitely. Permanently retire the event, including after another visit or a reload.

Test an embedded Hero, a foreign Hero, several eligible Heroes and a visitor near maximum rank. Check the reward follows the chosen Hero between armies. Verify the third button through the actual dilemma panel and confirm the original four dedications for location 37 still work.

### 58. The Black Grail Knight

He swore to let no one pass. Now nobody has even tried. Reduce movement by **50% for all armies starting their turn in the province** and **provincial revenue by 50%**. Add the Black Grail Knight to the garrison. Give him a distinct black spectral appearance and his own identity, using the Green Knight’s combat profile with Unbreakable, Terror and Magical Attacks.

**An Insult to My Honour!** happens automatically.

1. Count consecutive complete turns without **any battle in the province**. Any battle there resets the count, whoever fought it. A battle outside the province has no effect.
2. At **10/10**, wait until a Lord of the owner is actually garrisoned in this settlement. Show what is missing. A new provincial battle while waiting resets the count.
3. Remove the Knight from the defending garrison and have him attack this settlement as a hostile force. Field him alone if the engine permits. Prevent him appearing on both sides, starting a second challenge or resetting his own trigger.
4. Defeat him to replace the site with **The Black Grail Knight’s Grave**. Remove both penalties. Give it the effects of the game’s Grail Knight’s Grave under the new name. Keep the ordinary discovery independent. A player of any race can receive the Grave through this story.

Check the installed original against **+2 Control, +10 Untainted, one Grail Knights unit and one Grail Reliquae**. Match the original `mc_grail_knight_grave.lua` check on `CharacterTurnStart`. At **75 Control** or higher, each character of a non-Bretonnian owner starting a turn here has a **5% chance of gaining The Blessing of the Lady, rising to 20% in the settlement**. Verify the trait, its ability and +5 relations with Bretonnia. Show the eligibility, trait and both odds on the Grave.

Test turns 9 and 10, a late Lord, a Lord outside the walls, the reset while waiting, victory and loss. Fight a manual battle and check the distinctive combatant. Verify that the real Green Knight can still be summoned normally. A lost settlement or a failed army creation must never award the Grave.

### 59. A Bickering of Horrors

The Pink Horrors are stuck on a riddle. Apply **+10 Tzeentch corruption, −5 Control, +20 Winds of Magic reserve capacity** for friendly armies in the province and **+20% Winds recharge rate** for them in battles there. Completing the owner’s next technology helps solve part of the riddle and triggers **Oh! We Know This One!** Include research already under way at discovery. Ignore earlier completions and other factions’ research.

- **Help them.** Apply **−100% research rate for 10 turns** and clear the slot. Give the faction a permanent, usable **Exalted Horror Hero**. † Use an Iridescent Horror of Tzeentch as the basis. Test a rank 15 immortal caster with the Lore of Tzeentch, independent of normal Hero capacity, and a **Nearly There** trait granting +10 research rate while active.
- **Tease them.** Create the permanent **Cave of Befuddlement**. Retain all original effects and add **10 points of faction research rate**. Add one unit each of Blue Horrors, Pink Horrors and Exalted Pink Horrors to the garrison.

Test a faction with no native access to the Hero and one at capacity. Select, embed and use the Hero in battle. Check research progress with and without other bonuses for all ten turns and after expiry. Report the measured rate, including any contribution from the Hero. Defend the Cave with its three regiments and finish another technology without triggering a second event.

### 60. The Storyteller and the Daemon

Judy and Luna have settled into the inn. The Witch Hunter left with a headache, the inn refuses to catch fire and the two of them are still buying rounds. Give the faction **+5 research rate** and the province **+5% revenue**. Roll one integer uniformly from **−15 to +15 Control** on discovery and once each subsequent owner turn. Replace yesterday’s result. Keep the current story and value stable through every hover and reload.

† Use a short line on the tooltip to tell the player what happened last night. Use the exact roll for Control.

| Control | Last night at the inn |
| --- | --- |
| −15 to −11 | Luna told a story. Half the village fled. |
| −10 to −6 | The argument has spread to three other taverns. |
| −5 to −1 | Nobody liked the bit where the knight died. |
| 0 | Both storytellers fell asleep. |
| +1 to +5 | Somebody bought another round. |
| +6 to +10 | Even the watch stayed for the ending. |
| +11 to +15 | Judy told the one about the pig. |

Give the settlement two named, visually distinct **garrison Heroes**. Neither uses recruitment capacity. † Proposed battle equipment and spells follow.

- **Judy** is a female Heavens wizard on foot, with a blue robe, book and staff. Use a Damsel of Heavens profile with Encourage, Harmonic Convergence, Curse of the Midnight Wind, Urannon’s Thunderbolt and Comet of Casandora.
- **Luna** is a silver-haired, violet Daemonette on foot with an Alluress profile, Fear, Daemonic, Magical Attacks, Lash of Slaanesh, Acquiescence, Hysterical Frenzy and Slicing Shards.

Inspect both cards, appearances and spells in a manual defence. Test the extremes, zero, repeated values and changes of sign. No dilemma, countdown, spreading corruption or forced departure. The two are quite happy where they are.

## Campaign integration and presentation

- Extend [sites](preview/sites.lua), [campaign listeners](preview/campaign.lua), [turns and battles](preview/turns.lua), [army effects](preview/armies.lua), [recruitment](preview/recruitment.py), [events](preview/events.py) and [choices](preview/choices.lua). Keep all existing save keys. Save stages, counters, due turns, selected resources and items, current random effects, original owner, settlement, visiting Hero and spawned force identities. Support three answers at the Door and four at the Relic of Saint Someone.
- Recheck the owner, target and treasury when a decision resolves. Disable unaffordable one-off payments. Handle failed spawns, replacements, duplicate callbacks and missing targets without double charges, lost choices or duplicate rewards. Test demolition, occupation, razing and abandonment before and after each transition. Cancel stale prompts, remove expired effects and preserve earned rewards. Account for the Cellars’ final blast and the released Hellcannon even after their slots clear.
- Give the Knight, Judy and Luna their own unit records, visual designs and cards. Reference installed profiles without changing vanilla characters or redistributing their assets. Verify that the correct models, abilities, names, allegiance and unit counts appear on the battlefield. Record any engine constraint and its gameplay impact before changing a design.
- Produce **13 original campaign paintings at 380 × 214 and 13 matching building icons at 74 × 74**. Follow [batch 5](art/batch-05/index.html) for masters, prompts, overview and offline gallery in `art/batch-06/`. Update `Location.art_folder` to route the full 48–60 range and its variants correctly. The existing ten-at-a-time calculation puts 48–50 in batch 5. Compare every packed image with its source. Deliver `dist-preview/Unusual Locations Uncapped - Art 48-60.zip`.
- Write English discovery messages, incidents, dilemma text and building tooltips. On the **main building tooltip** show active benefits and penalties, who is affected, geographical scope, timing, exact event chances, thresholds, progress, resets, pending stages and any trait the site can grant. Show serious automatic risks before they happen. Keep placement odds in the guide and unopened dilemma rewards in the dilemma. Remove spent warnings after leaving the Door alone, keeping the renderers or chaining the Hellcannon.
- Extend [tooltip definitions](preview/tooltips.py), [live values](preview/tooltips.lua) and [checks](preview/check_tooltips.py). Hovering, opening an event and loading a save must never advance a counter or draw a new result. Check long text at 2560 × 1440 at 140% and 160% UI scale. Capture the **full in-game building tooltip** for all 13 discoveries, their changed states and every affected garrison form from locations 1–47. Keep these local for review, separate from the art archive.

### Examples for the main tooltip

| State | Suggested text |
| --- | --- |
| Renderers, before the attack | Each turn there is a 3% chance that a hostile Troll army will appear. Defeat it to trigger a dilemma. |
| Cellars | Sacking this settlement sets off the powder. Razing it destroys the entire army responsible. |
| Hellcannon, after three defensive battles | Each turn there is a 5% chance of a dilemma. Each defensive battle here adds 1 percentage point, up to 100%. |
| Black Grail Knight, waiting for a Lord | Peaceful turns 10/10. Garrison a Lord here and the Knight will attack. Any battle in the province resets the count. |
| Horrors, still bickering | Completing your next technology will trigger a dilemma. |

## Build, test and hand over

1. Before replacing any output, verify the current pack against the [r2.4 release record](workshop/uncapped_unusual_locations.json) and the Workshop preview archive against the [r2.4 gallery checksum](preview/evidence/trait-tooltips-r2.4/gallery.txt). Preserve both files in `dist-preview/r2.4/` and the release metadata in `workshop/r2.4/release.json`. Keep the original pack SHA-256 `68bb587655ce789dfc0e083547e43dabbf87cb6cf183edc15bc297cce7cd7224`. Leave earlier archives, published gallery and cover, launcher thumbnail and standalone settlement fix in `dist/` intact.
2. Extend the [builder](preview/build_preview.py), [pack checks](preview/check_preview.py), [placement tests](tests/campaign.lua) and [story tests](tests/stories.lua). Test the turn before and the first eligible turn for each site, multiple valid settlements, occupied slots, AI settlements, disabled content, reuse and reload. Test every branch, negative case and boundary above. Validate database keys, effects, scopes, text, units, spells, dilemmas and art against the installed game.
3. Scope the existing release comparisons to unchanged records. Preserve checks on **47 original mod discoveries and 277 later forms**, the r2.2 Untainted fixes, r2.3 event notices and r2.4 trait warnings. Assert 60 discoveries, **31 locations with dilemmas** and all new forms separately. Retain coverage for the settlement reuse fix and locations 1–47. Run from the repository root.

   ```sh
   python -B preview/build_preview.py
   python -B preview/check_preview.py
   python -B tests/check.py
   ```

4. Use an isolated, English single-player Immortal Empires setup. Start fresh and upgrade **copies** of r2.4 saves with existing sites, progress, a pending decision, an active hunt and earned rewards. Record the installed build and enabled mods. Verify old progress survives and the new types can appear in an upgraded campaign. Keep the player’s own saves and normal mod setup intact.
5. Exercise all 13 discovery checks in Warhammer III. Observe an unforced turn-start discovery in the enlarged pool. Use separate saves to play the **19 answers** and all automatic outcomes. Stage rare conditions as needed, then use the campaign’s actual listeners, player decisions, battles, recruitment and end turns. Include manual and autoresolved fights. Save and reload before a trigger, with a decision pending and after a reward. Repeat relevant checks with Ambush Uncapped, Corruption Uncapped and Public Order Uncapped together.
6. Record each location and outcome in `preview/evidence/batch-06/README.md` with build, faction, region, turn, setup, expected and observed numbers, screenshots, log extracts and reload results. Distinguish ordinary play, staged conditions, forced rolls and simulated callbacks. A script result alone cannot verify a campaign effect. Fix failures and retest. Mark any unobserved result **unverified**.
7. Update the [catalogue](LOCATIONS.md) and [campaign guide](preview/README.md) with verified behaviour, discovery comparisons and compatibility limits. Build twice and compare bytes. Remove all test controls, diagnostic scripts and forced rolls from delivery. Launch with only the final pack, start a fresh campaign, save and reload. Report the pack at `dist-preview/uncapped_unusual_locations.pack`, its SHA-256, the art archive, evidence, measured results and any outstanding gaps. Stop before publication.
