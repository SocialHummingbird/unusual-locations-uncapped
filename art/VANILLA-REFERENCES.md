# Vanilla artwork for Unusual Locations Uncapped

[Artwork goal](../GOAL-VANILLA-ART.md) · [Location catalogue](../LOCATIONS.md) · [r2.7 gallery](../workshop/r2.7/preview.html)

These are **candidate inputs** from the installed Warhammer III assets in Steam build `27229048`. The seven export lists contain 150 designs, including the Keepers of the Pyre. The standards and Ledger have four further records. The [full review](full-requests.json) identifies which files were actually attached to each new request and points to the selected requests for the earlier 57 designs. See the [in-game checks](../preview/evidence/full-art/README.md) for the results.

The four additional designs used the following files from `ui/campaign ui/ancillaries/` in `ui.pack`. The [Carrion Exchange](batch-01/carrion-exchange-requests.json) and [Second Muster](batch-01/second-muster-requests.json) records include the original prompts.

| Item | First reference | Second reference |
| --- | --- | --- |
| The Standard of the Last Stand | `wh2_dlc14_anc_banner_rene_de_cartes.png` | `wh_main_anc_magic_standard_standard_of_discipline.png` |
| The Butcher’s Colours | `wh2_main_anc_magic_standard_the_blood_banner.png` | `wh_main_anc_magic_standard_razor_standard.png` |
| The Marksman’s Pennant | `wh3_main_anc_magic_standard_banner_of_the_empress_eye.png` | `wh2_dlc11_anc_magic_standard_holed_banner_of_militia.png` |
| The Quartermaster’s Ledger | `wh2_dlc11_anc_magic_standard_dead_mans_chest.png` | `wh2_dlc09_anc_magic_standard_standard_of_the_undying_legion.png` |

## How to read the choices

Each discovery and building icon has its own pair of references and a suggested detail to preserve. Use the pair as separate direct visual inputs for that design. For every retry, include the relevant vanilla artwork again alongside the draft being corrected. If a better example emerges in review, record the substitution and its reason. Keep the original game files local.

- **Discovery** · Add `ui/eventpics/` before each entry and `.png` after it. Look in `ui2.pack`. For example, 01 uses `ui/eventpics/all/attrition_sea.png` and `ui/eventpics/all/wh2_reef_attrition.png`. Compare how the scene is drawn, how much of it disappears, and where the light falls.
- **Building icon** · Add `ui/buildings/icons/` and `.png`. Look in `ui.pack`. The first input is always a vanilla Unusual Location icon. Use it for ink, density, open spaces and edge treatment. Use the second for a related object, shape or arrangement. Leave any faction tint, backing or frame to the game.
- **Cards and portrait** · The [last table](#unit-cards-and-portrait) gives complete paths inside `ui.pack`. A character’s face on an army card and the same character’s campaign porthole have different framing. Keep them separate.

A reference can be useful for one detail. For the stranded tank, the Empire supplies scene shows how a heavy vehicle sits on a road. The Chaos Dwarf image shows wheel and gun weight. The tank itself must agree with the mod’s [Empire battle model](../preview/evidence/art-overhaul/battles/ulu-ror-34.png). Keep the pony’s nose at the gun and leave the later reward out of the discovery.

### Locations 01–10

| # · Location | Discovery | Building icon |
| --- | --- | --- |
| 01 · The False Beacon | Show a dark basket on the safe headland and the only flame above the reef.<br>`all/attrition_sea`<br>`all/wh2_reef_attrition` | Prop the basket on braced timber amongst rocks.<br>`minor_cult_grail_knight_grave`<br>`minor_cult_cathayan_caravan` |
| 02 · The Last Loaf | Light the loaf under the bakehouse arch. Let the queue disappear into dawn.<br>`emp/civilisation_up`<br>`brt/army_morale_down` | Split the crust on a baker’s peel.<br>`minor_cult_peg_street_pawnbroker`<br>`empire_farm` |
| 03 · The Carrion Exchange | Hang a familiar dented helm from a dealer’s cart. Let the field fade behind it.<br>`all/imperial_supplies`<br>`hef/land_defeat` | Perch a crow on the dent.<br>`minor_cult_witch_hunters`<br>`skaven_salvage` |
| 04 · The Crooked Observatory | Tilt the roof and telescope towards a crooked arc of blue stars.<br>`emp/wh3_college_of_magic_celestial`<br>`all/winds_of_magic_change` | Break the tower’s outline with the tube.<br>`minor_cult_dwarf_rangers`<br>`cathay_special_grand_observatory_of_xing_po` |
| 05 · The Lantern Road | Repeat tiny oil lights until the marching column vanishes.<br>`all/ivory_road`<br>`ksl/army_morale_down` | Hang one lamp from a bent milepost.<br>`minor_cult_ulric`<br>`hef_foreign_trade_provincial_roads` |
| 06 · The Second Muster | Put a skeletal hand across a pay table. The clerk still has his pen poised.<br>`nag/diplomacy`<br>`emp/messenger` | Balance a coin on bony fingers.<br>`minor_cult_the_cabal`<br>`minor_cult_unearthed_tomb` |
| 07 · Shrine of Stromfels | Frame a priest’s outstretched palm in shark jaws above a breaking sea.<br>`cst/sea_monster_attack`<br>`all/wh2_naval_defeat` | Leave a strip of wave between the jaws.<br>`minor_cult_black_ark`<br>`cst_ship_anchor` |
| 08 · A Gnoblar Scrapheap | Make the throwing spoon just visible beneath the heap of broken blades.<br>`ogr/camp_deployed`<br>`ogr/faction` | Tip three blades out of a ladle.<br>`minor_cult_dwarf_miners`<br>`skaven_salvage` |
| 09 · The Black Coach | Leave a black carriage waiting in low vapour. Save the red for one flask.<br>`all/imperial_supplies`<br>`vmp/funeral` | Frame a wheel with heavy curtains.<br>`minor_cult_cathayan_caravan`<br>`minor_cult_silver_pinnacle` |
| 10 · Red Crown Encampment | Let the antlers hanging over a stockade push apart its gateposts.<br>`bst/generic`<br>`grn/besieged` | Snag the little crown on a tine.<br>`minor_cult_dwarf_rangers`<br>`rogue_army_horde_encampment` |

### Locations 11–20

| # · Location | Discovery | Building icon |
| --- | --- | --- |
| 11 · Clan Moulder Breeding Pits | Let one stitched paw force bars outwards in a narrow shaft of green.<br>`skv/faction`<br>`skv/generic` | Hook a claw between the bent bars.<br>`minor_cult_underworld_sea_entrance`<br>`skaven_breeding` |
| 12 · Mad Cap Mushroom Caverns | Pick out scarlet caps in an outstretched green hand below the wizard’s hat.<br>`grn/messenger`<br>`ksl/mother_ostankya_incantation` | Nest spotted caps beneath a pointed hood.<br>`minor_cult_silver_pinnacle`<br>`greenskins_fungus2` |
| 13 · The Moon Empress’s Roost | Break the rhythm of tiled eaves with a single lifting wing.<br>`cth/besieged`<br>`cth/bastion` | Carry a swept roofline into a crow’s wing.<br>`minor_cult_painted_skin`<br>`special_oyxl_shrine_of_birds` |
| 14 · A Garden of Morr | Echo a row of graves in a register with one page being slipped free.<br>`brt/funeral`<br>`vmp/diplomacy` | Work a thorny rose into a tomb arch.<br>`minor_cult_grail_knight_grave`<br>`emp_black_tower_temple_of_morr` |
| 15 · A Cult of Sotek Sacrificial Pit | Leave the blade in the light. Rat tails trail down temple steps.<br>`lzd/sacrifice_unlock`<br>`lzd/rise_of_skinks` | Coil a serpent around a sacrificial knife.<br>`minor_cult_assassins_hideout`<br>`dlc12_lzd_sacrificial_snake_pit` |
| 16 · A Dwarfen Engineers’ Workshop | Let cold light catch the callipers over a smoking bore.<br>`dwf/malakai_battles`<br>`dwf/civilisation_up` | Fit the tool around the muzzle.<br>`minor_cult_dwarf_construction_company`<br>`dwarf_workshop_artillery` |
| 17 · An Akshina Safe House | See a winter road through a shutter slit. Reflect the watchers in a polished cup.<br>`ksl/army_morale_down`<br>`ksl/diplomacy` | Put a single eye in the gap.<br>`minor_cult_the_cabal`<br>`dae_prince_growth_gold` |
| 18 · A Temple of Manann | Let a line of captains wade towards flooded steps. Catch the light on one coin.<br>`brt/blockaded`<br>`cst/civilisation_up` | Pin a coin between trident prongs.<br>`minor_cult_tilean_traders`<br>`cst_cove_pirate_den` |
| 19 · A Blood Dragon’s Challenge | Draw the scarlet horseman at the ford with purses already at his feet.<br>`vmp/land_victory`<br>`brt/green_knight_appears` | Hang a purse beneath the winged helm.<br>`minor_cult_witch_hunters`<br>`special_altdorf_castle_reikguard` |
| 20 · A Troupe of Wardancers | Let one dancer’s regimental ribbon sweep out of tangled woodland shadow.<br>`wef/messenger`<br>`wef/celebration` | Thread the ribbon through crossed curved blades.<br>`minor_cult_assassins_hideout`<br>`wood_elves_armoury` |

### Locations 21–30

| # · Location | Discovery | Building icon |
| --- | --- | --- |
| 21 · A Forgotten Cask of Bugman’s XXXXXX | Reveal the cask between loose bricks with the Rangers peering over shoulders.<br>`dwf/celebration`<br>`dwf/civilisation_down` | Carve the beard into a barrel end.<br>`minor_cult_peg_street_pawnbroker`<br>`dwf_blocker_beer` |
| 22 · A Slayer’s Last Stand | Leave an axe hand visible beneath the vast hoof at the end of the ropes.<br>`bst/land_defeat`<br>`dwf/land_defeat` | Let the hoof overlap the axe.<br>`minor_cult_sacred_scythe`<br>`beastmen_weapons` |
| 23 · A Stranded Dwarfen Gyrocopter | Run the crooked rotor through the outline of a damaged belfry.<br>`dwf/spirit_of_grungni`<br>`emp/besieged` | Let the blades overhang the tower.<br>`minor_cult_dwarf_rangers`<br>`dwarf_spirit_of_grungni_engines` |
| 24 · The Abandoned Menagerie | Push a Manticore’s muzzle through its cage towards the front of the queue.<br>`def/civilisation_up`<br>`def/besieged` | Spread the bars around a horned muzzle.<br>`minor_cult_carnival_of_chaos`<br>`wh3_dlc23_special_slavers_pens` |
| 25 · The Pigeon Loft | Silhouette an incoming pigeon and a smoking charge in the hatch.<br>`vmp/messenger`<br>`emp/generic` | Hang the round charge below the wings.<br>`minor_cult_warpstone_meteor_impact`<br>`special_oyxl_shrine_of_birds` |
| 26 · The Halfling’s Kitchen | Hide most of the cook behind a pot. Give three huge hands one tiny splinter.<br>`ogr/civilisation_down`<br>`all/wh2_twa05_ogre_camp_negotiation` | Wind a bandage round a ladle handle.<br>`minor_cult_ogre_mercs`<br>`ogre_camp_camp_pot` |
| 27 · The Unpaid Toll | Unroll a dwarfen invoice over the parapet towards the river.<br>`dwf/politics`<br>`dwf/diplomacy` | Let the scroll fall through the arch.<br>`minor_cult_peg_street_pawnbroker`<br>`kislev_lynsk_bridge` |
| 28 · A Misplaced Plaque of the Old Ones | Leave a ring of gravy on a glyph as a Skink reaches for the plate.<br>`lzd/funeral`<br>`lzd/diplomacy` | Lay the spoon across a cut glyph.<br>`minor_cult_yellow_fang`<br>`lizardmen_monument` |
| 29 · The Sleeping Guardians | Turn a stone jackal head towards the houses behind a tiny scaffold.<br>`tmb/civilisation_up`<br>`tmb/besieged` | Break the battlements with long ears.<br>`minor_cult_unearthed_tomb`<br>`high_elves_fortress_gate_eagle` |
| 30 · A Squig Infestation | Put a crescent of teeth in a gap beneath the farmer’s boots.<br>`grn/generic`<br>`all/under_empire_discovered` | Split one plank with the grin.<br>`minor_cult_underworld_sea_entrance`<br>`greenskins_squigs` |

### Locations 31–40

| # · Location | Discovery | Building icon |
| --- | --- | --- |
| 31 · The Thirteenth Bell | Swing the bell at an angle. Leave a clear gap between the severed ropes.<br>`skv/settlement_lost`<br>`skv/civilisation_up` | Let one broken end curl under the bell.<br>`minor_cult_covenant_of_the_crimson_plague`<br>`wh3_dlc24_special_bells_of_the_lazargh` |
| 32 · The Prophet of Doom | Pick a single raised flail out of the crowd against a streak of red sky.<br>`emp/army_morale_up`<br>`all/chaos_doom_tide` | Pair the flail with a twin-tailed comet.<br>`minor_cult_of_the_crimson_skull`<br>`minor_cult_possessed` |
| 33 · A Wyvern’s Nest | Leave three steaming eggs on a sheer ledge beneath an empty sky.<br>`all/attrition_mountain`<br>`chs/land_victory` | Count three separate eggs among hooked twigs.<br>`minor_cult_ancient_ruins`<br>`special_hexoatl_incubator` |
| 34 · A Stranded Steam Tank | Put a pack pony nose to muzzle with the gun. Bury the hull to the boiler.<br>`all/imperial_supplies`<br>`chd/economy_down` | Leave the stack and hull gun above the mud.<br>`minor_cult_cathayan_caravan`<br>`wh3_dlc23_special_warmachine_graveyard` |
| 35 · The Frozen Mammoth | Lose most of the mammoth in the ice. Let a torch pick out a tusk and howdah.<br>`nor/faction`<br>`ksl/winter_activated` | Crack the ice along one long tusk.<br>`minor_cult_underworld_sea_entrance`<br>`wh3_dlc24_special_glacial_caves` |
| 36 · A Doom Diver Proving Ground | Set a winged Goblin in a straining sling. The spotters point to opposite hills.<br>`grn/besieged`<br>`grn/gorbad_good` | Make space between the sling and wings.<br>`minor_cult_assassins_hideout`<br>`hef_eagle_claw_garrison` |
| 37 · The Relic of Saint Someone | Echo a raised left hand in the competing reliquaries behind it.<br>`brt/blessing_of_the_lady`<br>`brt/politics` | Stand the hand upright in a shrine.<br>`minor_cult_purple_hand_cult`<br>`kislev_growth_recruit_cost` |
| 38 · A Field of the Restless Dead | Light one answering hand at the far edge of a roll call in the mist.<br>`vmp/land_defeat`<br>`emp/funeral` | Let the fingers part the grass.<br>`minor_cult_purple_hand_cult`<br>`minor_cult_grail_knight_grave` |
| 39 · A Shrine to the Great Maw | Curve the laid table round the lip of a single stone gullet.<br>`ogr/great_maw`<br>`ogr/civilisation_up` | Place a fork against the pit’s teeth.<br>`minor_cult_ogre_mercs`<br>`ogre_camp_fresh_maw-pit` |
| 40 · A Deserted Slave Market | Show the ragged stub of a ledger page on an empty auction block.<br>`def/civilisation_down`<br>`def/politics` | Lay the broken shackle over the book.<br>`minor_cult_peg_street_pawnbroker`<br>`nor_slaves` |

### Locations 41–47

| # · Location | Discovery | Building icon |
| --- | --- | --- |
| 41 · A Pilgrims’ Encampment | Raise a lance splinter above bent pilgrims and a mass of faded pennants.<br>`brt/errant_war`<br>`brt/celebration` | Break the shaft above a fleur-de-lis.<br>`minor_cult_shallya`<br>`rogue_army_horde_encampment` |
| 42 · An Abandoned Plague Cauldron | Leave a crooked ladle stirring the green broth with nobody in the lane.<br>`nur/plague_infected`<br>`nur/plague_unlocked` | Leave a gap between the ladle and the steam.<br>`minor_cult_ogre_mercs`<br>`nurgle_cult_machinations_1` |
| 43 · A Greenskin Fightin’ Pit | Set clashing Orcs in a timber ring with a tally cut into the rail.<br>`grn/diplomacy`<br>`grn/celebration` | Cross cleavers inside a rough ring.<br>`minor_cult_assassins_hideout`<br>`beastmen_weapons` |
| 44 · A Burnt-out Witch Hunter’s Residence | Reveal a buckled hat and the edge of a register in blackened joists.<br>`emp/generic`<br>`emp/settlement_lost` | Lay the hat on a thick, shut book.<br>`minor_cult_witch_hunters`<br>`tzeentch_cult_machinations_3` |
| 45 · A Skaven Burrow Collapse | Look down through broken floorboards at a surveyor waving up from a shaft.<br>`all/under_empire_discovered`<br>`skv/settlement_lost` | Trail a rat tail over splintered pit props.<br>`minor_cult_underworld_sea_entrance`<br>`skaven_under_empire_deeper_tunnels` |
| 46 · A Refugee Quarter | Pick out the mass of keys hanging against a gate. Leave fires on the horizon.<br>`def/settlement_lost`<br>`ksl/besieged` | Suspend a bunch of keys from a gate arch.<br>`minor_cult_dwarf_rangers`<br>`minor_cult_peg_street_pawnbroker` |
| 47 · A Deserted Chaos Warshrine | Rest the shrine’s carrying poles in ash. Let one listener bend to the grille.<br>`chs/soul_gift`<br>`dae/funeral` | Raise an eight-pointed star on carrying poles.<br>`minor_cult_possessed`<br>`dae_prince_totem_of_the_eagle` |

### Locations 48–60

| # · Location | Discovery | Building icon |
| --- | --- | --- |
| 48 · The Sleeping Giant | Carry the line of a pole from tiny villagers to the Giant’s sleeping profile.<br>`all/wh2_twa05_ogre_camp`<br>`all/attrition_mountain` | Stop the pole just short of the nose.<br>`minor_cult_dwarf_miners`<br>`chaos_giants` |
| 49 · The Troll-Fat Renderers | Block out the paired vats in steam with a butcher measuring a Troll’s leg.<br>`ogr/civilisation_down`<br>`ogr/civilisation_up` | Lift the three claws clear of the rim.<br>`minor_cult_ogre_mercs`<br>`nor_troll_cave` |
| 50 · Blackpowder Cellars | Follow one thin fuse along a row of kegs under the street.<br>`dwf/civilisation_down`<br>`emp/besieged` | Trail the fuse past the barrel hoops.<br>`minor_cult_peg_street_pawnbroker`<br>`dwf_blocker_beer` |
| 51 · A Cracked Waystone | Draw rain climbing into a turquoise crack.<br>`wef/civilisation_down`<br>`all/rift_entered` | Split the standing stone down its rune.<br>`minor_cult_warpstone_meteor_impact`<br>`wh3_main_special_standing_stones` |
| 52 · The Gnoblar Curiosity Market | Hang mirrored rows of left and right boots over separate stalls.<br>`ogr/camp_deployed`<br>`ogr/diplomacy` | Tie a tag to one pointed boot.<br>`minor_cult_cathayan_caravan`<br>`kislev_merchants_quarter` |
| 53 · The Gallows Tree | Set a single empty noose and black cap under a crown of crows.<br>`wef/oak_of_ages_level_4`<br>`vmp/messenger` | Let the branch support a crow and an open loop.<br>`minor_cult_grail_knight_grave`<br>`cst_growth` |
| 54 · A Runaway Hellcannon | Drag a glowing iron muzzle and the last taut chain out of furnace smoke.<br>`chd/civilisation_up`<br>`chd/civilisation_down` | Set teeth inside the cannon bore.<br>`minor_cult_forge_tample_of_hashut`<br>`khorne_military_skullcannon` |
| 55 · The Anvil That Hammers Itself | Leave a bright gap between the billet and a hammer held by nobody.<br>`dwf/civilisation_up`<br>`chd/hell_forge` | Float the hammer above the anvil.<br>`minor_cult_order_vaul`<br>`dwarf_smithery` |
| 56 · The Harpy Roost | Hang talons over the watchman’s parapet. Lose the siege in haze.<br>`hef/besieged`<br>`vmp/vampire_lair` | Hook the talons around two merlons.<br>`minor_cult_dwarf_rangers`<br>`cst_flying_recruitment` |
| 57 · Door Without a Wall | Surround a lone door with open country. Catch a hand raised to knock.<br>`chs/civilisation_down`<br>`all/rift_entered` | Show daylight on both sides of the jamb.<br>`minor_cult_unearthed_tomb`<br>`tzeentch_cult_special` |
| 58 · The Black Grail Knight | Hold the black rider astride a mossy bridge. Let the cart tracks turn back.<br>`brt/green_knight_appears`<br>`brt/green_knight_leaves` | Bar the arch with the rider’s sword.<br>`minor_cult_tilean_traders`<br>`kislev_lynsk_bridge` |
| 59 · A Bickering of Horrors | Give two Pink Horrors far too many hands to point at the same mark on a diagram.<br>`tze/messenger`<br>`tze/advisor_manipulated` | Leave a sliver of light between the arguing faces.<br>`minor_cult_the_cabal`<br>`tzeentch_cult_machinations_1` |
| 60 · The Storyteller and the Daemon | Gather Judy and Luna over drinks in ordinary inn light. Let the claw give Luna away.<br>`all/elector_politics`<br>`vmp/celebration` | Give one of the two cups a claw round its handle.<br>`minor_cult_peg_street_pawnbroker`<br>`empire_red_moon_inn` |

### Locations 61–70

| # · Location | Discovery | Building icon |
| --- | --- | --- |
| 61 · Gork’s Footprint | Make the road appear tiny in the groove left by one of five toes.<br>`all/wh2_rogue_army_encountered`<br>`grn/messenger` | Press a broad, five-toed footprint across a road.<br>`minor_cult_purple_hand_cult`<br>`hef_foreign_trade_provincial_roads` |
| 62 · A Pocket of Stolen Time | Reverse the fall of the stones above a mason’s outstretched trowel.<br>`tmb/unique_black_pyramid_floating`<br>`dwf/besieged` | Separate the rising bricks from the blade.<br>`minor_cult_ancient_ruins`<br>`minor_cult_dwarf_construction_company` |
| 63 · Da Great Snotling Derby | Have a second wagon burst through the flour dust and scattered wheels of the first.<br>`grn/gorbad_good`<br>`grn/besieged` | Mount the chequered pennant above a spiked wheel.<br>`minor_cult_cathayan_caravan`<br>`skaven_under_empire_thieving_den` |
| 64 · The Black Glass of Ulgu | Show the watch leaving while a reflected arm holds the salute.<br>`emp/messenger`<br>`hef/ritual_failed` | Enclose a saluting helm in a shard.<br>`minor_cult_yellow_fang`<br>`special_altdorf_castle_reikguard` |
| 65 · The Insatiable Strongbox | Isolate a second key wedged in the teeth of an enchanted chest.<br>`all/wh2_sea_encounters_1`<br>`cst/treasure_chest_gained` | Leave the key trapped between teeth.<br>`minor_cult_sartosan_vaults`<br>`greenskins_industry` |
| 66 · The Cairn of Lost Colours | Bend mismatched standards over a low cairn and one surviving bearer.<br>`chs/land_defeat`<br>`ogr/land_defeat` | Wedge the broken standard among stones.<br>`minor_cult_grail_knight_grave`<br>`wh3_dlc27_sch_nor_special_svengars_cairn` |
| 67 · The Wandering Ogre Sawbones | Pick out a needle between huge fingers above a patient’s bandaged leg.<br>`ogr/golgfag_contract_bad`<br>`ogr/civilisation_down` | Cross a fine needle with a heavy cleaver.<br>`minor_cult_assassins_hideout`<br>`ogre_camp_mineral_seam` |
| 68 · The Altar of the Unslain Goat | Let a perfectly ordinary helmeted goat chew the altar cloth while everyone keeps well back.<br>`bst/celebration`<br>`bst/full_moon_loop` | Wedge the helmet between two curling horns.<br>`minor_cult_sacred_scythe`<br>`wh3_dlc27_nor_trap_culture_dae_binding_nur` |
| 69 · The Ribcage of Something Enormous | Dwarf the rooftops with eight rib arches. Repeat one lightning stroke along them.<br>`tmb/civilisation_up`<br>`all/winds_of_magic_change` | Carry a fork of lightning between ribs.<br>`minor_cult_ancient_ruins`<br>`wh3_dlc24_special_pillar_of_bone` |
| 70 · A Tempest in Chains | Run a taut chain up from the smith’s anvil into a tightening storm.<br>`all/wh2_maelstorm_attrition`<br>`all/winds_of_magic_change` | Hang a broken link from a spiral.<br>`minor_cult_doomsphere`<br>`cst_ship_anchor` |

## Unit cards and portrait

Read these alongside the [defender assemblies](../preview/sixth_records.py), [regiment roster](../preview/seventh_records.py) and [Goat model](../preview/goat_mesh.py). Use the pictured subjects for scale, composition and finish. The mod’s own characters, equipment and colours take precedence for identity.

| Origin and design | Direct vanilla inputs from `ui.pack` | At final size |
| --- | --- | --- |
| 09 · Keepers of the Pyre | `ui/units/icons/wh_dlc04_emp_free_company_militia.png`<br>`ui/units/icons/emp_witch_hunter_hertwig_ror_0.png` | Use the Free Company’s movement and fog, the Witch Hunter’s brim and rim lighting, and the Keepers’ own battle equipment. Leave the muzzle and fire clear of the badges. |
| 33 · The Crag-Eater | `ui/units/icons/wh2_dlc15_grn_mon_wyvern_waaagh.png`<br>`ui/units/icons/wh2_main_lzd_mon_terradon_fireleech.png` | Take the Wyvern’s looming jaws and wing scale from the first. Use the second for the weight carried beneath a flier. Keep the Wyvern riderless with a single quarry stone coming free. |
| 34 · The Last Tram to Nuln | `ui/units/icons/wh_main_emp_steamtank.png`<br>`ui/units/icons/wh2_dlc13_emp_steam_tank_ror.png` | Give the armoured bow and low hull gun enough space to identify an Empire Steam Tank. Keep deep shadow under the hull. Use a crew detail to distinguish the Tram. |
| 58 · The Black Grail Knight | `ui/portraits/units/no_culture/brt_ch_green_knight_0.png`<br>`ui/units/icons/wh2_dlc13_emp_empire_knights_morr_ror.png` | Use the Hero’s close framing and the second example’s dark plate. Keep the Bretonnian crest and the defender’s sword and shield wherever visible. |
| 60 · Judy | `ui/portraits/units/no_culture/brt_damsel_campaign_02_0.png`<br>`ui/portraits/units/no_culture/emp_wizard_heavens_0.png` | Take the Damsel’s head scale and the Celestial Wizard’s treatment of the collar and face. Keep Judy’s weary expression and a restrained cue to the Lore of Heavens. |
| 60 · Luna | `ui/portraits/units/no_culture/dae_daemonette_alluress_campaign_05_0.png`<br>`ui/units/icons/wh3_main_sla_inf_daemonette_1.png` | Let the Alluress set the face crop and the second image guide the claw. Check that Luna and Judy remain distinct next to one another and recognisable in the inn. |
| 63 · Da Last Lap Ladz | `ui/units/icons/wh2_dlc15_grn_veh_snotling_pump_wagon_roller.png`<br>`ui/units/icons/wh2_dlc15_grn_veh_snotling_pump_wagon_ror.png` | Bring the spiked roller towards the viewer. Keep the driver large enough to see and the ragged chequered flag clear of the badges. |
| 68 · The Unslain Goat · unit card | `ui/portraits/units/no_culture/dae_karanak_0.png`<br>`ui/units/icons/wh3_dlc29_emp_inf_white_wolfdog_ror.png` | Use the first solely for the crop of a quadruped Hero, the second for pale fur against a dark shape. One ordinary goat, one ill-fitting helmet and an entirely unimpressed eye. |
| 68 · The Witnesses | `ui/units/icons/wh_dlc03_bst_bestigor_herd.png`<br>`ui/units/icons/wh_pro04_bst_ror_bestigor_herd.png` | Give the horns, hunched shoulders and heavy axe the weight they have in the Bestigor row. Keep the little sacrificial bell subordinate. |
| 68 · The Unslain Goat · 2D portrait | `ui/portraits/portholes/no_culture/bst_beastlords_campaign_02_0.png`<br>`ui/portraits/portholes/no_culture/bst_bray_shaman_campaign_04_0.png` | Study horn clearance at the helmet and the light on pale hair. Keep the same goat as the card. Compose the head afresh for the circular mask. |

The two porthole sources are 300 × 164 in this build. Inspect them in the game’s circular view as well. Fit the Goat’s head into the mod’s 128 × 128 square without stretching it. Export one approved portrait to both `ui/campaign ui/agents/ulu_unslain_goat.png` and `ui/portraits/portholes/no_culture/ulu_unslain_goat_0.png`.
