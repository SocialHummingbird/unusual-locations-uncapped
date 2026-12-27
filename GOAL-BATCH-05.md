# Unusual Locations Uncapped · Batch 5

[Implementation and test results](preview/evidence/batch-05/README.md) · [Location designs](LOCATIONS.md#all-47-locations) · [Preview guide](preview/README.md) · [Previous campaign results](preview/evidence/batch-04/README.md)

Extend the single-player Immortal Empires preview from 40 to **47 discoverable Unusual Locations**. Implement locations 41–47, from A Pilgrims’ Encampment to A Deserted Chaos Warshrine. Give each its own artwork, discovery message and visible campaign effects. Test all seven in Warhammer III, including the decisions, permanent rewards and consequences of losing the settlement.

Play **both answers to each of four dilemmas** through the campaign interface. Repeat both Refugee Quarter answers for all nine communities. This gives **24 outcomes to check** across the Cauldron, Residence, Quarter and Warshrine. The Encampment, Fightin’ Pit and Burrow progress without a dilemma. Verify their triggers in play too.

Deliver the expanded local pack at `dist-preview/uncapped_unusual_locations.pack`, reproducible source, the art archive and campaign evidence. Before rebuilding, verify the [batch 4 checksums](preview/evidence/batch-04/SHA256SUMS) and archive the current forty-location pack in `dist-preview/batch-04/`. Preserve the archived thirty-location pack, the [private twenty-location release](workshop/uncapped_unusual_locations.json) and its copy in `dist-preview/r1/`, and the standalone settlement fix in `dist/`. Leave the Workshop unchanged.

## Discovery and existing campaigns

Use the [catalogue](LOCATIONS.md) for the design. The first turn is inclusive. The chance applies once when a search reaches that type and finds at least one eligible settlement. **Recent** means the current turn or the preceding nine. **Here** means the settlement’s region. Values marked † are proposed for balance testing.

| Location | First turn · chance | Eligible owner | Required recent event |
| --- | --- | --- | --- |
| 41. A Pilgrims’ Encampment | 8 · 10% | Empire, Bretonnia, Kislev | Louen, the Fay Enchantress, Repanse, the Green Knight or an army containing Grail Knights ended a turn here. |
| 42. An Abandoned Plague Cauldron | 5 · 15% | Any | A Nurgle plague ended here. |
| 43. A Greenskin Fightin’ Pit | 5 · 12% | Any except Greenskins | The owner captured the settlement from Greenskins. |
| 44. A Burnt-out Witch Hunter’s Residence | 10 · 15% | Empire, Bretonnia, Kislev | A Hero was assassinated here. No corruption minimum. |
| 45. A Skaven Burrow Collapse | 5 · 15% | Any except Skaven | A Skaven Under-City was destroyed here. |
| 46. A Refugee Quarter | 5 · 12% | Empire, Bretonnia, Kislev, Grand Cathay, Dwarfs, High Elves, Wood Elves, Lizardmen | At least two distinct settlements across land borders were razed. Both are still ruins. |
| 47. A Deserted Chaos Warshrine | 15 · 12% | Any | A Chaos army fielding a Warshrine lost a battle here. |

- Register IDs `63732041`–`63732047` in [the definitions](preview/locations.py). Expect 47 mod discoveries alongside 40 original types on the batch 4 game build. Check the installed list again. Give replacements distinct IDs and keep them in the original slot, outside the discovery pool.
- Preserve [placement](preview/expansion.lua). Keep the initial 8% search from turn 5, then a second attempt after a miss at 12% for 1–20 unused types open to the race and turn, 8% for 21–30, 4% for 31 or more and none at zero. Respect campaign options. Choose one random eligible settlement on success. Keep the one-turn pause across reloads and the limit of one normal discovery of each type per campaign.
- Record events before discovery even when the slot is occupied. Check the previous owner before a capture or razing, the losing side including reinforcements, and the type of foreign building actually destroyed. Do not infer events missing from older saves. A qualifying event opens the search window without granting a roll. Only the Burrow also counts its qualifying destruction towards progress.
- Test the opening turn and the turn before, records aged 9 and 10 turns, wrong owners, an occupied slot and several eligible settlements. After demolition, capture or razing, end local effects and cancel unresolved choices. Check that another type can appear in the freed slot, including after reconquest.

## What to prove in Warhammer III

### 41. A Pilgrims’ Encampment

Measure the **100 gold per turn** cost, +2 Untainted and +10 relations with Bretonnian factions. Count exactly **3 Battle Pilgrims and 1 Grail Reliquae**. Test several visits and intervening turns. The pilgrims never increase and the camp has no timer.

For **A Splinter of the Lance**, test a successful settlement defence and, on another save, a later turn ending here with Grail Knights. The original visit cannot consecrate the relic. The **Grail Chapel** retains the cost, cleansing, diplomacy and fixed defenders and adds 1 Grail Knights garrison unit once. Only Bretonnian owners gain +2 Chivalry per turn.

Compare cavalry hired before and after consecration and outside the province. Only new provincial cavalry permanently gain Magical Attacks and +20 charge bonus. Inspect a trained unit in battle after it leaves the province, then reload and check it after losing the chapel.

### 42. An Abandoned Plague Cauldron

Check +8 Nurgle corruption, immunity to hostile plagues for your armies in the province and −40 growth. Nurgle owners keep the protection and gain 100 Infections per turn in place of the growth penalty. Test an actual hostile plague, including an exposed settlement, an army across the provincial border and a beneficial plague.

Open **The Last Ladle** at 50 Nurgle corruption, including on discovery. Test 49 and 50 separately.

- **Distil a cure.** Remove 50 Nurgle corruption immediately. The permanent Plague Hospital protects your armies and settlements throughout the province. End the corruption source, growth penalty, Infections and extra chance of a daemon return.
- **Cultivate the strain.** Retain the Cauldron and its increased risk. Enemy armies in the province suffer 10% disease attrition per turn, subject to normal immunity. Nurgle receives **200 Infections per turn in total**.

Check the installed `wh_horde_reemergence.lua` and [province selection rule](LOCATIONS.md#the-cauldron-and-returning-daemons). Give the active Cauldron province **three entries†** in the normal Nurgle return draw if it qualifies at 75 Nurgle or 100 Chaos Undivided corruption. Other eligible provinces get one each. Keep the global roll, cooldown, dead faction requirements, capital target and other gods’ draws unchanged.

Test both thresholds separately and together. Ten eligible provinces should give this one 3 of 12 entries, falling to 1 of 10 after removal if still eligible. Inspect the actual candidates, then stage an eligible dead Nurgle faction and follow the game’s return process to the resulting army. Record any forced roll separately from the observed spawn.

### 43. A Greenskin Fightin’ Pit

Check −6 Control, −20 growth†, 2 Black Orcs in the garrison and no gold income. Melee infantry recruited locally in the province get +2 ranks†. Show 0/3, 1/3 and 2/3, including a warning before the player recruits the next champion.

For **Who’s Next?**, hire six eligible units across two armies. In completion order, the third and sixth receive **+5 ranks in total†** from the pit and permanent Frenzy. Reset after each champion. Test simultaneous completions, cancellation, a reload at 2/3, rank limits and other rank bonuses. Global recruitment, instant hires, transfers, garrisons and other unit classes leave the counter alone.

Only the first champion gives one **Krimson Killerz** recruitment slot. Hire the regiment through the campaign interface. Check the champion’s Frenzy in battle and retain both champions’ training and the single earned slot after the pit closes.

### 44. A Burnt-out Witch Hunter’s Residence

Record the highest local corruption on discovery. Choose randomly among joint leaders, or among all seven types at zero. Save the result once. Add 5 of that type per turn even if the balance changes. In the province reduce enemy Hero action success by 30 percentage points and apply **−1 Stealth to all armies**, including the owner’s. Check both sides of the border and ensure nothing is revealed.

For **The Last Three Names**, the first unembedded Hero of yours to end a turn here gains 4,000 XP once. Test zero corruption, an embedded Hero, two investigators arriving together and reloading before choosing. Both answers stop the +5 corruption.

- **Rebuild the chapter house.** Remove 50 of the recorded corruption now and 8 per turn thereafter. Keep both provincial penalties. Grant one Empire Witch Hunter and +1 capacity while the building stands. Test a non-Empire owner. Each owner turn wound the nearest unembedded enemy Hero in the province for five turns†. Check a turn with no eligible target.
- **Follow the suspects.** Close the site and end both penalties. Wound up to three nearest enemy Heroes in your territory for five turns. The investigator permanently gains +30 percentage points of action success and −50% action costs. On each successful hostile action remove 30 of the dominant corruption in the target region and destroy one enemy Chaos cult there if present. Test success, failure, a clean region and multiple foreign buildings. Preserve Under-Cities, coves and Unusual Locations.

### 45. A Skaven Burrow Collapse

Check +40% movement for your armies starting here, −40 percentage points of ambush defence for your armies here and +5 Skaven corruption per turn. **Scratching at the Bricks** immediately adds **30 Skaven corruption† at the Burrow** for the discovery’s original destruction, once. Reveal the nearest hidden Under-City in your lands. Repeat both effects for each subsequent Under-City destroyed anywhere in your territory, even in another province. The increase applies with nothing left to reveal.

Test 69 and 70 corruption before the immediate increase, a later rise from 95 to 100 and two collapses in one turn. A sighting, a destroyed cult or a duplicate removal notification gives no progress. At 100, spawn one hostile Master Assassin with 6 Gutter Runners and 2 Death Runners. Close the passage and end its modifiers. Follow that force independently through a reload and slot reuse.

If your faction destroys the expedition, its winning Lord permanently gains Stalk and Vanguard Deployment. Verify both in a manual battle. Test an unrelated Skaven defeat, a retreat and a third-party kill without awarding the trait.

### 46. A Refugee Quarter

Check **−150 gold per turn† and +80 growth**. Record all qualifying neighbouring ruins and their last owners at discovery. The most recently razed settlement determines the community. Break ties by distance and then lowest campaign ID. Use the host’s community for an unknown or unlisted origin. Dark Elves may supply refugees but cannot discover this location. Test one ruin, two separated by water, two valid neighbours, a resettled neighbour and a change of ownership after discovery.

Open **A Street of Their Own** when the host settlement upgrades or any recorded ruin is resettled. At maximum settlement tier offer the choice immediately. Show the fixed community, named regiment, defenders and benefit before the decision. End the housing cost either way.

- **Raise a relief company.** Grant +2 provincial population surplus up to the cap and one permanent recruitment slot for the listed Regiment of Renown (RoR). Clear the location. Test near and at the surplus cap.
- **Give them a charter.** Retain +80 growth. Add the two listed garrison units and grant the provincial benefit to the host while it holds the site. Check the result in another province and after site loss. Units already trained retain permanent upgrades.

Play both choices from the same starting save for each [community](LOCATIONS.md#refugee-quarter-rewards). Verify the hireable regiment on one branch and both the defenders and the measured benefit on the other.

| Origin | Relief company · +1 slot | Charter defenders | What to measure in the province |
| --- | --- | --- | --- |
| Empire | Sigmar’s Sons | 2 Handgunners | +2 local recruitment slots and +3 infantry recruit ranks. |
| Bretonnia | Beastslayers of Bastonne | 2 Knights of the Realm | −30% cavalry upkeep and +3 cavalry recruit ranks. |
| Kislev | The Watchmen in the Night | 2 Armoured Kossars | Immunity to snow attrition and +15 percentage points of casualty replenishment. |
| Grand Cathay | Bandits of the Silver Road | 2 Jade Warriors | Production of 8 Medicinal Plants, 8 Spices and 8 Dyes per turn, including without a trade partner. |
| Dwarfs | The Grumbling Guard | 2 Longbeards | −40% construction cost and −1 construction turn, with a minimum of one turn. |
| High Elves | The Storm Riders | 2 Lothern Sea Guard | +30 Winds of Magic reserve capacity for armies and +5 spellcaster recruit ranks. |
| Dark Elves | The Bolt-fiends | 2 Darkshards | New missile infantry permanently gain Poison Attacks. |
| Wood Elves | Winterheart Guard | 2 Eternal Guard | New missile infantry permanently gain Stalk and Vanguard Deployment. |
| Lizardmen | Cohort of Sotek | 2 Red Crested Skinks | +8 Untainted and army immunity to mountain and swamp attrition. |

### 47. A Deserted Chaos Warshrine

Check +8 Chaos Undivided corruption and 10% attrition per turn for enemy armies in the region. Show progress from 0 to 3 Favours. Each enemy army your faction destroys anywhere after discovery earns one Favour. Test a distant victory, multiple armies destroyed in one battle, a surviving defeated army, another faction’s kill and duplicate battle callbacks. Cap the count at three. The battle that qualified the region earns nothing.

At three Favours the first Lord of yours to end a turn here hears **It Knows Your Name**. Save the identity of that Lord. Check an earlier visit, another Lord arriving while the decision is pending and reloading after either answer.

- **Shatter it.** Clear the site, remove 50 Chaos Undivided corruption immediately and end the attrition. The Lord permanently grants their current army Magical Attacks and +15% spell resistance.
- **Answer it.** The Lord permanently gains +30% weapon strength, Regeneration and Rampage. The Consecrated Warshrine retains the enemy attrition, adds one Chaos Warshrine to the garrison and gives **+20 Chaos Undivided corruption per turn in total and +10 relations with Chaos-aligned factions**. End offerings. Resolve the installed faction set `chaos_invasion_chaos_alligned_all`. Check included factions and exclusions such as Skaven and Chaos Dwarfs.

Inspect both rewards in manual combat. Change command and check which army benefits. Losing the shrine removes its diplomacy, attrition, garrison and corruption. The Lord keeps the blessing or curse.

## Implementation and presentation

- Extend [site records](preview/sites.lua), [campaign listeners](preview/campaign.lua), [turn and battle rules](preview/turns.lua), [army effects](preview/armies.lua) and [choices](preview/choices.lua). Preserve the first 40 keys, variants, spent types, counters, active hunts, earned rights and pending choices. Save event histories, original owners, random selections, champion progress, Favours and character and force identities. Recheck ownership and targets when resolving a choice. Recover from failed spawns or replacements without duplicating a payment, wound, army, roll or reward.
- Extend [recruitment](preview/recruitment.py) and the [existing regiment logic](preview/batch4.lua). Each of the ten named rewards unlocks one campaign-long recruitment place or adds one if already available. Keep the normal cost, upkeep, requirements and recovery. Never grant a free field unit. Check actual recruitment cards and hire each regiment. Exercise existing and foreign access, full armies, losses, disbandment, rehiring, transfers, site closure and reloads. Verify garrison troops consume no slots.
- Create seven original Warhammer campaign paintings at 380 × 214 and seven matching building icons at 74 × 74. Follow [batch 4](art/batch-04/index.html) for the masters, prompts, overview and offline gallery in `art/batch-05/`. Pack the artwork and deliver `dist-preview/Unusual Locations Uncapped - Art 41-47.zip`. Write English [discovery messages, incidents, choices](preview/events.py) and tooltips. Show progress, recurring costs, risks and lasting consequences before the relevant action. Inspect each painting, icon and decision in its normal game panel.
- Update the [builder](preview/build_preview.py) and [checker](preview/check_preview.py) for the seven discoveries, replacement buildings, ten regiments, traits, training, diplomacy, scripts, art and text. Check keys and scopes against the installed game. Keep batch 4 assertions limited to its own IDs. Document any engine limitation and measured behaviour before proposing a change to the design.

## Testing and delivery

1. Extend [placement tests](tests/campaign.lua) and [story tests](tests/stories.lua) with positive and negative cases for every location, every choice and all nine origins. Recheck locations 1–40 and the original settlement reuse fix. Test the search boundaries at 0, 1, 20, 21, 30 and 31 unused types. Repeat the [Marienburg comparison](preview/README.md#how-often-they-appear) and report any change before adjusting rates.

   ```sh
   python -B preview/build_preview.py
   python -B preview/check_preview.py
   python -B tests/check.py
   ```

2. Start a fresh isolated single-player Immortal Empires campaign. Upgrade copies of twenty-, thirty- and forty-location saves with active sites and unfinished events. Inspect the saved state before and after upgrading. Use separate saves to replay branches. Check that saving and reloading before a trigger, during a decision and after claiming a reward cannot change or repeat it.
3. Exercise all seven discovery checks in game. Stage rare conditions on test saves, then let the actual campaign events and player actions advance the stories. Observe an unforced turn-start discovery in the enlarged pool. Play the 24 outcomes and all three automatic stories. Include manual and autoresolved battles. Repeat relevant checks with Ambush Uncapped, Corruption Uncapped and Public Order Uncapped together.
4. Record the game version, faction, region, turn, setup, expected and observed values, screenshots, log extracts and reload results by location in `preview/evidence/batch-05/README.md`. Give each Refugee Quarter origin a result for both choices. Distinguish ordinary play, staged conditions, forced rolls and simulated callbacks. A granted pool count alone cannot establish that the unit can be hired. Mark unobserved effects unverified, fix defects and retest.
5. Rebuild twice and compare bytes. Check the art archive and the archived packs. Remove test controls, forced rolls and diagnostic scripts from delivery. Start a new campaign with only the final pack enabled and confirm a clean load, save and reload. Update the [preview guide](preview/README.md) and [catalogue](LOCATIONS.md) with verified behaviour. Report the pack path, SHA-256, test results, remaining gaps and compatibility limits.
