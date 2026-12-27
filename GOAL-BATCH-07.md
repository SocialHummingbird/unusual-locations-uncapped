# Unusual Locations Uncapped · Batch 7 · Draft goal

[Previous goal](GOAL-BATCH-06.md) · [r2.5 campaign evidence](preview/evidence/batch-06/README.md) · [Discovery comparison](preview/evidence/batch-06/odds.md) · [Campaign guide](preview/README.md) · [Catalogue](LOCATIONS.md)

## Goal

Implement and playtest **ten worldwide Unusual Locations, one unique Legendary Hero and four unique Regiments of Renown** in single-player Immortal Empires. Extend the r2.5 pack from 60 to **70 discoverable locations**. Keep the Unslain Goat and all four regiments in **Unusual Locations Uncapped**. The player should need just this mod.

Play both sides of the Goat’s promotion, take the Hero through all five specialisations on separate saves, and recruit and fight with all four regiments. Prove the automatic events in the campaign as well as the dilemmas. Keep the player’s saves, launcher settings, original settlement fix and published r2.5 release intact.

Deliver a local, reproducible preview, original art, updated guide and evidence from Warhammer III. Leave Steam, GitHub and the collection unchanged. Other regiment conversions and locations 71–80 are outside this batch.

**Draft convention.** A dagger (†) marks a proposed ruling or playtest value where the discussion left room for interpretation. Record any adjustments and their impact. The tests below describe work to do.

[Discovery table](#discovery-and-scope) · [Location designs](#what-to-build-and-prove-for-each-site) · [Goat and skills](#the-unslain-goat) · [Four regiments](#four-regiments-of-renown-in-the-same-pack) · [Gallery screenshots](#workshop-gallery-screenshots) · [In-game checklist](#playthrough-checklist)

## Prove the difficult mechanics first

Use disposable campaigns and small test builds made from the installed game version. Record a working example or the precise failure for each of these before investing in the related variants and art. Continue independent work if a particular feature is blocked.

| Question | What would demonstrate it in game |
| --- | --- |
| Can Mork flatten the town without losing the shrine? | Start with a developed settlement. Remove its other buildings, take the main slot to tier zero and prove that the owner can see the shrine, defend it and rebuild. Check another race with a different settlement chain. |
| Can we count completed salvages? | Trace the inventory selection and completed removal of each selected magical item, including duplicates and a Dwarf Oathgold payout. The installed UI passes a selected list to `SalvageAncillaries`. `AncillariesFused` reports a different action. A button click, a change in treasury or a missing item alone cannot establish a salvage. |
| Can the glass reproduce an army and pursue a Book? | Show the three current defenders, a persistent nineteen-unit reserve, a recognisable duplicate commander, a legal spawn and actual pursuit of a Book held by a force and one held in a settlement. Check the installed Books of Nagash ownership and transfer scripts. |
| Can the Goat live in any roster? | Show a four-legged goat with a fitted helmet moving, attacking, turning and falling in battle. Show the Hero joining a foreign faction, spending skill points, embedding, being wounded and returning. Verify the army bonuses, mass and collision behaviour. |
| Can the storm outlive the building? | Force the province through the game’s Tempestuous and Storm of Magic levels, remove the original site, change owner and reload. Try lowering the Winds during the storm and after it. |

If a required behaviour proves unreliable, keep it explicitly **unverified** or **blocked**. Describe the closest working behaviour and its gameplay cost. In particular, 65 depends on deliberate salvage. Leave it unresolved if that action cannot be identified safely. Never quietly replace it with fusion, random item loss or automatic consumption.

## Discovery and scope

Give each type one normal discovery per campaign. Every race can find each location from the turn listed below in any settled region the active human player owns with a free Unusual Location slot. No restriction by continent, climate, corruption, race, port, building, settlement tier or campaign history. The last column applies **after** discovery.

| No. | Discovery | From turn | Chance when checked | What to watch for |
| --- | --- | ---: | ---: | --- |
| 61 | Gork’s Footprint | 10 | 4% | One roll each owner turn. Gork 3%, Mork 1%. |
| 62 | A Pocket of Stolen Time | 15 | 3% | Two random states. A friendly spellcaster enters the province. |
| 63 | Da Great Snotling Derby | 5 | 4% | Race every five turns. Decide after the third. |
| 64 | The Black Glass of Ulgu | 20 | 3% | Ten copies, nineteen more, then a visiting Lord. |
| 65 | The Insatiable Strongbox | 10 | 3% | Five, ten and fifteen confirmed magical item salvages. |
| 66 | The Cairn of Lost Colours | 10 | 4% | Each field army defeat adds a standard, up to five. |
| 67 | The Wandering Ogre Sawbones | 15 | 4% | 50% chance per eligible character recovery. |
| 68 | The Altar of the Unslain Goat | 8 | 4% | The first Lord takes the Goat. Six victories earn a decision. |
| 69 | The Ribcage of Something Enormous | 5 | 3% | A friendly Lord enters the settlement. |
| 70 | A Tempest in Chains | 25 | 3% | Tempestuous Winds break the chains. The storm lasts ten turns. |

- Reserve IDs `63732061`–`63732070` in [the catalogue definitions](preview/locations.py). Keep transformations, counters, named units and variant garrisons out of the discovery pool. Check the installed vanilla count. With 40 original types the full list should have 110 entries.
- Keep [r2.5’s shared searches](preview/expansion.lua), existing options, occupancy checks and the pause on the turn after a discovery. Roll once per eligible type reached, then choose a qualifying settlement at random. A demolished site frees its slot for another type. Save and reload must preserve both rules.
- Retain the 8% initial attempt and the extra attempt from turn 5 after a miss. The second chance is 12% for 1–20 unused types open by race and turn, 8% for 21–30, 4% for 31 or more and zero for none. Test both sides of each boundary, plus a depleted pool with only batch 7 remaining.
- Repeat the [r2.5 comparison](preview/evidence/batch-06/odds.md) with all options enabled and all types unused. Expect **+2, +3, +6, +8, +9 and +10** candidates on turns **5, 8, 10, 15, 20 and 25** respectively. Compare the four Marienburg owners and the turn-40 cases in Zanbaijin, Skavenblight, Yuatek, Zharr-Naggrund and Altdorf. Measure total chance, average wait and the share going to older types. Report the effect on variety separately from frequency.

Unless specified, Control and growth apply throughout the province, income and corruption in the region, and diplomacy factionwide. A friendly visitor means one of the owner’s characters. Recurring checks begin on the owner’s next turn. A permanent unit improvement follows its regiment. An ongoing building effect ends when the building goes. Explicit exceptions below include earned characters, traits, regiments, the released mirror army and the permanent change to the Winds.

## What to build and prove for each site

### 61. Gork’s Footprint

Start with −30 growth, +15 relations with Greenskins and one free use of **Foot of Gork** per battle for the owner’s armies in the province. Make one mutually exclusive roll per owner turn. Both interventions end the rolls.

- **96%**. Nothing happens.
- **3% · Gork’s Footprints**. Deal 50% building damage in the settlement and remove 25% strength from all armies in the region. Remove the growth penalty, keep +15 relations and grant three uses of Foot of Gork in total.
- **1% · Shrine to the Footsie WAAAGH!**. Mork intervenes. The gods destroy every other building and leave the settlement’s main building at **tier-zero ruin**. Replace the footprint with the shrine. Remove the growth penalty, grant three uses, raise relations to **+30 total** and add **3 Savage Orcs** to the garrison. † Apply the 25% army hit once on this branch as well.

Force each result separately. Check the actual building slots, settlement ownership, rebuild path, garrison and spell charges. Measure friendly, allied and hostile armies inside and outside the region. Reload immediately after each intervention. Verify that the scrap cannot recur or destroy a different site in the province.

### 62. A Pocket of Stolen Time

Draw one state on discovery and again each owner turn with equal probability. The same result can recur. Replace the old effects in full.

| Provincial effect unless indicated | Accelerated Time | Reversed Time |
| --- | --- | --- |
| Construction time | −50% | +50% |
| Growth | +100 | −50 |
| Experience for units stationed in the region | +200 per turn | None |
| Casualty replenishment | −20 percentage points | +30 percentage points |
| Wound recovery, owner’s faction | None | −2 turns |

When an owned spellcasting Hero travelling alone or an army containing a spellcaster enters the province, time collapses. Choose the highest-ranked qualifying caster among the arrivals, favouring a casting Lord on a tie. † Break any remaining tie by persistent character identity. Give **Outside of Time** permanently, with **one free Dance of Despair**, the Lore of Shadows Cataclysm spell, per battle for that character’s army. Wound the caster, clear the location and return the caster with **Critically Wounded**, the third level of the existing wound trait. Let that wound trait recover normally.

Test a non-caster Lord with an embedded caster, a solo Hero, several casters, an equal-rank tie and a non-immortal character. Do not kill the chosen caster. Test a visitor already present at discovery, a move within the province and a genuine entry. Confirm exactly one reward, no surviving time effects, normal wound recovery and the spell in two consecutive battles after recovery.

### 63. Da Great Snotling Derby

Start with −5 Control, −10% building income, **3 Snotling Pump Wagons** and permanent +20% speed and +25% charge bonus for cavalry and chariots recruited in the province. At turns +5, +10 and +15, damage a random local building by 25%. The third race triggers a dilemma.

- **Maintain the Races**. Remove the Control penalty, keep racing every five turns with the same damage and training, and unlock one **Da Last Lap Ladz**. This replaces the proposed vanilla Pump Wagon reward.
- **Establish a Proper Circuit**. End the damage. Future qualifying recruits gain **+40% speed and +50% charge bonus total**. † Keep the existing Control penalty on this branch. Both branches keep the income penalty and defenders.

Test both branches, the fourth race or its absence, a town without a damageable secondary building, previously trained troops, new cavalry, chariots, ineligible infantry, an adjacent province and transferred units. No double training or repeat dilemma.

### 64. The Black Glass of Ulgu

Grant +20% ambush success, +2 Stealth and +10 Winds reserve capacity in the province. When an owned army ends its turn in the settlement, copy its three most valuable eligible regiments into the garrison as spectral equivalents. Exclude characters and unique units. † Rank by base recruitment value with a stable tie-break. Copy fewer if fewer qualify. Show the actual reflected units in **Provides garrison**. A later visit replaces the visible three.

1. Count individual copies, up to **10/10**. If a visit crosses ten, count its excess immediately.
2. Continue refreshing the visible garrison. Preserve copies **11–29** separately in order, including duplicates, up to **19/19**. Count the copies once each. The reserve never appears as nineteen extra defenders.
3. After the reserve fills, wait for the **next** qualifying Lord to end a turn inside. The Lord who filled the reserve cannot also supply the commander on that same turn. Capture the commander’s appearance, subtype, rank and reproducible combat profile without moving the original or duplicating unique campaign items.
4. On the following turn spawn the mirror commander and those nineteen units as a hostile rebel army outside the city. Hunt the nearest valid holder of a Book of Nagash, including the player. Resolve the actual book-bearing force or settlement. † Reassess if ownership changes, wait if there is no valid holder and retry a blocked spawn. Release one army per site. Retain the normal mirror garrison afterwards.

Test 9→12, 27→29, a full reserve with no Lord, a different commander next turn, an obstructed spawn and reloads at each boundary. Inspect the resulting twenty cards, commander and spectral units in battle. Prove pursuit of both target types, including a player holder. A spawned stack standing idle does not establish pursuit. Once released it acts independently of the building.

### 65. The Insatiable Strongbox

Give +25% magical item drop chance factionwide, −3 Control and +5 Chaos Undivided corruption. Count **only magical items the owner actually salvages** after discovery. Pay one rare magical item at 5, 10 and 15. At 15 also offer the dilemma.

- **Chain It Shut**. Grant one unique magical item and clear the location.
- **Continue Feeding It**. Increase Chaos Undivided corruption to +15 total and grant a rare item every three further salvages. Keep the other effects.

Test one item, several selected at once, identical items, a batch crossing multiple thresholds and excess over 15. Preserve excess on continuing. Test cancellation, invalid selection, fusion, theft, equipping, transfer, non-magical followers, ordinary losses and reloads. None may advance the count. Check Dwarf Oathgold as well as gold. Keep the player’s normal salvage proceeds. Record the source of confirmation and show counts before and after real inventory actions.

### 66. The Cairn of Lost Colours

Give +10 Leadership in provincial defensive battles and +150 experience per turn to units garrisoned here. Each defeat of an owned field army anywhere adds one standard, capped at five. Each gives +1 local recruit rank in the province, up to **+5**. Keep one counter. No unit inheritance or dilemma.

Test a distant defeat, a lost army, a victory, a garrison-only loss, reinforcements and duplicated battle events. Count each defeated field army once. Check actual recruits at zero, one and five standards, a sixth loss, then demolition and reload.

### 67. The Wandering Ogre Sawbones

Give −2 turns wound recovery factionwide, +20 percentage points replenishment in the province, −20 growth and a garrison of **1 Maneaters and 2 Ogre Bulls**. Each Lord or Hero returning from wounds has one 50% roll. On success pick uniformly from the ten permanent modifications. Each has a 5% unconditional chance per eligible recovery. A modified character can never receive a second operation.

| Modification | Personal effects unless indicated |
| --- | --- |
| Troll Heart | Regeneration and 25% weakness to fire |
| Rhinox Bones | +30 armour and +50% mass |
| Wyvern Glands | Poison Attacks and +15% speed |
| Ogre Stomach | The accompanying army gains attrition immunity and +10% upkeep |
| Mechanical Arm | +40% armour-piercing weapon damage and −5 melee defence |
| Squig Leg | +40% speed and −10 melee defence |
| Third Lung | Perfect Vigour |
| Something Extra | +20% health, +10 weapon strength and +5 Chaos Undivided corruption in the character’s region |
| Spider Eyes | +30% campaign spotting range, +10 ambush defence and −5 Control in the character’s province |
| Dragon Skin | +30 armour, +10% missile resistance and −30% speed |

Observe an unsuccessful roll and force all ten outcomes through genuine recoveries. Test a second wound, moves across province borders, embedding, detaching, simultaneous recoveries, the caster from 62 and the Goat. Verify stacking with equivalent existing attributes. The storm at 70 must still penetrate Ogre Stomach.

### 68. The Altar of the Unslain Goat

The intended sacrifice is wearing the cult leader’s helmet. The cultists are dead. Give the region +5 Untainted and the owner’s armies in the province +10 Leadership. The first owned Lord to enter the settlement receives **The Unslain Goat**, a single transferable follower. Track victories on the Goat itself. Carry them across transfers, wounds and reloads.

| Victories | Promotion | Additional benefit for the accompanying army |
| ---: | --- | --- |
| 0 | Regimental Mascot | +5 Leadership |
| 1 | Lance Corporal | +5% campaign movement |
| 2 | Sergeant | +5 melee defence |
| 3 | Sergeant Major | Immune to Psychology |
| 4 | Lieutenant | +10% weapon strength |
| 5 | Colonel | +10% physical resistance |
| 6 | General | **An Unfortunate Matter of Seniority** |

Count victories involving the bearing army once per battle. At six, offer two answers. Consume the follower exactly once when the chosen outcome succeeds.

- **Return the Goat**. Establish the permanent Shrine of the Unslain Goat, keep both original province effects, add **1 Khorngors, 1 Pestigors, 1 Tzaangors and 1 Slaangors** to the garrison and unlock **The Witnesses** immediately.
- **Promote the Goat**. Create the faction’s one [Unslain Goat Legendary Hero](#the-unslain-goat). Unlock **The Witnesses** when it reaches rank 20. † Clear the spent altar and its province effects. Place the Hero safely outside the army if it is full. The promoted Hero and its progress survive loss of the settlement.

Test reassignment, death or wounding of the bearer, a full army, a pending sixth victory decision, failed character creation and duplicate callbacks. † If the site is lost before the decision, remove the unpromoted follower and pending effects. Preserve completed rewards.

### 69. The Ribcage of Something Enormous

Eight intact ribs contribute +250 defensive supplies, +5 defender armour and 1 Exotic Animals each. The first friendly Lord entering the settlement can leave them intact or uncover the remains of a Dragon Ogre Shaggoth.

| Effect | Undisturbed | The Bones of the Storm |
| --- | ---: | ---: |
| Defensive supplies | +2,000 | 0 |
| Armour for defenders | +40 | +40 |
| Permanent armour on new units recruited in the province | 0 | **+24, from eight ribs at +3 each** |
| Exotic Animals per turn | 8 | 10 |
| Undivided, Khorne, Nurgle, Slaanesh and Tzeentch corruption | 0 | **+5 of each** |
| Bound Chain Lightning per battle for every army in the province | 0 | 3 |
| Demolition cost † | 3,000 gold | 15,000 gold |

Resolve the choice once. No individual rib sales. Compare new recruits with existing units and recruits beyond the border. Move a trained unit away, transfer it, remove the building and verify its +24 persists. Check all five separate corruptions, both sides’ charges in a manual battle, the resource total, supply loss and demolition price.

### 70. A Tempest in Chains

While chained, all armies fighting in the province have −40% missile range and −30% flying speed. The owner’s armies get two free **Urannon’s Thunderbolt** uses per battle and +15 Winds reserve capacity.

At **Tempestuous** or higher, including an already qualifying province, automatically break the chains. End the initial effects and set **Storm of Magic** for ten turns. Inflict **5% attrition per turn on every army in the province**, including the owner, through resistance and immunity. Track each force once per turn to avoid repeated damage on entry. After the tenth turn end the attrition and enforce **Tempestuous** as the permanent minimum. Allow stronger Winds.

Save the released storm and its aftermath against the province, independently of the host building and faction. No repeat event. Test natural changes, attempts to lower the Winds, a second effect forcing stronger Winds, both sides of the border, garrisoned and immune armies, the first and tenth damage ticks and turn eleven. Reload during and after the storm. Prove the minimum survives a change of owner, demolition, razing and resettlement.

## The Unslain Goat

> The regulations are quite clear. The goat is the senior officer present.

This is a small, silent, four-legged goat in a stolen helmet with medals, ribbons and a commission. Everyone takes its rank seriously. Keep its nature unexplained, even at maximum rank. Give it its own campaign and battle identity, fitted model, animations, portrait, unit card, skill icons, abilities and English text. Check the helmet, hooves, attacks and collision shape up close. Use existing quadruped Heroes as technical references. A renamed Beastman, a placeholder animal or a follower alone would leave the Hero unfinished.

### Promotion and character record

Start at **rank 7**, with the normal earned points for that rank, innate Immortality, 50 gold upkeep, no mount and no repeat recruitment. Support any discovering faction without requiring a native Beastmen Hero slot. Verify embedding, detaching, campaign actions, equipment, experience, skill allocation, recovery and return to duty. Avoid opening a general recruitment route for the character.

The innate trait **An Unfortunate Matter of Seniority** grants the six cumulative follower bonuses to the accompanying army while embedded. Remove the old follower bonuses on conversion. Test the previous and new armies separately, including the turn of transfer.

| Starting battle profile | Target before skills and equipment |
| --- | --- |
| Health, armour, Leadership | 3,200 health, 30 armour, Unbreakable |
| Speed, mass, charge bonus | 85 speed, 1,500 mass, 100 charge bonus |
| Melee attack, defence, weapon strength | 45 attack, 60 defence, 280 weapon strength with the majority armour-piercing |
| Resistances | 30% physical, 35% missile, 40% spell |
| Attributes | Vanguard Deployment, Strider, Dodge, Perfect Vigour |

Show the distinction between the base profile and the equipped card. The starting helmet adds 20 armour. Check whether Dodge supplies resistance itself and count each source only once. Record actual totals with the innate army trait, equipment and skills active.

### Skill tree

Offer five distinct lines. Numbers below are benefits at maximum investment. Show intermediate levels and prerequisites in the actual tree. † A workable budget is **65 spendable ranks on any one legal path**. Combat 16, command 13, personal 7, campaign 10 plus 15 action specialisations, and 4 for one dedication. A rank-50 build should still have meaningful choices. Test available points, path locks, prerequisites, respecialisation and automatic point allocation.

#### Headbutting for Beginners · Combat

| Skill | Points | Effect |
| --- | ---: | --- |
| A Thick Skull | 3 | +30 armour, +15% health and +10% mass per point, up to +30% mass |
| Particularly Sharp Horns | 3 | +15 melee attack and +25% weapon strength |
| A Surprisingly Low Centre of Gravity | 2 | +15 melee defence, Expert Charge Defence and +10% mass per point, up to +20% mass |
| A Considerable Run-Up | 3 | +75 charge bonus and +25% speed |
| Aim for the Knees | 2 | +30 bonus vs Large |
| The Bigger They Are | 1 | +50% mass and Devastating Flanker |
| Absolutely Sent Flying | 1 | A targeted armour-piercing headbutt. Knock back nearby infantry, reduce the target’s speed and melee defence for 20 seconds and give the Goat +150% mass for 10 seconds. |
| The Unstoppable Object | 1 | From rank 30. While charging, +100% mass, +50% acceleration, +50% charge speed and immunity to contact effects. |

#### A Distinguished Military Career · Command

| Skill | Points | Effect |
| --- | ---: | --- |
| An Inspiring Example | 2 | +10 Leadership to nearby friendly units |
| An Impeccable Sense of Direction | 2 | +15% army campaign movement |
| A Strict Training Regime | 3 | +200 experience per turn for every regiment in the army |
| Unorthodox Formations | 2 | +10% army speed and +15 charge bonus |
| A Balanced Diet | 2 | +10 percentage points casualty replenishment and −10% army upkeep |
| Lead from the Front | 1 | Vanguard Deployment for the army’s infantry |
| The General Has Spoken | 1 | One use per battle. For 30 seconds the army gains +20 melee attack, +20 melee defence and Unbreakable. Restore vigour on activation. |

#### An Entirely Ordinary Goat · Personal

| Rank | One-point skill | Effect |
| ---: | --- | --- |
| 8 | Eats Literally Anything | Regeneration, immunity to poison and +25% mass |
| 12 | Impervious to Reason | +30% spell resistance and Magical Attacks |
| 16 | Where Did It Go? | Stalk and Snipe. Check what Snipe contributes on a melee character and flag a redundant effect. |
| 20 | Should Have Been Dead | Recover from wounds in one turn |
| 24 | That’s Not Its Shadow | Terror and +15% ward save |
| 28 | There Was Only One Yesterday | Summon two temporary copies in battle. Copies cannot create more copies, trigger the Witnesses, earn victories or persist on the campaign map. |
| 35 | It Refuses to Die | Once per battle below 20% health, grant 15 seconds of invulnerability and restore 25% health. Check healing caps and a second threshold crossing. |

#### A Nuisance of Biblical Proportions · Campaign

Provide **Wound, Block Army, Damage Building, Assault Units and Hinder Replenishment**. The Goat eats orders, provisions and occasionally part of a building. † Offer three ranks of effectiveness or success per action, with the usual target and cost checks. Use faction-neutral actions. Verify operation after embedding and detaching under different races.

| Skill | Points | Effect |
| --- | ---: | --- |
| Innocent Expression | 3 | +20 percentage points Hero action success |
| Nobody Suspects the Goat | 2 | −50% Hero action cost |
| Escape Artist | 2 | +40 percentage points defence against hostile Hero actions |
| Insatiable Appetite | 2 | Double the damage from damaging Hero actions |
| An Agricultural Disaster | 1 | Enemy provinces containing the Goat suffer −100 growth, −10 Control and −30% building income. Remove the effect on departure. |

#### The Attention of the Gods · Rank 20

Only one path can be active. † Use a four-point branch for each, with the initial gift, two intermediate benefits and a final ability. The four marked paths generate +5 of the corresponding corruption in the Hero’s region and gain a matching Gor summon. Khorne’s two-unit summon is the total. Test the five branches independently from one pre-choice save.

| Path | Gift and final ability |
| --- | --- |
| Khorne · The Brass Billy | Frenzy, +50% weapon strength and Flaming Attacks. **Blood for the Goat God!** summons two Khorngor units and gives nearby allies Frenzy. |
| Nurgle · The Unwashed | +50% health, Poison Attacks and a higher healing cap. **An Unpleasant Aroma** damages nearby enemies, reduces their melee attack and heals the Goat. Summon Pestigors. |
| Tzeentch · The Goatchanger | 1,500 Barrier, Magical Attacks and +30 Winds reserve capacity. **An Unexpected Development** gives two free uses of Infernal Gateway per battle. Summon Tzaangors. |
| Slaanesh · The Magnificent | +40% speed, +30 melee defence and Devastating Flanker. **Irresistibly Handsome** makes nearby enemies Rampage and lowers their melee defence by 30. Summon Slaangors. |
| † The Goat Refuses | It eats the parchment. +20 melee attack and +30% weapon strength against Daemonic units, +10 Untainted locally and immunity to corruption attrition for the accompanying army. **The Silence of the Goats** disables enemy spells and active abilities within 100 metres for 30 seconds. |

The fifth path uses the refusal proposal. The four marked Gor units together belong to the returned Goat’s shrine. Keep the rank-20 Witnesses unlock independent of which skill the player buys. Check that a skill reset cannot retain conflicting marks, duplicate summons or grant the regiment twice.

### Personal equipment

| Item | Earned by the Goat | Benefit |
| --- | --- | --- |
| The Helmet of Its Former Owner | Promotion | +20 armour and +10 melee defence |
| The Bell of Unquestionable Authority | Win 10 battles | +10 Leadership aura and increased aura size |
| The Horseshoes of Considerable Misfortune | Defeat three cavalry-heavy armies | +30 speed, +50 charge bonus and +25% mass |
| The Half-Eaten Grimoire | Defeat five spellcasters | +25% spell resistance and +30 percentage points enemy miscast chance |
| The Medal of Distinguished Service | Reach rank 40 | +10% ward save for the Goat and +5 melee attack and defence for the army |

† Count equipment achievements from promotion. Count a defeated army with at least half its non-character regiments classed as cavalry as cavalry-heavy. Count each distinct defeated enemy caster once per battle. Assign compatible equipment slots so the five items and both permanent mass skills can work together. Test progress below and at each threshold, simultaneous awards, recovery with equipment and no second grant on reload.

### Mass and collision checks

Use a clean battle without external modifiers first. With modifiers additive against 1,500 base mass, expect **3,000** after +30%, +20% and +50% from combat skills, then **3,750** with the extra +25% each from appetite and horseshoes. Expect **6,000** during the headbutt alone at full development and **7,500** while it overlaps the charging bonus. These are targets to measure.

Repeat the same run-up against unbraced infantry, braced spears, cavalry and a large monster. Record contact, displacement, damage, interruptions, any model clipping and whether the Goat can withdraw. Repeat with the Witnesses’ aura and with Movement Uncapped. Check the actual mass where exposed, effect timing and expiry. Document any engine caps or multiplicative stacking. A tooltip alone cannot prove a collision.

## Four Regiments of Renown in the same pack

| Regiment | How the player earns it | What stays intact |
| --- | --- | --- |
| **Da Last Lap Ladz** · Snotling Pump Wagons | 63, maintain the races after race three | The Proper Circuit gives its training benefit. Both forms retain three ordinary garrison wagons. |
| **The Witnesses** · Bestigor Herd | 68, immediately upon returning the Goat at six victories, or when the promoted Hero reaches rank 20 | The four marked Gor defenders belong to the shrine. The Witnesses are a separate field regiment. |
| **The Crag-Eater** · Feral Wyvern | 33, give the Orcs their pick after the third hatch | Upgrade the existing `ulu_grn_mon_crag_eater` in place. Keep two ordinary defenders either way and the alternative flying recruit bonuses. |
| **The Last Tram to Nuln** · Steam Tank | 34, tow the tank with two cavalry or chariot units | Keep the Iron Blockhouse option, its ordinary garrison tank, ammunition and three cannon shots. Preserve existing Emperor’s Wrath recruitment rights. |

Use [the existing reward definitions](preview/fourth_records.py) and [persistent grants](preview/batch4.lua). Give each regiment an independent battle and campaign identity, recognisable appearance, original card, description, ability icons, recruitment cost and upkeep. Use the standard RoR panel, rank 9 and one simultaneous recruitment allowance each, including for the unit’s home race. Keep normal replacement after destruction or disbandment. Earned rights survive loss of the source. No separate mod, global vanilla edits, free army insertions or duplicate awards.

Preserve r2.5 saves per faction and reward. A player who already towed the tank keeps the old right, including a fielded tank, unused allowance or pending pool restoration. Resolve a still-unanswered towing dilemma under the new rules. Track which reward was earned so a reload cannot grant both. A player with independent vanilla access keeps it. Verify an already hired Crag-Eater, its replacement, the existing public regiment key and every unrelated reward, including the nine Refugee Quarter outcomes and three Freedmen’s allowances.

### Da Last Lap Ladz

Distinguish the wagons with oversized wheels, spiked rollers, red paint and racing flags. Target speed 95, mass 1,500 per wagon, 65 armour, 100 charge bonus, 15% physical resistance and 25% missile resistance.

- **Three Laps, No Brakes!** Three uses per battle. For 15 seconds gain +100% mass, +50% speed and +100% charge bonus.
- **Red Wunz Go Fasta**. Nearby friendly cavalry and chariots gain +15% speed.
- **Spectator Participation**. Below half strength, release a unit of Snotlings on foot once per battle.
- **Questionable Engineering**. Destroyed wagons explode and hurt both sides.

Test all three laps and expiry, a nearby chariot and infantry control, Snotlings appearing at the threshold, casualties on both sides of an explosion and absence of a permanent extra army unit. Check the Derby training and speed limits separately.

### The Witnesses

The only survivors willing to discuss the sacrifice insist they arrived afterwards. One carries the Goat’s lunch. Give the regiment a distinctive armoured Bestigor bodyguard appearance. Target **80 models on Ultra**, 110 armour, 90 Leadership, 43 speed, 48 melee attack, 46 melee defence, 56 predominantly armour-piercing weapon strength, 45 charge bonus, 15% physical resistance and 10% missile resistance. Include Immune to Psychology, Forest Strider, Guardian, Charge Defence Against Large and Magical Attacks.

- **Make Way for the General!** Friendly characters within 40 metres gain +50% mass, +25 charge bonus and +15% speed.
- **We Know What We Saw**. Unbreakable while the actual Unslain Goat is on the battlefield.
- **Protect the Goat!** When the real Goat drops below half health, gain Frenzy, +30% weapon strength and +20% ward save for the rest of the battle.
- **An Extremely Poor Decision**. If the real Goat falls, gain Rampage, +50 melee attack and +100% weapon strength for 60 seconds.

Test with the Goat absent, reinforcing, injured, healed and fallen. Test a summoned copy dying first. Verify that the command aura works for another character when the Goat has returned to the altar. Confirm both unlock routes on separate saves.

### The Crag-Eater

Keep the existing stronger Wyvern profile. Add visible armour, an aerial rock drop and bonuses against fortifications. † Start with two drops per battle, usable while airborne, and +50% damage against gates and destructible walls where the attack can hit them. Verify hits on a legal siege target and on troops in a field battle. Compare with an ordinary Feral Wyvern. Check targeting, friendly fire, the use limit and the ordinary defenders’ cards after each hatch.

### The Last Tram to Nuln

Give the tank an unmistakable troop platform, Imperial livery and a detachment of Handgunners. Make both features usable in manual battles.

- **All Change!** † Once per battle dismount one controllable Handgunner detachment alongside the Tram. Preserve the campaign army size and cap, including in a full stack. The dismounted passengers must not keep firing from the vehicle.
- **Boiler Overpressure**. † Start with two uses of 20 seconds, +50% speed, +50% mass and +40 charge bonus. Follow each burst with 15 seconds at half speed. Confirm the effects expire and the crew and cannon still work.

Test dismounting while stationary, at a blocked position and after a burst. Verify safe placement, exactly one detachment and no surviving extra campaign unit. Compare with a normal Steam Tank, the Iron Blockhouse defender and an independently owned Emperor’s Wrath.

## Campaign integration, art and tooltips

- Extend the [preview builder](preview/build_preview.py), [site records](preview/sites.lua), [turns and battles](preview/turns.lua), [campaign listeners](preview/campaign.lua), [events](preview/events.py), [choices](preview/choices.lua), [army effects](preview/armies.lua) and [training](preview/recruitment.py). Keep existing keys. Save owners, targets, force and character identities, counters, due turns, stored units, rewards, phase and last-processed events. Store lasting province changes independently of the location.
- Revalidate the owner, target and stage when a decision resolves. Handle repeated callbacks, a failed spawn, lost settlement, occupation, demolition, razing and abandonment before and after each transition. Show pending decisions again where appropriate. Cancel stale choices and remove departed effects. Keep permanent traits, completed training, recruitment rights and independent story consequences.
- Give each discovery original Warhammer-style campaign art at **380 × 214** and a matching **74 × 74** building icon. Follow [batch 6](art/batch-06/index.html) for masters, prompts, overview, credits and offline review. Route 61–70 and their variants to `art/batch-07/`. Supply the Goat’s follower, Hero, skills and equipment art and four original regiment cards. Reference installed assets by key where appropriate. Keep original design sources and verify packed images against them.
- Write English discovery messages, incidents, battle abilities, item descriptions, dilemma answers and full building tooltips. Use the [event tooltip rules](GOAL-EVENT-TOOLTIPS.md). Show current effects, sign, scope, exact chances, progress, trigger, beneficiary and serious automatic risks, including the tier-zero outcome, wounds and ten ticks of attrition. Keep generation chances in the guide. Leave unopened dilemma rewards for the decisions themselves.
- Keep the native **Provides garrison** section. Verify icons, localised unit names, counts, hover details, transformations and empty states. List only current defenders. Reconcile the three mirror copies including duplicates without revealing the hidden reserve as troops. Distinguish a garrison, a follower, a Hero and a right to recruit. Check the [r2.5 garrison evidence](preview/evidence/batch-06/README.md#provides-garrison) and regress the existing 79 forms with defenders.
- Extend [tooltips](preview/tooltips.py), [live values](preview/tooltips.lua) and [packed checks](preview/check_tooltips.py). Show the active time state, race and damage schedule, both mirror thresholds, salvage count, standards, promotion progress, injury risk and remaining storm turns. Confirm changes after moving, fighting, reloading and losing a site. Hovering and reloading must leave rolls and counters unchanged.

### Workshop gallery screenshots

During each regiment’s manual battle, take **one in-game screenshot showing the recruited regiment and its full stat card together**. Select the regiment and frame a clear close-up of its models beside the open unit information panel. Capture the name, rank 9, statistics, attributes and ability icons without cropping or obscuring them. Take the shot before temporary battle effects alter the displayed values.

In the [offline Workshop preview](workshop/preview.py), place each screenshot **immediately after the full building tooltip for the location that unlocks it**.

| Source location | Regiment shown with its stat card | Gallery file |
| --- | --- | --- |
| 33 · A Wyvern’s Nest | The Crag-Eater | `ulu-ror-33.png` |
| 34 · A Stranded Steam Tank | The Last Tram to Nuln | `ulu-ror-34.png` |
| 63 · Da Great Snotling Derby | Da Last Lap Ladz | `ulu-ror-63.png` |
| 68 · The Altar of the Unslain Goat | The Witnesses | `ulu-ror-68.png` |

Keep the launcher thumbnail first and show it once. Keep all 70 location tooltips in catalogue order. Use the source location number to insert and label each regiment image. Verify all 75 entries in the offline preview, check each pairing and make sure the stat cards are legible at slideshow size. Leave the separate Workshop cover unchanged.

## Acceptance in Warhammer III

### Baseline and automated checks

1. Verify the r2.5 tag `d5023700e5926cf47a4979b566e20ae8e2e469dc`, the [release manifest](workshop/uncapped_unusual_locations.json) and the [gallery checksum](preview/evidence/batch-06/workshop-gallery.txt). Before replacing any output, preserve the release pack and gallery ZIP in `dist-preview/r2.5/` and the metadata in `workshop/r2.5/release.json`. The original pack SHA-256 is `7d0383d2e0db7997141d81c791c06a5510fedc875371d8b160e331a993f8887b`. Keep older archives, published art, launcher thumbnail and the settlement fix in `dist/` intact.
2. Extend [the pack checker](preview/check_preview.py), [campaign tests](tests/campaign.lua) and [story tests](tests/stories.lua). Verify every new record, reference, card, skill link, effect, language key, load path and saved state. Check for duplicate keys, stale permissions, dormant bonuses and double rewards. Compare 1–60 to r2.5 with explicit exceptions for the two agreed regiment changes. Retain the reuse fix, Untainted corrections, trigger explanations, trait warnings and native garrison behaviour.
3. Run from the repository root against the installed game data. Archive the console results with the evidence.

```sh
python -B preview/build_preview.py
python -B preview/check_preview.py
python -B tests/check.py
```

### Playthrough checklist

| Check | Evidence required |
| --- | --- |
| Clean campaign | Record game build, language, enabled packs, faction, province and turns in single-player Immortal Empires. Start with just the delivery pack. Observe an unforced discovery from the expanded pool. If none appears, report the number of eligible turns and leave natural discovery unverified. |
| Discovery | Exercise all ten normal selectors with controlled inputs in separate test saves. Check the preceding turn and opening turn, occupied slots, removal, reuse and cooldown. Include Order, Chaos, Undead and a non-human race in widely separated regions. Test an inland minor settlement as well as a port capital. |
| Decisions | Click **all eight answers** across 63, 65, 68 and 69, plus **both answers at 33 and both at 34**. Verify immediate numbers, delayed results and the next turn for each. If salvage cannot be proved, account explicitly for both missing Strongbox outcomes. |
| Automatic events | Prove both gods and a miss, both time states and the collapse, the nineteen-unit hunt, standard accumulation, all ten surgeries and a failed roll, and the full storm through turn eleven and a later change of owner. |
| Legendary Hero | Follow the Goat from altar to sixth victory. Test both outcomes, promotion under unrelated races, five mutually exclusive builds, all five items, all actions, mass, transfer, wounding and return. Inspect the skill tree at ranks 7, 20, 30, 35, 40 and 50. |
| Four regiments | For each, show the locked state, correct unlock, recruitment, cost, upkeep, simultaneous cap, replacement after loss, reload and retained rights. Test native and foreign owners. Fight at least one manual battle with each, including a siege and a field battle across the set. Exercise every signature ability and compare an autoresolve. |
| Existing saves | Upgrade copies of r2.5 saves with active sites, counters, an unresolved dilemma, live and earned regiments, both stages of the tank decision and an existing Crag-Eater. Test an older unrelated hunt. Confirm new discoveries in the upgraded campaign. Reload before triggers, during pending decisions and after rewards. |
| UI and compatibility | Capture full tooltips for all ten sites and changed forms, both changed legacy rewards, promotion, Hero tree, items, regiment cards and key battle effects at 2560 × 1440 with 140% and 160% UI. Recheck interactions with Ambush, Corruption, Public Order, Movement and Recruitment Uncapped, including fixed RoR ranks, army mass, attrition and movement. Retain independent operation. |

### Evidence and delivery

Keep test listeners, forced rolls and character or settlement staging in a separate local test setup. Protect normal saves and restore the original launcher state. For each check, report the expected and observed values, turn, faction, settlement, pack hash, screenshot or log and reload result. Label ordinary campaign play, staged campaign setups, forced rolls, actual player clicks, manual combat, autoresolve and Lua simulation separately. Repair failures and repeat their checks. Report any open gaps without crediting simulated outcomes as in-game passes.

Update the [catalogue](LOCATIONS.md) and [campaign guide](preview/README.md) with measured results and compatibility limits. Build twice and compare bytes. Remove diagnostics and test content, then launch with only the final pack, start a fresh campaign, save and reload. Hand over the following locally.

- `dist-preview/uncapped_unusual_locations.pack` with its SHA-256 and reproducible source.
- `dist-preview/Unusual Locations Uncapped - Art 61-70.zip` and the original Hero and regiment artwork.
- Four full-resolution battle screenshots, four Workshop-ready PNGs and an offline preview showing [each regiment directly after its location](#workshop-gallery-screenshots).
- `preview/evidence/batch-07/README.md`, an offline screenshot index, build and test logs, discovery comparison, outcome checklist and unresolved issues.

Stop before publication. Leave the live Workshop gallery, published files and collection unchanged.
