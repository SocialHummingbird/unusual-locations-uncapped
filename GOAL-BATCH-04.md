# Unusual Locations Uncapped · Batch 4

[Implementation and campaign results](preview/evidence/batch-04/README.md) · [Local preview](dist-preview/batch-04/uncapped_unusual_locations.pack) · [Location designs](LOCATIONS.md#all-47-locations) · [Batch 3 campaign evidence](preview/evidence/batch-03/README.md)

Extend the single-player Immortal Empires preview from 30 to **40 discoverable Unusual Locations**. Implement locations 31–40, from The Thirteenth Bell to A Deserted Slave Market, and test each in Warhammer III. A player should be able to see what is happening, understand the stakes before a decision and use the rewards in the campaign and in battle.

Play **all 14 choices across six dilemmas** through the game UI. Locations 32, 33, 34, 36 and 40 each have two choices and 37 has four. Locations 31, 35, 38 and 39 progress automatically. Test both ownership branches where applicable.

Deliver the local pack at `dist-preview/uncapped_unusual_locations.pack`, reproducible source, artwork, checks and campaign evidence. Before rebuilding, archive the thirty-location pack and verify it against the [batch 3 checksums](preview/evidence/batch-03/SHA256SUMS). Preserve the [private twenty-location release](workshop/uncapped_unusual_locations.json), its copy in `dist-preview/r1/` and the standalone settlement fix in `dist/`. Keep the Workshop unchanged. Locations 41–47 remain proposals.

## Discovery and existing saves

Use the [catalogue](LOCATIONS.md) for the full rules. The chances below are per type when checked. All first turns are inclusive. **Recent** covers this turn and the preceding nine. **†** marks proposed values to assess during play.

| Location | First turn · chance | Required owner and settlement |
| --- | --- | --- |
| 31. The Thirteenth Bell | 13 · 5% | Empire, Bretonnia, Kislev, Grand Cathay or Dwarfs. Provincial capital with at least 10 Skaven corruption. |
| 32. The Prophet of Doom | 5 · 8% | Empire, Bretonnia or Kislev. Control below −25 or a recent sack here. |
| 33. A Wyvern’s Nest | 15 · 5% | Any owner. Mountain climate or the Badlands. |
| 34. A Stranded Steam Tank | 25 · 15% | Any owner. An Empire army recently fought here with a Steam Tank. |
| 35. The Frozen Mammoth | 20 · 4% | Any owner. Frozen climate. |
| 36. A Doom Diver Proving Ground | 10 · 8% | Minor settlement. Greenskin owner or a Greenskin settlement across a land border. |
| 37. The Relic of Saint Someone | 8 · 5% | Empire, Bretonnia or Kislev. A religious building here. |
| 38. A Field of the Restless Dead | 10 · 10% | Any owner. A recent battle here with at least 30 units and at least 50% casualties across both sides combined. |
| 39. A Shrine to the Great Maw | 5 · 10% | Any owner. An Ogre Kingdoms army recently ended a turn here. |
| 40. A Deserted Slave Market | 5 · 15% | Any owner except Dark Elves and Chaos Dwarfs. Recently captured from either race. |

- Add IDs `63732031`–`63732040` in [the definitions](preview/locations.py). Check for 40 mod discoveries alongside the 40 original types on the current build. Give replacements separate IDs, keep them out of the search and retain the original slot. Preserve the first 30 keys, variants, spent types, counters, queued choices, recruitment rights and active hunts.
- Keep [placement](preview/expansion.lua) at one normal discovery per type per campaign, one roll per eligible type per search and a random qualifying settlement on success. Check ownership and vacant slots. Pause the turn after a discovery, even across reloads. A freed slot can draw another type. Demolition and qualifying events give no extra roll.
- From turn 5 keep the 8% search. If it places nothing, try again at 12% for 1–20 unused types open to the race and turn, 8% for 21–30 and 4% for 31 or more. Skip the second search at zero. Check every boundary and the campaign toggles.
- Record sacks, battle participants, casualties, visits and captures before discovery. Include reinforcements and test histories aged 9 and 10 turns. Use only recorded history when upgrading saves. Count subsequent actions from discovery onwards. Test the turn before each site opens, excluded owners, wrong terrain, buildings, divided provinces and neighbours across water.

## What to prove in Warhammer III

### 31. The Thirteenth Bell

Start at zero tolls. Pay 13 gold per point of provincial Skaven corruption each turn and grant your armies in the province +13 Winds of Magic reserve capacity. Display corruption, tolls and the live demolition cost of **1,300 + 50 × corruption + 500 × tolls** gold†. Check the amount actually charged after corruption rises and falls. Warn the player at ten tolls, before the next turn can cost them the capital.

1. At the start of each owner turn, give provincial Skaven corruption a two-thirds chance to rise by 13 and a one-third chance to fall by 13†. Clamp to 0–100. Reaching zero closes the site safely.
2. Make up to three sequential rolls†. Each uses the current corruption as its percentage chance. Each of tolls 1–12 immediately adds **5 provincial Skaven corruption†** before the next roll. Falling corruption leaves the count intact.
3. **Toll 13 requires 12 previous tolls and 100 corruption at the moment of the roll.** At 12 and 99 the bell waits. At 10 and 90 after the random change, two successes can bring it to 12 and 100. Only a remaining roll can then take the capital. Test reaching 100 on the last roll, a subsequent fall, and 100 with fewer than 12 tolls.
4. On toll 13 destroy the site, absorb any Under-City and transfer the settlement once to hostile AI Skaven. Check the Grey Seer (Ruin), 6 Stormvermin (Halberds), 4 Clanrats and 2 Plagueclaw Catapults. Test with and without an Under-City. Reconquest gives no foundry or second bell.

### 32. The Prophet of Doom

Check 4 Flagellants above −25 Control, 6 at −25 to −49 and 8 at −50 or worse. Verify Unbreakable for the whole garrison below zero, −25% regional building income and +25 Control per successful defence. At **100 Control and zero of every corruption**, offer safe departure or a real attack. Test 99 Control and one remaining point of corruption separately. Show the threat of razing and the invading army before the choice. Check the rank 30 Chaos Lord, 6 Chosen, 4 Chaos Warriors (Halberds), 4 Chaos Knights, 2 Chaos Spawn, 2 Hellcannons and 1 Dragon Ogre Shaggoth†. The congregation stays for the defence. Check that the army actually attacks and tries to raze the town.

Destroy that force while holding the town to replace the congregation with a **Shrine to Order**. End collections. Check +5 Control, +5 Untainted, +5% provincial building income, 5 each of Wine, Iron, Marble and Medicinal Plants†, 4 Flagellants and 1 Warrior Priest of Sigmar. Give **+10 relations with every faction in `FavouredCorruptionNone`**. Check a qualifying faction with corrupted territory, a Greenskin faction and an excluded corruption-favouring faction. Verify loss of the town forfeits the shrine.

### 33. A Wyvern’s Nest

Hatch one egg per victory by your faction in this province or a land-adjacent province. Count a reinforced battle once. The first two hatchlings each add 1 ordinary Feral Wyvern, 3 Exotic Animals, −15 growth and −3 Control. **The third hatch opens the dilemma.** Both outcomes keep 2 ordinary Feral Wyverns in the garrison, 6 Exotic Animals, −30 growth and −6 Control.

- **Keep the eyrie.** Flying units recruited in the province permanently gain +20% speed and +25 charge bonus.
- **Give the Orcs their pick.** Unlock one custom Feral Wyvern Regiment of Renown (RoR) or add one slot. Use the installed Feral Wyvern (`wh2_dlc15_grn_mon_wyvern_waaagh_0`) as the basis for a distinct named regiment. Verify its recruitment card, cost, upkeep and battle unit. Apply the same limit to Greenskins.

Check no reward before hatch three, no third defender, no free field units and no second choice on later victories. Test each outcome without the other’s reward.

### 34. A Stranded Steam Tank

Check 3 Steam Cannon bombardments on defence, −30% regional building income and −40% movement for enemies starting here. End a turn here with an army of yours containing at least two cavalry or chariot units in any combination. One is insufficient. Both answers spare the teams and reopen the road. Towing clears the site and grants one slot for **The Emperor’s Wrath** for the campaign. Count existing Empire State Troops access. The permanent blockhouse keeps the bombardments and movement penalty, adds 1 garrison Steam Tank and gives defending missile units +50% ammunition.

### 35. The Frozen Mammoth

Measure **200 gold per turn and production of 4 Furs, 2 Tusks and 2 Salt†** while the cutters work. Check treasury receipts separately from exports, including a faction without a trade partner. Your armies in the province ignore snow attrition. The first subsequent battle in the region with artillery on either side cracks the ice, even on defeat. Stop the gold and all three goods. The permanent Mammoth Graveyard retains snow protection, adds 1 ordinary War Mammoth to the garrison and grants permanent immunity to psychology to new provincial recruits. Only Norsca gains one extra **Soulcrusher** slot.

### 36. A Doom Diver Proving Ground

Check at least 2% attrition per turn† for every field army in the province, including immune, friendly and hostile armies. Check −20 growth, +20 relations with Greenskins and 2 uses of Doom Diver Strike per battle for your armies in the province, or 3 for Greenskin owners. Only trigger **Artillery War** when your army ends a turn garrisoned in this settlement with artillery. Bombarding the site clears it and spares the guns.

Accepting the **Long Range Waaagh!** doubles attrition to 4%† through immunity, raises relations to +30 total and retains the growth penalty and strikes. Apply −10 Control and **−5% provincial building income**. Add a Doom Diver Catapult, Goblin Rock Lobber, Helstorm Rocket Battery and Organ Gun to the garrison.

**Only the Waaagh! applies the income penalty and trains artillery.** Artillery you recruit in the province during this phase permanently gains **+5% range, +10% direct missile damage, +30% splash damage, +10% ammunition and −30% accuracy**. Compare matched batteries trained before and after the decision and outside the province. Check the following in manual battles.

- Measure direct and explosive damage separately, including armour-piercing damage. Keep the blast radius unchanged. Solid shot stays solid. Compare ammunition, range and dispersion over repeated volleys and check the percentage change in accuracy.
- Test a non-artillery unit and the Dwarfen Engineers’ Workshop in the same province. Each source of range applies once. Losing the Waaagh! restores income and ends training. Trained batteries keep every modifier, including poor aim.

### 37. The Relic of Saint Someone

Check 200 gold per turn and +5 Control. Open **Whose Saint Is It Anyway?** on the first entry by an AI Empire, Bretonnian or Kislevite army, friendly or hostile. A human visitor or a different race does nothing. Test all four dedications regardless of the visitor. Each keeps the gold and Control and adds one garrison unit and +5 relations with the named faction.

| Dedication | Defender | Faction |
| --- | --- | --- |
| Sigmar | Reiksguard | Reikland |
| The Lady of the Lake | Grail Knights | Couronne |
| Ulric | Knights of the White Wolf | Middenland |
| Ursun | War Bear Riders | The Ice Court |

Later visits cannot change the dedication. Remove the last religious building and check that the relic and all its benefits end.

### 38. A Field of the Restless Dead

Test 29 and 30 units and casualties just below and at 50%. Check +10 Vampiric corruption and one more Grave Guard on each of the first four owner turns after discovery† without further fighting. On the fifth turn† stop the corruption. Vampire Counts keep the four guards in a permanent graveyard, gain a Necromancer Hero and unlock one slot for **The Claw of Nagash**.

Other owners lose the guards to a hostile Master Necromancer with those 4 Grave Guard, 8 Zombies and 2 Black Knights. Free the site and track that army through reload and settlement reuse. If your faction destroys it, remove 60 Vampiric corruption immediately in the original region. A third-party kill pays nothing. Leave Raise Dead unchanged.

The winning Lord permanently gains **Flaming Attacks and +15 melee attack against every opponent**. Only **+10 leadership for the Lord’s army** depends on fighting an Undead faction. Check the game’s `fighting_culture_undead` group against Vampire Counts, Vampire Coast, Tomb Kings and Undead Legions. Compare a living enemy with an Undead unit, another army of yours and a change of command. The bonus follows the Lord.

### 39. A Shrine to the Great Maw

Check −40 growth, +50% provincial post-battle loot, 2 Ironguts and 15 Meat for each Ogre army starting in the region. Fill one place per owner turn, plus one for any owned farm or pasture and one for any of your armies starting in the province†. Test 1–3 places per turn without battles. Multiple farms or armies never multiply a bonus.

At 3 places add 1 garrison Stonehorn. At 6 grant one slot for **The Snowhorn of Mourn**. At 12 grant your armies 1 free cast of The Maw per battle in the province†. At every feast immediately restore 10 percentage points of strength to surviving units in all your armies in the province. Spend 12 places and carry the surplus. Verify skipped thresholds, a second feast, no resurrection and no repeat milestone grants.

### 40. A Deserted Slave Market

Check +10% factionwide trade income, +60 growth, 3 Free Company Militia and −20% regional building income. Win against Dark Elves or Chaos Dwarfs anywhere after discovery, including against a different faction from the previous owner. If both races are extinct or the victory had no Lord, trigger the choice when the next Lord of yours ends a turn here. Test each route.

Both choices end the search cost and trade bonus. The permanent Freedmen’s Quarter keeps the growth and militia and adds +30% regional building income and +8 Control. Arming the rescuers clears the site and grants **three Stirland’s Revenge slots**. The victorious or visiting Lord recovers 30% of maximum movement after their first victory on each of your turns for the rest of the campaign. Verify the movement cap, a second victory and the next turn.

## Implementation and presentation

- Extend [site records](preview/sites.lua), [campaign listeners](preview/campaign.lua), [turns](preview/turns.lua), [army effects](preview/armies.lua) and [choices](preview/choices.lua). Save the owner, phases, rolls, counters, battle IDs, pending decisions, hostile forces and grants. Recheck ownership on resolution. A failed spawn or replacement must remain recoverable. Duplicate events and reloads must never repeat a grant, roll, payment, transfer or army.
- Extend [recruitment](preview/recruitment.py) and [mustering](preview/muster.lua). An earned RoR slot unlocks recruitment or adds to existing capacity for the campaign. Use normal hiring, upkeep and recovery rules. Test native and foreign rosters, existing access, full armies, transfer, loss, disbandment, replacement and site closure. Garrison units consume no slots. Check permanent training on newly recruited units after moving away and reloading.
- Create ten original campaign paintings (380 × 214) and matching building icons (74 × 74) with masters, overview and offline gallery in `art/batch-04/`, following [batch 3](art/batch-03/index.html). Add English discovery text, tooltips, incidents and choices in [the event text](preview/events.py). Show live tolls, price, hatches, Grave Guard, feast progress, dangers and lasting costs. Inspect each painting, icon and choice in game.
- Update [the builder](preview/build_preview.py) and [pack checker](preview/check_preview.py) for the new art, discovery IDs, outcome buildings, regiment, abilities, effects, strings and scripts. Validate against the installed game data. Record any engine limitation and the actual measured effect before changing a design.

## Testing and evidence

1. Extend [placement tests](tests/campaign.lua) and [story tests](tests/stories.lua) with positive and negative cases for every site. Recheck locations 1–30 and vanilla settlement reuse. Repeat the [Marienburg comparison](preview/README.md#how-often-they-appear) and report changes in search bands and expected waits before tuning.

   ```sh
   python -B preview/build_preview.py
   python -B preview/check_preview.py
   python -B tests/check.py
   ```

2. Start a fresh isolated Immortal Empires campaign with one copy of the mod. Upgrade copies of twenty- and thirty-location saves with active sites and unfinished events. Exercise all ten real selectors, observe an unforced turn-start discovery and play all 14 choices from separate saves. Save and reload either side of triggers and rewards.
3. Play manual and autoresolved battles. Inspect actual hostile rosters, targets, attacks, losses, unrelated victories and third-party kills. Test demolition, capture, razing, reconquest and reuse. Repeat relevant checks with Ambush Uncapped, Corruption Uncapped and Public Order Uncapped together.
4. Record game build, faction, region, turns, setup, expected and observed values, reload results, screenshots and logs per location in `preview/evidence/batch-04/README.md`. Distinguish ordinary play, staged conditions, forced rolls and simulated callbacks. Mark unobserved outcomes unverified. Fix and retest failures.
5. Rebuild twice and compare bytes. Exclude test scripts and forced rolls. Run a final campaign smoke test with the delivery pack alone. Update the [preview guide](preview/README.md) and catalogue with observed behaviour. Report the pack path, SHA-256, checks, remaining defects and compatibility limits. Recheck the archived builds and standalone fix.
