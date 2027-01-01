"""Stable building IDs, discovery rules and English text for the expanded preview."""

from dataclasses import dataclass, replace
from typing import NamedTuple

REGION = "foreign_building_to_region_own_seen"
PROVINCE = "foreign_building_to_province"
FACTION = "foreign_building_to_host_faction_visible"
EFFECTS = {
    "port": ("wh_main_effect_economy_gdp_mod_trade_sea", REGION),
    "income": ("wh_main_effect_economy_gdp_mod_all", REGION),
    "control": ("wh_main_effect_public_order_base", "foreign_building_to_province_unseen"),
    "growth": ("wh_main_effect_province_growth_building", PROVINCE),
    "research": ("wh_main_effect_technology_research_points", FACTION),
    "tzeentch": ("wh3_main_effect_corruption_tzeentch_buildings_bad", REGION),
    "vampiric": ("wh3_main_effect_corruption_vampiric_buildings_bad", REGION),
    "cleanse": ("wh3_main_effect_corruption_reduction_buildings", REGION),
    "recruitment": ("wh_dlc05_effect_faction_global_recruitment_points_building", FACTION),
    "rank": ("wh_main_effect_force_all_campaign_experience_base_all", PROVINCE),
    "price": ("wh_main_effect_force_all_campaign_recruitment_cost", PROVINCE),
    "order": ("wh2_dlc15_faction_diplomacy_bonus_all_order_factions", FACTION),
}

GRAVE_GUARD = ("wh_main_vmp_inf_grave_guard_0",) * 3
KEEPERS = "ulu_emp_inf_keepers_of_the_pyre"
COACH = ("wh_main_vmp_veh_black_coach",)
CROWN_COST = 10000
INVESTIGATION_COST = 2000
ATTRITION = 8
ALIGNMENT = 3
DAMAGE = 50
PAIRS = 7
RECENT = 9


@dataclass(frozen=True)
class Location:
    id: int
    key: str
    name: str
    group: str
    story: str
    art: str
    cost: int
    first_turn: int
    roll: int
    requirement: str
    effects: tuple
    rules: str
    units: tuple = ()

    @property
    def art_folder(self):
        if 48 <= self.id % 100 <= 60:
            return "art/batch-06"
        return f"art/batch-{(self.id % 100 - 1) // 10 + 1:02d}"

    @property
    def icon(self):
        return "ulu_" + self.art


BREAD = (("control", 10), ("control", 10, "PublicOrderLessThan-50"))
LOCATIONS = (
    Location(63732001, "beacon", "The False Beacon", "Wreckers’ Guild",
             "The harbourmaster swears that the beacon has always stood upon that headland. The local pilots recall it being on the other.",
             "false_beacon", 4000, 5, 8, "port", (("port", 40), ("control", -5)),
             f"Every army afloat in the port’s sea region suffers {ATTRITION}% attrition each turn, including your own. Docked armies are safe."),
    Location(63732002, "loaf", "The Last Loaf", "Guild of Bakers",
             "By dawn the queue outside the bakehouse had reached the market square. Several of the watch, sent to disperse the crowd, were found waiting patiently at the back of it.",
             "last_loaf", 2400, 5, 10, "unrest", BREAD + (("income", -10),),
             "The bakers provide +20 Control in total below −50. At +25 Control you can decide their future."),
    Location(63732003, "exchange", "The Carrion Exchange", "Battlefield Salvagers",
             "A train of empty wagons has drawn up outside the town.",
             "carrion_exchange", 3200, 5, 10, "ruins", (("control", -4), ("growth", 40)),
             "Each victory in the province fills a wagon. Exchange each load for a Magic Standard or 1,500 gold."),
    Location(63732004, "observatory", "The Crooked Observatory", "Astronomers of the Ninth House",
             "The Astronomers of the Ninth House are pleased to announce the discovery of a new star.",
             "crooked_observatory", 6000, 10, 7, "capital", (("research", 25), ("tzeentch", 6)),
             f"Each turn there’s a {ALIGNMENT}% risk of +100 Tzeentch corruption for one turn. On the same roll, all susceptible Lords leading armies in this region gain the Corrupted by Tzeentch trait. At 50 or more Tzeentch corruption, your armies starting here gain +30 Winds of Magic reserve capacity for five turns."),
    Location(63732005, "lanterns", "The Lantern Road", "Company of Lamplighters",
             "The locals pay for fresh oil at every milepost. They’re beginning to wonder why the army gets to use the road for free.",
             "lantern_road", 4000, 8, 8, "settled", (("income", -15),),
             "Your armies starting here gain +30% movement and, at 50 Control, +50 ambush defence. An enemy’s arrival gives you a choice. After two consecutive turns below 0 Control the lamplighters leave."),
    Location(63732006, "muster", "The Second Muster", "The Unquiet Company",
             "The quartermaster insists that each man furnish proof of his name before drawing his pay.",
             "second_muster", 4800, 12, 7, "minor",
             (("recruitment", 2), ("growth", -30), ("vampiric", 6)),
             "Three Grave Guard defend the settlement. Their pay falls due after a successful defence or five turns.", GRAVE_GUARD),
    Location(63732007, "stromfels", "Shrine of Stromfels", "Wreckers of the Shark God",
             "The wreckers have dedicated a new shrine to Stromfels.",
             "shrine_of_stromfels", 4000, 8, 8, "old_port", (),
             "One of your Lords in this province gains Seafarer and Master & Commander at full rank. The shrine waits for an eligible Lord, then closes."),
    Location(63732008, "scrap", "A Gnoblar Scrapheap", "The Scrap Merchants",
             "The quartermaster has sold the Gnoblars a cartload of scrap iron.",
             "gnoblar_scrapheap", 3200, 8, 10, "ogres", (("price", -30), ("rank", -2)),
             "A 2% chance each turn to finish a Scraplauncher rises by one point per new battle in this province. On completion the garrison keeps it and the Gnoblars cost you 3 Control."),
    Location(63732009, "coach", "The Black Coach", "The Count’s Retinue",
             "The coachman has asked for a change of horses.",
             "black_coach", 6000, 20, 10, "blood", (("vampiric", 8),),
             "Each battle fought in this region fills one blood flask. Filling the third triggers a dilemma.", COACH),
    Location(63732010, "crown", "Red Crown Encampment", "The Red Crown",
             "The new watch captain has doubled the guard.",
             "red_crown_encampment", CROWN_COST * 4, 10, 8, "red",
             (),
             "All armies in the province gain +10% Ambush success chance and +1 Stealth. Two Ungor Herds defend the settlement. "
             "A Hero outside an army can investigate in this region. Otherwise there is a 2% chance of an event each turn.",
             ("wh_dlc03_bst_inf_ungor_herd_1",) * 2),
)

BY_KEY = {site.key: site for site in LOCATIONS}

# These are alternate occupants of a slot, never entries in the discovery pool.
OUTCOMES = (
    replace(BY_KEY["loaf"], id=63732102, key="free", effects=BREAD,
            rules="The bakers feed the hungry at their own expense. Below −50 Control they provide +20 in total."),
    replace(BY_KEY["muster"], id=63732106, key="company", name="The Unquiet Company", group="Undead Mercenaries",
            effects=(("recruitment", 2), ("growth", -10), ("vampiric", 10)),
            units=GRAVE_GUARD + ("wh_main_vmp_cha_wight_king_0",),
            rules="A Wight King and three Grave Guard serve permanently. Vampire Counts armies in the province gain +10 Winds of Magic reserve capacity."),
    replace(BY_KEY["scrap"], id=63732108, key="launcher", effects=(("control", -3),),
            units=("wh3_main_ogr_veh_gnoblar_scraplauncher_0",),
            rules="A Gnoblar Scraplauncher guards the town. Nobody has persuaded the crew to stop practising."),
    replace(BY_KEY["coach"], id=63732109, key="retinue",
            effects=(("vampiric", 10), ("control", -5), ("order", -5)),
            rules="The Count’s servants travel with your armies. His coach remains with the garrison."),
    replace(BY_KEY["coach"], id=63732209, key="remains", name="The Black Coach’s Remains",
            group="The Eternal Vigil", effects=(("cleanse", -5), ("control", 5)),
            units=("wh_main_emp_cha_witch_hunter", "wh_main_emp_cha_warrior_priest_0", "wh3_dlc29_emp_cha_priest_of_ulric"),
            rules="Lords and Heroes recruited in this province gain Keepers of the Vigil. The priests and Witch Hunter defend the settlement."),
)

# Batch two. New phases never enter CA's search list.
WORKSHOP_IDLE = 5
ENDOWMENT = 3000
TITHE = 2500
CHALLENGE_WAIT = 3
WIND_CHANCE = 20
MAD_RESERVE = 10
MAD_MISCAST = 5
TRAINING = (5, 20)
LOCKSMITH = "ulu_skv_mon_locksmith"
MASQUE = "ulu_wef_inf_last_masque"
ECHOES = "ulu_wef_inf_spectral_wardancers"
WARDANCERS = ("wh_dlc05_wef_inf_wardancers_0",) * 2
DRYADS = ("wh_dlc05_wef_inf_dryads_0",)
LAST_DANCE = (WARDANCERS + ("wh_dlc05_wef_inf_wardancers_1",) * 2
              + ("wh_dlc05_wef_inf_waywatchers_0",) * 2 + DRYADS
              + ("wh_dlc05_wef_mon_treekin_0", "wh_dlc05_wef_mon_treeman_0", "wh_dlc05_wef_cha_spellsinger_life_0"))
PREPARATION = 5
ABOMINATION = "wh2_dlc16_skv_mon_hell_pit_abomination_ror_0"

# Give the crypt its own display order without changing shared diplomacy effects.
CRYPT_RELATIONS = {
    "crypt_empire": ("wh_main_sc_emp_empire", "Empire"),
    "crypt_bretonnia": ("wh_main_sc_brt_bretonnia", "Bretonnian"),
    "crypt_kislev": ("wh3_main_sc_ksl_kislev", "Kislev"),
}
EFFECTS.update({
    "skaven": ("wh3_main_effect_corruption_skaven_buildings_bad", REGION),
    "wind_chance": ("wh3_main_effect_winds_of_magic_increase_chance_mod", PROVINCE),
    "cathay": ("wh3_main_faction_political_diplomacy_mod_cathay", FACTION),
    **{key: ("ulu_" + key, FACTION) for key in CRYPT_RELATIONS},
    "bretonnia": ("wh_dlc05_faction_political_diplomacy_mod_bretonnia", FACTION),
    "vampiric_benefit": ("wh3_main_effect_corruption_vampiric_buildings", REGION),
    "spread": ("wh3_main_effect_corruption_vampiric_adjacent_provinces", "foreign_building_to_adjacent_province_unseen"),
    "art_rank": ("ulu_gunners", PROVINCE),
})
CORRUPTIONS = ("skaven", "vampiric", "tzeentch", "chaos", "khorne", "nurgle", "slaanesh")
for kind in CORRUPTIONS:
    EFFECTS.setdefault(kind, (f"wh3_main_effect_corruption_{kind}_buildings_bad", REGION))

FANATICS = ("wh_main_grn_inf_night_goblin_fanatics",)
SKINK = ("wh2_dlc12_lzd_inf_skink_red_crested_0",)
SKINK_CHIEF = "wh2_main_lzd_cha_skink_chief_0"
SOTEK_STAGES = ("sotek", "sotek2", "sotek3", "sotek4")
LOCATIONS += (
    Location(63732011, "pits", "Clan Moulder Breeding Pits", "Clan Moulder",
             "The blacksmith has been paid twice for the same set of iron bars.",
             "moulder_pits", 4000, 15, 5, "pits", (("skaven",6),("growth",40),("control",-10)),
             "Hire The Locksmith (Hell Pit Abomination) while you own the Pits. Two Rat Ogres and a Packmaster guard the pens. At 100 Skaven corruption every army outside a settlement in this province suffers at least 2% attrition per turn, even if normally immune.",
             ("wh2_main_skv_mon_rat_ogres",)*2 + ("wh2_dlc16_skv_cha_packmaster_0",)),
    Location(63732012, "caps", "Mad Cap Mushroom Caverns", "Mad Cap Growers",
             "The Night Goblin selling Mad Caps at the mouth of the cavern swears they’re perfectly safe.",
             "mushroom_caverns", 2500, 5, 5, "caps", (("wind_chance",WIND_CHANCE),("control",-5)),
             f"All armies in the province gain +20 Winds capacity and +20% miscast chance. +{WIND_CHANCE}% chance of stronger Winds, −5 Control. One unit of Night Goblins (Fanatics) guards the town. An event triggers at 4 population surplus.", FANATICS),
    Location(63732013, "roost", "The Moon Empress’s Roost", "Onyx Crowmen",
             "At sundown the watch counted the gargoyles on the governor’s roof.",
             "moon_roost", 3000, 10, 8, "roost", tuple((kind,2) for kind in CORRUPTIONS) + (("cathay",10),),
             "Grand Cathay can see armies in this region, including yours. +10 diplomatic relations with Grand Cathay. Enemy Hero action success chance −40% here. An enemy Hero in your territory gives a 3% chance of an event at the start of your turn, rising by 1% per additional Hero to 10%. A sack removes the Roost.",
             ("wh3_dlc24_cth_inf_onyx_crowmen",)*2),
    Location(63732014, "garden", "A Garden of Morr", "Keepers of the Black Gate",
             "This morning the priests of Morr received a complaint about an error in the burial register.",
             "morr_garden", 2500, 5, 5, "garden", (("vampiric",-10),),
             "Knights of Morr stand watch. The priests seal the local graves against Raise Dead and battle casualties. Vampire Counts instead gain 100 corpses per turn, +4 Vampiric corruption, +1 spread, 3 Grave Guard and −10 relations with the Empire, Kislev and Bretonnia.",
             ("wh2_dlc13_emp_cav_empire_knights_ror_1",)),
    Location(63732015, "sotek", "A Sacrificial Pit of Sotek", "Cult of Sotek",
             "The Skaven have sent an envoy to demand the return of their chieftain.",
             "sotek_pit", 2500, 10, 10, "sotek", (),
             "Each Skaven army defeated in this or an adjacent province provides a sacrifice. Each sacrifice removes 30 Skaven corruption in this province.", SKINK),
    Location(63732016, "workshop", "A Dwarfen Engineers’ Workshop", "Engineers’ Guild",
             "The guild expelled them for excessive innovation. They brought the prototype with them.",
             "engineers_workshop", 3000, 15, 5, "workshop", (("art_rank",4),),
             f"Artillery recruited in this province gains +4 ranks. New Lords grant their artillery +5% range and +10% reload skill. Artillery defending the settlement has double ammunition. The engineers demand a decision after {WORKSHOP_IDLE} turns without a completed artillery order in the province."),
    Location(63732017, "akshina", "An Akshina Safe House", "The Akshina",
             "An innkeeper has rented his best room to three men from Kislev. They paid for a year in advance and asked for a view of the road.",
             "akshina_house", 2000, 10, 8, "akshina", (),
             f"Expose enemy ambushes here and in neighbouring regions at turn start. Kislev sees your armies here. Your Lords in this province have a {TRAINING[0]}% chance of Assassin Training each turn, rising to {TRAINING[1]}% in a settlement. A successful enemy Hero action here or a sack closes the house."),
    Location(63732018, "manann", "A Temple of Manann", "Cult of Manann",
             "Before the tide turns, every master in the harbour brings a silver coin to the steps of the sea god.",
             "manann_temple", 2500, 5, 5, "port", (),
             "Your armies starting in this province gain +30% movement for the turn. Your armies ignore sea attrition in its coastal waters and adjoining seas, even from a False Beacon. A sack or loss of the port ends the blessing."),
    Location(63732019, "dragon", "A Blood Dragon’s Challenge", "Blood Dragons",
             "The knight has held the crossing since the death of the last Count. He was the last Count.",
             "dragon_challenge", 4 * 5000, 15, 5, "dragon", (),
             f"Your armies starting their turn in this region suffer −50% campaign movement range. In {CHALLENGE_WAIT} turns, an event will trigger if one of your Lords is in this region."),
    Location(63732020, "dancers", "A Troupe of Wardancers", "Asrai Wardancers",
             "A Shadowdancer leads the troupe through a battle yet to be fought. In the final act, they wear your colours.",
             "wardancers", 1500, 10, 8, "dancers", (),
             "Two Wardancers join the garrison. Your armies gain +40% ambush defence in this region. "
             "An event will trigger after the first defence or at the first warning of the End Times.", WARDANCERS),
)
BY_KEY.update({item.key: item for item in LOCATIONS})
OUTCOMES += (
    replace(BY_KEY["caps"], id=63732112, key="growers", effects=(("wind_chance",WIND_CHANCE*2),("control",-10)),
            units=FANATICS + ("wh_main_grn_inf_night_goblin_fanatics_1","wh_main_grn_cha_night_goblin_shaman"),
            rules=f"+40 Winds capacity, +40% miscast chance and +{WIND_CHANCE*2}% chance of stronger Winds in the province. New provincial spellcasters permanently gain A Taste for Mad Caps. Both kinds of Fanatics and a Night Goblin Shaman guard the caverns."),
    replace(BY_KEY["caps"], id=63732212, key="squigs", name="A Nasty Cave of Squigs", group="The Squig Pens",
            effects=(("growth",-30),("control",-5)), units=("wh_dlc06_grn_inf_squig_herd_0",)*5,
            rules="Five Squig Herds defend the town. The growers have fled and the mushrooms are gone. The Squigs ate the last of the props yesterday."),
    replace(BY_KEY["garden"], id=63732114, key="crypt",
            effects=(("vampiric_benefit",4),("spread",1)) + tuple((key,-10) for key in CRYPT_RELATIONS),
            units=GRAVE_GUARD, rules="Three Grave Guard watch the open gate. Add 100 corpses to the provincial pool each turn. +4 Vampiric corruption and +1 spread. −10 relations with the Empire, Kislev and Bretonnia."),
    *(replace(BY_KEY["sotek"], id=63731915+i*100, key=key,
              units=SKINK * min(i, 3) + ((SKINK_CHIEF,) if i == 4 else ()),
              rules=BY_KEY["sotek"].rules + (" Each adjacent province also loses 20 Skaven corruption." if i >= 3 else ""))
      for i, key in enumerate(SOTEK_STAGES[1:], 2)),
    replace(BY_KEY["workshop"], id=63732116, key="guild",
            rules="The engineers have settled here for good. Artillery recruited in this province gains +4 ranks. New Lords grant their artillery +5% range and +10% reload skill. Artillery defending this settlement has double ammunition."),
    replace(BY_KEY["dragon"], id=63732119, key="keep", name="Blood Dragon Keep", cost=4 * 1250, effects=(("vampiric",10),),
            units=("wh_dlc02_vmp_cav_blood_knights_0",),
            rules="A unit of Blood Knights guards the keep. Units recruited locally in this province keep +10% melee attack and melee defence."),
    replace(BY_KEY["dancers"], id=63732120, key="clearing", name="The Departed Clearing", group="Forest Spirits",
            story="A strip of your colours hangs from the old oak in the clearing. There was no oak there yesterday.",
            art="departed_clearing", units=DRYADS,
            rules="One unit of Dryads guards the clearing. 1% chance of an event each turn."),
    replace(BY_KEY["dancers"], id=63732220, key="last_dance", name="The Last Dance", group="The Masque of Loec",
            story="The Wardancers have returned in their hundreds. When asked how they intend to defend the settlement, "
                  "the Shadowdancer smiles. “You have already seen how this ends.”",
            art="last_dance", units=LAST_DANCE, rules="Prepare to defend the settlement against two armies."),
    replace(BY_KEY["dancers"], id=63732320, key="glade", name="The Glade of Remembrance", group="Forest Spirits",
            story="Every year the townsfolk tie fresh ribbons to the boughs. Every year they have to fetch a longer ladder.",
            art="glade_remembrance", units=WARDANCERS + DRYADS * 2,
            rules="Two Wardancers and two Dryads guard the Glade. +40% ambush defence in the region. "
                  "One Storm of Renewal in defence. Allows recruitment of Loec’s Last Masque."),
)


# Batch 3. The last two digits identify the original site for each outcome.
CASKGUARD = "ulu_dwf_inf_caskguard"
BELLRINGERS = "ulu_dwf_veh_bellringers"
RANGERS = ("wh_dlc06_dwf_inf_bugmans_rangers_0",) * 2
USHA = ("wh2_dlc09_tmb_mon_ushabti_0",) * 4 + ("wh2_dlc09_tmb_mon_ushabti_1",) * 2
EXHIBITS = ("wh2_dlc10_def_mon_feral_manticore_0", "wh2_main_def_mon_war_hydra", "wh2_main_lzd_mon_carnosaur_0")
EFFECTS.update({
    "gate": ("ulu_progress_receipts", REGION),
    "cask_income": ("ulu_progress_receipts", "region_to_region_own"),
    "skinks": ("wh2_main_faction_political_diplomacy_mod_technology_lizardmen", FACTION),
})
LOCATIONS += (
    Location(63732021, "cask", "A Forgotten Cask of Bugman’s XXXXXX", "The Cellar",
             "Behind a false wall the innkeeper has found an unopened cask. The Rangers outside have walked a very long way to see the brewer’s mark.",
             "bugmans_cask", 1000, 15, 3, "cask", (("cask_income", 200),),
             "End the turn with one of your Lords in this region to trigger an event next turn.", RANGERS),
    Location(63732022, "cairn", "A Slayer’s Last Stand", "The Unfinished Oath",
             "It took six oxen to shift the Ghorgon. Underneath was a single Dwarf, still holding his axe.",
             "slayer_cairn", 1500, 5, 10, "cairn", (),
             "Win a battle in this province to trigger an event.",
             ("wh_main_dwf_inf_slayers",) * 3),
    Location(63732023, "gyro", "A Stranded Dwarfen Gyrocopter", "The Bell Tower",
             "The village has lost a bell and gained an excellent lookout. The pilot is adamant that he can have her flying by teatime if someone lends him a spanner.",
             "stranded_gyro", 4000, 5, 10, "gyro", (),  # WH3 charges a quarter to demolish.
             "Reveals enemy armies in this region and adjacent regions. Two Gyrocopter Bombs when defending this settlement. Complete construction, an upgrade or repairs here, or end the turn with artillery in this region to trigger an event."),
    Location(63732024, "zoo", "The Abandoned Menagerie", "The Empty Ticket Booth",
             "The Beastmaster is missing. His beasts have eaten the ticket clerk. The queue now goes twice round the square.",
             "menagerie", 2000, 10, 5, "zoo", (("gate", 1200), ("growth", -40)),
             "A Feral Manticore, War Hydra and Feral Carnosaur guard the settlement. Below 0 Control there is a 10% chance of escape each turn, rising to 25% below −50.", EXHIBITS),
    Location(63732025, "loft", "The Pigeon Loft", "Imperial Pigeon Post",
             "The birds can carry a blackpowder charge across a battlefield. The engineer has yet to convince them that the return journey is unnecessary.",
             "pigeon_loft", 1500, 8, 5, "loft", (),
             "Three Pigeon Bombs on defence. New Heroes recruited in the province keep one extra bomb per battle. Each turn under siege the enemy takes 10% damage, with a 20% chance of hitting the main building for 25% instead. A sack closes the loft."),
    Location(63732026, "kitchen", "The Halfling’s Kitchen", "The Second Helping",
             "The cook has opened his doors to the wounded. Three Ogres have turned up with a splinter between them.",
             "halfling_kitchen", 1000, 5, 5, "kitchen", (),
             "+20 points of replenishment here. Start a turn here with a wounded army to roast one joint. Every third joint brings guests. Keep a farm or tavern open."),
    Location(63732027, "arrears", "The Unpaid Toll", "The Bridge Account",
             "The bridge was built eight centuries ago. The Dwarfs have brought the original invoice, a set of scales and a very long calculation of the interest.",
             "dwarf_toll", 2000, 15, 5, "arrears", (),
             "The collectors take 40% of regional building income until they have received 2,000 gold. Enemy armies starting here lose 50% movement range."),
    Location(63732028, "plaque", "A Misplaced Plaque of the Old Ones", "The Gilded Table",
             "A merchant has been serving lunch on a tablet of the Old Ones. The scholars have made an extraordinary discovery beneath a ring of gravy.",
             "misplaced_plaque", 1500, 10, 8, "plaque", (("research", 40),),
             "Each completed technology costs 10 relations with Lizardmen. On the third, a delegation of Skinks will want a word."),
    Location(63732029, "guardians", "The Sleeping Guardians", "The Sealed Crypt",
             "The statues were here before the walls. Every mason swears that yesterday they faced the desert.",
             "sleeping_guardians", 2500, 20, 4, "guardians", (),
             "Four Ushabti and two Ushabti (Great Bows) defend the walls. Survive an assault to wake the crypt. Tomb Kings gain +2 capacity for each type while the walls stand.", USHA),
    Location(63732030, "brood", "A Squig Infestation", "The Cattle Shed",
             "The farmer has lost two cows, a sheepdog and most of his floor. Whatever is under the boards has learnt to answer to the dog’s name.",
             "squig_infestation", 1000, 5, 5, "brood", (),
             "One brood hatches every two turns, up to three. Each eats 20 growth and deals 8% damage to a besieging army when released. Greenskins may recruit a herd or trade three for a Colossal Squig."),
)
BY_KEY.update({site.key: site for site in LOCATIONS})
OUTCOMES += (
    replace(BY_KEY["cask"], id=63732121, key="rest", name="Rangers’ Rest",
            rules="Two units of Bugman’s Rangers guard the inn. Allows recruitment of the Caskguard while you own Rangers’ Rest."),
    replace(BY_KEY["cairn"], id=63732122, key="oath", name="The Fulfilled Oath",
            group="The Slayer’s Cairn", rules="Enables local recruitment of Slayers in this province.",
            units=("wh2_dlc10_dwf_inf_giant_slayers",) * 3),
    replace(BY_KEY["gyro"], id=63732123, key="airfield", name="Gyrocopter Landing Ground",
            group="The Airfield", rules="Reveals enemy armies in this region and adjacent regions. Your armies in this province can call in two bombing runs per battle. Allows recruitment of The Bellringers."),
    replace(BY_KEY["kitchen"], id=63732126, key="regulars", name="The Halfling’s Kitchen",
            effects=(("growth", -30),), units=("wh3_main_ogr_inf_ogres_0",) * 3,
            rules="Three Ogre Bulls guard the inn. +20 points of replenishment here. Each further feast attracts a unit of Maneaters (Ogre Pistols). Select a Lord here to hire them."),
    replace(BY_KEY["arrears"], id=63732127, key="tollhouse", name="Dwarfen Tollhouse",
            units=("wh_main_dwf_inf_ironbreakers",) * 2 + ("wh_main_dwf_art_organ_gun",),
            rules="Enemy armies starting here lose 50% movement. Two Ironbreakers and an Organ Gun guard the bridge."),
    replace(BY_KEY["arrears"], id=63732227, key="bridge", name="Free Bridge", effects=(("income", 20),),
            rules="Your armies starting here gain +30% movement range."),
    replace(BY_KEY["plaque"], id=63732128, key="embassy", name="Skink Embassy",
            effects=(("skinks", 40),), units=("wh2_main_lzd_inf_chameleon_skinks_0",) * 2,
            rules="Two Chameleon Skinks guard the embassy."),
    replace(BY_KEY["plaque"], id=63732228, key="study", name="The Stolen Plaque",
            effects=(("research", 40), ("skinks", -60)), rules="The Skinks have very long memories."),
    replace(BY_KEY["guardians"], id=63732129, key="awake", name="The Awakened Guardians",
            units=USHA + ("wh2_dlc09_tmb_mon_tomb_scorpion_0",),
            rules="Six Ushabti and a Tomb Scorpion defend the walls and join sallies."),
    replace(BY_KEY["guardians"], id=63732229, key="silent", name="The Silent Crypt", units=(),
            rules="The statues wait for the walls to be restored or the besiegers to attack."),
)

# Locations 31–40. A numbered replacement always uses its discovery's art.
EFFECTS.update({
    "greenskins": ("wh_main_faction_political_diplomacy_mod_greenskins", FACTION),
    "clean_factions": ("ulu_untainted_friends", FACTION),
    "province_income": ("wh_main_effect_economy_gdp_mod_all", PROVINCE),
    "ivory": ("wh3_main_effect_region_resource_ivory_production", REGION),
    **{k: (f"wh_main_effect_region_resource_{k}_production", REGION)
       for k in ("animals", "furs", "salt", "wine", "iron", "marble", "medicine")},
    **{k: ("ulu_patron_" + k, FACTION) for k in ("sigmar", "lady", "ulric", "ursun")},
})
FLAGELLANT = ("wh_dlc04_emp_inf_flagellants_0",)
FERAL = "wh2_dlc15_grn_mon_wyvern_waaagh_0"
WYVERN = "ulu_grn_mon_crag_eater"
PATRONS = {
    "sigmar": ("Sigmar", "Reikland", "wh_main_emp_empire", "wh_main_emp_cav_reiksguard"),
    "lady": ("the Lady of the Lake", "Couronne", "wh_main_brt_bretonnia", "wh_main_brt_cav_grail_knights"),
    "ulric": ("Ulric", "Middenland", "wh_main_emp_middenland", "wh3_dlc29_emp_cav_knights_of_the_white_wolf"),
    "ursun": ("Ursun", "the Ice Court", "wh3_main_ksl_the_ice_court", "wh3_main_ksl_cav_war_bear_riders_1"),
}
LOCATIONS += (
    Location(63732031, "bell", "The Thirteenth Bell", "The Bellringers",
             "The bellringer has locked the tower and cut the rope. Tonight the bell rang again.",
             "thirteenth_bell", 1300 * 4, 13, 5, "bell", (),
             "Gain 13 gold per point of Skaven corruption and +13 Winds reserve in this province. Corruption rises or falls by 13 each turn. Each toll adds 5. Silence it at zero. At 100 the thirteenth toll hands the capital to the Skaven!"),
    Location(63732032, "prophet", "The Prophet of Doom", "The Last Congregation",
             "A preacher has persuaded hundreds of Flagellants that the world ends on Tuesday. The town has never been so well behaved.",
             "prophet_of_doom", 3000, 5, 8, "prophet", (("income", -25),),
             "Four Flagellants defend the town, six at −25 Control, eight at −50. Below zero the garrison is Unbreakable. Each defence restores 25 Control. At 100 Control with no corruption the prophet names the hour.", FLAGELLANT*4),
    Location(63732033, "nest", "A Wyvern’s Nest", "The Egg Watch",
             "The mother has gone. Three eggs remain warm.", "wyvern_nest", 2500, 15, 5, "nest", (),
             "Each victory here or in a neighbouring province hatches an egg. Each of the first two adds a Feral Wyvern, 3 Exotic Animals, −15 growth and −3 Control. The Orcs want the third."),
    Location(63732034, "tank", "A Stranded Steam Tank", "The Stranded Crew",
             "A Steam Tank is buried up to its boiler in mud. Its commander refuses to leave.",
             "stranded_tank", 3000, 25, 15, "tank", (("income", -30),),
             "Three Steam Cannon shots on defence. Enemies starting here lose 40% movement. End a turn here with two units of cavalry or chariots to shift the tank."),
    Location(63732035, "ice", "The Frozen Mammoth", "The Ice Cutters",
             "A War Mammoth lies perfectly preserved in the ice. The local shamans insist it’s asleep.",
             "frozen_mammoth", 2000, 20, 4, "ice", (("furs", 4), ("ivory", 2), ("salt", 2)),
             "The cutters earn 200 gold a turn. Your armies ignore snow attrition in the province. A battle here involving artillery will crack the ice."),
    Location(63732036, "range", "A Doom Diver Proving Ground", "Da Test Pilots",
             "The Goblins have painted a target on the far hillside. They are still arguing over which hillside.",
             "doom_divers", 3500, 10, 8, "range", (("growth", -20), ("greenskins", 20)),
             "All field armies in the province suffer 2% attrition through immunity. Your armies get two Doom Diver Strikes here, three for Greenskins. End a turn with artillery garrisoned in the settlement."),
    Location(63732037, "saint", "The Relic of Saint Someone", "The Custodians of the Hand",
             "Pilgrims flock to see a saint’s left hand. Three neighbouring chapels claim to have it too.",
             "saint_someone", 1500, 8, 5, "saint", (("control", 5),),
             "Gain 200 gold each turn. A visit from a non-player Empire, Bretonnian or Kislevite army brings a decision. Keep a religious building here."),
    Location(63732038, "field", "A Field of the Restless Dead", "The Night Watch",
             "The roll of the dead is read at dusk. Last night a voice in the field answered to its name.",
             "restless_field", 3000, 10, 10, "field", (("vampiric", 10),),
             "One regiment of Grave Guard joins the garrison each turn for four turns. On the fifth a Master Necromancer claims them. Only the Vampire Counts can keep them."),
    Location(63732039, "maw", "A Shrine to the Great Maw", "The Feast of Twelve",
             "A passing Ogre army left a stone mouth behind. The cooks have laid twelve places. There is only one guest.",
             "maw_shrine", 2500, 5, 10, "maw", (("growth", -40),),
             "Gain +50% post-battle loot in the province. Ogre armies starting here gain 15 Meat. Fill one place each turn, one more with a farm or pasture and another with an army in the province. Each feast heals your armies here.",
             ("wh3_main_ogr_inf_ironguts_0",)*2),
    Location(63732040, "market", "A Deserted Slave Market", "The Auctioneers’ Ledgers",
             "The auction blocks are empty, but the ledgers survive. Someone has torn out the last few pages.",
             "slave_market", 2000, 5, 15, "market", (("growth", 60), ("income", -20)),
             "Earn 10% of factionwide trade income at the start of your turn. Win a battle against Dark Elves or Chaos Dwarfs anywhere to find the last convoy. If both are extinct, end a Lord’s turn here.",
             ("wh_dlc04_emp_inf_free_company_militia_0",)*3),
)
BY_KEY.update({s.key: s for s in LOCATIONS[-10:]})


def variant(kind, n, key, **changes):
    src = BY_KEY[kind]
    return replace(src, id=src.id + n*100, key=key, **changes)


def chicks(n):
    return dict(units=(FERAL,)*n, effects=(("animals", 3*n), ("growth", -15*n), ("control", -3*n)))


OUTCOMES += (
    # Native demolition uses the building's price. 50 gold is the greatest
    # common divisor of both increments. No scripted surcharge or free click.
    *(variant("bell", n, f"bell{n}", cost=4 * (1300 + 50*n)) for n in range(1, 221)),
    variant("prophet", 1, "zeal", units=FLAGELLANT*6),
    variant("prophet", 2, "frenzy", units=FLAGELLANT*8),
    variant("prophet", 3, "order", name="Shrine to Order",
            effects=(("control", 5), ("cleanse", -5), ("province_income", 5), ("clean_factions", 10),
                     ("wine", 5), ("iron", 5), ("marble", 5), ("medicine", 5)),
            units=FLAGELLANT*4 + ("wh_main_emp_cha_warrior_priest_0",),
            rules="A Warrior Priest of Sigmar and four Flagellants keep watch. The end of the world has been postponed."),
    variant("nest", 1, "chick", **chicks(1)),
    variant("nest", 2, "pair", **chicks(2)),
    variant("nest", 3, "eyrie", name="The Wyvern Eyrie", **chicks(2),
            rules="Flying units recruited locally gain +25% charge bonus. Lords recruited here grant +20% Speed to flying units in their army."),
    variant("nest", 4, "roosted", name="The Orcs’ Pick", **chicks(2),
            rules="Two Wyverns guard the nest. The Crag-Eater is available through Regiments of Renown."),
    variant("tank", 1, "blockhouse", name="The Iron Blockhouse", effects=(), units=("wh_main_emp_veh_steam_tank",),
            rules="Three Steam Cannon shots and +50% ammunition on defence. Enemies starting here lose 40% movement."),
    variant("ice", 1, "thaw", name="Mammoth Graveyard", effects=(), units=("wh_dlc08_nor_mon_war_mammoth_1",),
            rules="Your armies ignore snow attrition in the province. Local recruits gain +10 Leadership. New Lords grant Immune to Psychology and +5 Bonus vs. Large to their army."),
    variant("range", 1, "waaagh", name="Long Range Waaagh!",
            effects=(("growth", -20), ("greenskins", 30), ("control", -10), ("province_income", -5)),
            units=("wh_main_grn_art_doom_diver_catapult", "wh_main_grn_art_goblin_rock_lobber",
                   "wh_main_emp_art_helstorm_rocket_battery", "wh_main_dwf_art_organ_gun"),
            rules="All field armies take 4% attrition through immunity. Keep Doom Diver Strikes. Artillery recruited locally gains +20% ammunition. New Lords grant their artillery +5% range, +10% missile damage and +30% explosive damage."),
    *(variant("saint", n, patron, name="Relic of " + god, effects=(("control", 5), (patron, 5)), units=(unit,),
              rules=f"200 gold each turn and a cavalry guard from {faction} while a religious building remains.")
      for n, (patron, (god, faction, _, unit)) in enumerate(PATRONS.items(), 1)),
    *(variant("field", n, f"field{n}", units=GRAVE_GUARD[:1]*n) for n in range(1, 5)),
    variant("field", 5, "barrow", name="The Graveyard of the Guard", effects=(), units=GRAVE_GUARD[:1]*4,
            rules="Four regiments of Grave Guard have answered the roll. They will never miss another muster."),
    variant("maw", 1, "feast", units=BY_KEY["maw"].units + ("wh3_main_ogr_mon_stonehorn_0",)),
    variant("market", 1, "quarter", name="Freedmen’s Quarter", effects=(("growth", 60), ("income", 30), ("control", 8)),
            rules="Three companies of militia patrol the market. The auctioneer’s bell now calls the muster."),
)

# The refugee community is frozen at discovery. The same rows drive the choice,
# recruitment rights, charter buildings and the Lua mapping of subcultures.


class Community(NamedTuple):
    race: str
    people: str
    regiment: str
    title: str
    defenders: str
    label: str
    benefit: str
    effects: tuple = ()


COMMUNITIES = {
    "emp": Community("wh_main_sc_emp_empire", "Empire", "wh_dlc04_emp_inf_sigmars_sons_0", "Sigmar’s Sons",
                     "wh_main_emp_inf_handgunners", "Handgunners", "+2 local recruitment slots and +3 infantry recruit ranks.",
                     (("levy", 2), ("foot", 3))),
    "brt": Community("wh_main_sc_brt_bretonnia", "Bretonnian", "wh_pro04_brt_inf_foot_squires_ror_0", "Beastslayers of Bastonne",
                     "wh_main_brt_cav_knights_of_the_realm", "Knights of the Realm", "−30% cavalry upkeep here and +3 cavalry recruit ranks.",
                     (("horse", 3),)),
    "ksl": Community("wh3_main_sc_ksl_kislev", "Kislevite", "wh3_twa10_ksl_inf_armoured_kossars_ror", "The Watchmen in the Night",
                     "wh3_main_ksl_inf_armoured_kossars_0", "Armoured Kossars", "Your armies ignore snow attrition and gain +15% casualty replenishment."),
    "cth": Community("wh3_main_sc_cth_cathay", "Cathayan", "wh3_twa10_cth_inf_peasant_archers_ror", "Bandits of the Silver Road",
                     "wh3_main_cth_inf_jade_warriors_0", "Jade Warriors", "Produce 8 each of Medicinal Plants, Dyes and Spices per turn.",
                     (("medicine", 8), ("dyes", 8), ("spices", 8))),
    "dwf": Community("wh_main_sc_dwf_dwarfs", "Dwarf", "wh_dlc06_dwf_inf_old_grumblers_0", "The Grumbling Guard",
                     "wh_main_dwf_inf_longbeards", "Longbeards", "−40% construction cost and −1 construction turn, minimum one turn.",
                     (("stone", -40), ("time", -1))),
    "hef": Community("wh2_main_sc_hef_high_elves", "High Elf", "wh2_dlc10_hef_inf_the_storm_riders_ror_0", "The Storm Riders",
                     "wh2_main_hef_inf_lothern_sea_guard_0", "Lothern Sea Guard", "+30 Winds of Magic reserve capacity and +5 spellcaster recruit ranks."),
    "def": Community("wh2_main_sc_def_dark_elves", "Dark Elf", "wh2_dlc10_def_inf_the_bolt_fiends_ror_0", "The Bolt-fiends",
                     "wh2_main_def_inf_darkshards_0", "Darkshards", "local missile infantry gain +20% base missile damage. Heroes recruited here grant Poison Attacks to missile infantry in their army while embedded."),
    "wef": Community("wh_dlc05_sc_wef_wood_elves", "Wood Elf", "wh_pro04_wef_inf_eternal_guard_ror_0", "Winterheart Guard",
                     "wh_dlc05_wef_inf_eternal_guard_0", "Eternal Guard", "local missile infantry gain +20% ammunition. Heroes recruited here grant Stalk and Vanguard Deployment to missile infantry in their army while embedded."),
    "lzd": Community("wh2_main_sc_lzd_lizardmen", "Lizardmen", "wh2_dlc12_lzd_inf_skink_red_crested_ror_0", "Cohort of Sotek",
                     SKINK[0], "Red Crested Skinks", "+8 Untainted. Your armies ignore mountain and swamp attrition.", (("cleanse", -8),)),
}
EFFECTS.update({
    "bill": ("ulu_progress_bill", REGION),
    "stone": ("wh_main_effect_building_construction_cost_mod_all", "foreign_building_to_region_own_provincewide"),
    "time": ("wh3_main_effect_building_construction_time_add_mod_all", "foreign_building_to_region_own_provincewide"),
    "levy": ("wh_main_effect_force_army_campaign_recruitment_points", PROVINCE),
    "horse": ("ulu_horse_rank", PROVINCE), "foot": ("ulu_foot_rank", PROVINCE),
    "witch": ("wh_main_effect_agent_cap_increase_spy_witch_hunter", FACTION),
    "ruinous": ("ulu_ruinous_friends", FACTION),
    **{k: (f"wh_main_effect_region_resource_{k}_production", REGION) for k in ("dyes", "spices")},
})
PILGRIMS = ("wh_dlc07_brt_inf_battle_pilgrims_0",)*3 + ("wh_dlc07_brt_inf_grail_reliquae_0",)
LOCATIONS += (
    Location(63732041, "pilgrims", "A Pilgrims’ Encampment", "A Splinter of the Lance",
             "Six men swear they saw the knight break his lance. Three hundred have arrived to venerate the splinter. The baker would like a word.",
             "pilgrims", 1000, 8, 10, "pilgrims", (("bill", 100), ("cleanse", -2), ("bretonnia", 10)),
             "Feeding 3 Battle Pilgrims and a Grail Reliquae costs 100 gold per turn. Defend the town or have Grail Knights end a later turn here to consecrate a chapel.", PILGRIMS),
    Location(63732042, "cauldron", "An Abandoned Plague Cauldron", "The Last Ladle",
             "The last victim was buried a week ago. Somebody still comes every night to stir the pot.",
             "cauldron", 1200, 5, 15, "cauldron", (("nurgle", 8),),
             "Your armies here resist hostile plagues. −40 growth, or +100 Infections per turn for Nurgle instead. Triple weight when Nurgle picks an eligible province to return to. Decide the brew’s fate at 50 Nurgle corruption."),
    Location(63732043, "pit", "A Greenskin Fightin’ Pit", "Who’s Next?",
             "The governor banned pit fighting. The Black Orcs have rechristened it infantry training.",
             "pit", 1000, 5, 12, "pit", (("control", -6), ("growth", -20)),
             "Melee infantry recruited locally gain +2 ranks, or +5 for every third unit. The first champion grants one extra slot for Krimson Killerz. New Lords grant Frenzy to melee infantry in their army. New Heroes gain Frenzy themselves.",
             ("wh_main_grn_inf_black_orcs",)*2),
    Location(63732044, "residence", "A Burnt-out Witch Hunter’s Residence", "The Last Three Names",
             "Under the floorboards a clerk finds the Witch Hunter’s register. The last entry is in a different hand. It names the Witch Hunter.",
             "residence", 1000, 10, 15, "residence", (),
             "One corruption rises by 5 a turn. Enemy Hero actions suffer −30% success and all armies suffer −1 Stealth in this province. End a turn here with an unembedded Hero for 4,000 XP and the case."),
    Location(63732045, "burrow", "A Skaven Burrow Collapse", "Scratching at the Bricks",
             "The surveyor assured us the tunnels ran for barely a mile. His assistant has just come up through a bakery three towns away.",
             "burrow", 1200, 5, 15, "burrow", (("skaven", 5),),
             "Your armies starting here gain +40% movement. −40% ambush defence here. Each Under-City destroyed in your lands adds 30 local Skaven corruption and exposes another if present. At 100 the tunnels erupt."),
    Location(63732046, "refugees", "A Refugee Quarter", "A Street of Their Own",
             "Beneath the gate hang hundreds of keys. The towns they came from are ash.",
             "refugees", 800, 5, 12, "refugees", (("bill", 150), ("growth", 80)),
             "Housing costs 150 gold a turn. Upgrade the settlement or resettle a neighbouring ruin to decide the refugees’ future. A fully developed town decides immediately."),
    Location(63732047, "warshrine", "A Deserted Chaos Warshrine", "It Knows Your Name",
             "The bearers are dead. Whatever they were talking to is still answering prayers.",
             "warshrine", 1500, 15, 12, "warshrine", (("chaos", 8),),
             "Enemy armies here suffer 10% attrition each turn. Destroy three enemy field armies anywhere, then end a turn here with the Lord who will answer the shrine."),
)
BY_KEY.update({s.key: s for s in LOCATIONS[-7:]})
OUTCOMES += (
    variant("pilgrims", 1, "chapel", name="Grail Chapel", units=PILGRIMS + ("wh_main_brt_cav_grail_knights",),
            rules="The pilgrims still cost 100 gold a turn. Cavalry recruited locally gain +30% charge bonus. New Lords grant Magical Attacks to cavalry in their army. Bretonnia gains 2 Chivalry per turn."),
    variant("cauldron", 1, "hospital", name="Plague Hospital", effects=(),
            rules="Your armies and settlements in this province are protected from hostile plagues. The extra risk of a Nurgle return has ended."),
    variant("cauldron", 2, "strain", name="The Grandfather’s Stockpot",
            rules="Your armies are protected. Enemy armies suffer 10% disease attrition in this province. Triple weight for a Nurgle return. −40 growth, or +200 Infections per turn for Nurgle instead."),
    variant("residence", 1, "chapter", name="Witch Hunters’ Chapter House", effects=(("witch", 1),),
            rules="−8 of the recorded corruption per turn. The chapter wounds the nearest lone enemy Hero in the province for five turns each turn. −30% enemy Hero action success and −1 Stealth for all armies here."),
    *(variant("refugees", i, "charter_"+k, name=c.people+" Quarter", effects=(("growth", 80),)+c.effects,
              units=(c.defenders,)*2, rules="Charter benefits apply throughout the province. "+c.benefit[0].upper()+c.benefit[1:])
      for i,(k,c) in enumerate(COMMUNITIES.items(), 1)),
    variant("warshrine", 1, "consecrated", name="Consecrated Warshrine", effects=(("chaos", 20), ("ruinous", 10)),
            units=("wh3_dlc20_chs_mon_warshrine",), rules="Enemy armies here suffer 10% attrition each turn. +10 relations with Chaos-aligned factions."),
)

# Travellers and curiosities. Only the search date and a vacant slot matter.
EFFECTS["dawi_zharr"] = ("wh3_dlc23_faction_political_diplomacy_mod_chaos_dwarfs", FACTION)
HARPY = "wh2_main_def_inf_harpies"
HORN = "wh_main_chs_art_hellcannon"
FIREWORKS = ("wh_main_emp_art_great_cannon",)*2
HORRORS = ("wh3_main_tze_inf_blue_horrors_0", "wh3_main_tze_inf_pink_horrors_0", "wh3_main_tze_inf_pink_horrors_1")
KNIGHT, JUDY, LUNA = "ulu_black_grail_knight", "ulu_judy", "ulu_luna"
ANVIL = (("control", -2), ("province_income", -10))
RIDDLE = (("tzeentch", 10), ("control", -5))
LOCATIONS += (
    Location(63732048, "giant", "The Sleeping Giant", "The King’s Highway",
             "Six villages have sent men to clear the road. The men have sent back for a longer stick.",
             "giant", 1000, 8, 5, "anywhere", (("growth", -20),),
             "All armies starting here lose 25% movement. The Giant defends the town. Each turn there is a 5% chance he wakes up.", ("wh_main_grn_mon_giant",)),
    Location(63732049, "renderers", "The Troll-Fat Renderers", "Waste Nothing",
             "A pound of flesh makes a pound of fat. By morning the leg is whole again. The butcher has ordered a second vat.",
             "renderers", 1200, 10, 5, "anywhere", (("growth", -30),),
             "Every army in this province gains Regeneration and 25% weakness to fire while here. Each turn there is a 3% chance the Trolls come looking for their legs."),
    Location(63732050, "cellars", "Blackpowder Cellars", "A Particularly Loud Goodbye",
             "The powder runs the full length of the high street. So, unfortunately, does the fuse.",
             "cellars", 1000, 8, 6, "anywhere", (("price", 5),),
             "Two Great Cannons guard the town. Defenders get double ammunition. A sack sets off the stores. Razing the town destroys the razing army.", FIREWORKS),
    Location(63732051, "waystone", "A Cracked Waystone", "A Fracture in the Vortex",
             "The crack widens every winter. Today the rain fell upwards and vanished into it.",
             "waystone", 1100, 12, 5, "anywhere", (("cleanse", -10),),
             "All armies in the province lose 30 Winds of Magic reserve capacity. Start a later turn with no corruption here to decide the stone’s fate."),
    Location(63732052, "curios", "The Gnoblar Curiosity Market", "Strictly No Refunds",
             "One stall sells left boots. The next sells right boots. A third offers to find the missing feet.",
             "curios", 800, 5, 6, "anywhere", (("bill", 200),),
             "Pay 200 gold per turn for three kinds of goods and a magical item every five turns. The third item brings a dilemma."),
    Location(63732053, "gallows", "The Gallows Tree", "The Hanging Judge",
             "Only the crows can remember the last time the judge took off his black cap.",
             "gallows", 1200, 5, 6, "anywhere", (("control", 15), ("growth", -40), ("vampiric", 20)),
             "Friendly armies gain 10% ambush success in this province. At 50 Control the hangman will need new instructions."),
    Location(63732054, "runaway", "A Runaway Hellcannon", "Off the Chain",
             "The first chain snapped on Tuesday. The second was bitten clean through. The smith refuses to discuss the third.",
             "runaway", 1500, 15, 4, "anywhere", (("control", -5), ("chaos", 5), ("dawi_zharr", -5)),
             "A Hellcannon defends the town. The chains have a 2% chance of breaking each turn, rising by one percentage point per defensive battle.", (HORN,)),
    Location(63732055, "anvil", "The Anvil That Hammers Itself", "The Smith’s Due",
             "The guild has brought a complaint against the new smith. Its chief objection is that there isn’t one.",
             "anvil", 1000, 25, 4, "anywhere", ANVIL,
             "Units recruited locally in this province gain +10 armour and +10% base weapon damage permanently. The guild will call after ten units."),
    Location(63732056, "harpies", "The Harpy Roost", "A Growing Flock",
             "The watch can tell how long a siege will last by counting the nests. They no longer bother counting the enemy.",
             "harpies", 1000, 5, 5, "anywhere", (("income", -10),),
             "Besiegers suffer 8% attrition each turn even with immunity. Each successful defence attracts another flock, up to six.", (HARPY,)*3),
    Location(63732057, "door", "Door Without a Wall", "A Draught from Somewhere",
             "A locksmith walked round the back and knocked. From the other side, someone knocked back.",
             "door", 1200, 30, 4, "anywhere", (("research", 20), ("tzeentch", 5), ("control", -5)),
             "End a turn here with a Hero outside an army to investigate the Door."),
    Location(63732058, "blackgrail", "The Black Grail Knight", "Keeper of the Road",
             "He vowed that none should pass. The carters have taken him at his word and the bridge is growing moss.",
             "blackgrail", 1800, 15, 5, "anywhere", (("province_income", -50),),
             "All armies starting in this province lose half their movement. After ten peaceful turns in the province, the Knight challenges a Lord garrisoned here.", (KNIGHT,)),
    Location(63732059, "riddle", "A Bickering of Horrors", "A Riddle in Nine Parts",
             "They agree on the answer. They have spent the last century arguing over which question it belongs to.",
             "riddle", 1000, 10, 6, "anywhere", RIDDLE,
             "Friendly armies gain +20 Winds reserve capacity and +20% recharge in this province. Your next technology will give the Horrors an idea."),
    Location(63732060, "inn", "The Storyteller and the Daemon", "Another Round",
             "Judy and Luna are still swapping tales. The Witch Hunter has gone home with a headache and the inn refuses to catch fire.",
             "inn", 1000, 5, 4, "anywhere", (("research", 5), ("province_income", 5)),
             "Judy and Luna defend the inn. Last night’s story gives between −15 and +15 Control, rolled afresh each turn.", (JUDY, LUNA)),
)
BY_KEY.update({s.key: s for s in LOCATIONS[-13:]})
OUTCOMES += (
    variant("giant", 1, "fed", name="The Well-Fed Giant", story="He has agreed to sleep in the field beside the road. The field was full of turnips this morning."),
    variant("renderers", 1, "kettles", name="The Licensed Renderers", story="The cooks of Altdorf have gone home empty-handed. The vats are still bubbling."),
    variant("waystone", 1, "restored", name="A Restored Waystone", effects=(("cleanse", -15),), story="The rain has started falling in the usual direction."),
    variant("waystone", 2, "fissure", name="A Magical Fissure", effects=(), story="Every morning a different colour leaks out of the earth."),
    variant("curios", 1, "emporium", name="The Gnoblar Emporium", effects=(("bill", 300),), story="The little fellows have taken a lease. On closer inspection it appears to be the town charter."),
    variant("gallows", 1, "haunted", name="The Haunted Gallows", effects=(("vampiric", 20),),
            units=("wh_main_vmp_inf_cairn_wraiths",)*3+("wh_main_vmp_cav_hexwraiths",)*2, story="The ropes hang empty. The road beneath them is crowded."),
    variant("runaway", 1, "chained", name="The Chained Hellcannon", effects=BY_KEY["runaway"].effects+(("bill", 50),), story="Each morning the smith counts the links. Each evening he replaces one."),
    variant("anvil", 1, "smiths", name="The Chartered Anvil", effects=ANVIL+(("bill", 100),), story="The guild now employs seven men to watch the Anvil work.",
            rules="Pay the smiths 100 gold each turn. Local recruits keep +10 armour and +10% base weapon damage."),
    *(variant("harpies", n-3, "harpies"+str(n), name="The Harpy Roost", units=(HARPY,)*n) for n in range(4,7)),
    variant("door", 1, "sealed", name="The Sealed Threshold", effects=(("cleanse", -5),), story="Nobody has disturbed the wax. There are fresh fingerprints on the inside."),
    variant("door", 2, "untouched", name="Door Without a Wall", story="A notice advises travellers to go round. For once they do."),
    variant("blackgrail", 1, "challenge_road", name="The Knight’s Challenge", units=(), story="After ten turns without a challenger he has ridden up to the gates to demand satisfaction."),
    variant("blackgrail", 2, "blackgrave", name="The Black Grail Knight’s Grave", effects=(("control", 2), ("cleanse", -10)),
            units=("wh_main_brt_cav_grail_knights","wh_dlc07_brt_inf_grail_reliquae_0"), story="Even in death he watches the crossing. Every traveller leaves a stone."),
    variant("riddle", 1, "befuddled", name="Cave of Befuddlement", effects=RIDDLE+(("research", 10),), units=HORRORS, story="They have gone back to their cave. The argument can be heard from the town square."),
)

# Worldwide discoveries. As with the older sites, the removal price in the UI
# is one quarter of the cost stored in the building record.
WAGONS = ("wh2_dlc15_grn_veh_snotling_pump_wagon_0",) * 3
GOR_GUARD = ("wh3_dlc26_bst_inf_khorngors", "wh3_dlc25_bst_inf_pestigors",
             "wh3_dlc24_bst_inf_tzaangors", "wh3_dlc27_bst_inf_slaangors")
TRAM = "ulu_emp_veh_last_tram"
LAPS = "ulu_grn_veh_last_lap"
WITNESSES = "ulu_bst_inf_witnesses"
GOAT = "ulu_unslain_goat"
EFFECTS.update({
    "supplies": ("wh3_main_effect_building_settlement_initial_supply_points", REGION),
    "recovery": ("wh_main_effect_character_wound_recovery_time_mod", FACTION),
    "trinkets": ("wh_main_effect_character_mod_ancillary_drop", FACTION),
    "build_time": ("wh2_main_effect_building_construction_time_mod_all", PROVINCE),
})
LOCATIONS += (
    Location(63732061, "footprint", "Gork’s Footprint", "A Very Large Boot",
             "The surveyor has found the missing road. It runs the length of the big toe.",
             "footprint", 6000, 10, 4, "anywhere", (("growth", -30), ("greenskins", 15)),
             "One Foot of Gork per battle in this province. Each turn Gork may stamp again (3%) or Mork may flatten the town (1%)."),
    Location(63732062, "pocket", "A Pocket of Stolen Time", "Borrowed Hours",
             "The builders finished the hall on Tuesday. Next week they intend to start on the foundations.",
             "pocket", 4000, 15, 3, "anywhere", (("growth", 100), ("build_time", -50)),
             "Time runs forwards or backwards. An arriving friendly spellcaster collapses the pocket, gains a spell and is wounded."),
    Location(63732063, "derby", "Da Great Snotling Derby", "The Short Cut",
             "The stewards have marked out the course in whitewash. It passes through the bakery twice.",
             "derby", 4000, 5, 4, "anywhere", (("control", -5), ("income", -10)),
             "Cavalry and chariots recruited locally gain +25% charge bonus. New Lords grant +20% Speed to cavalry and chariots in their army. One building takes 25% damage every five turns. The third race triggers a dilemma.", WAGONS),
    Location(63732064, "glass", "The Black Glass of Ulgu", "The Other Company",
             "Yesterday the watch saluted its reflection. This morning the reflection was still on parade.",
             "glass", 8000, 20, 3, "anywhere", (),
             "End a turn with an army inside the settlement. The glass copies up to three regiments at a time. Watch the reserve."),
    Location(63732065, "strongbox", "The Insatiable Strongbox", "The Quartermaster’s Pet",
             "There are two keys. One opens the lock. The other is for prising its jaws apart.",
             "strongbox", 4000, 10, 3, "anywhere", (("control", -3), ("chaos", 5), ("trinkets", 25)),
             "Salvage magical items. The box returns a rare item at five, ten and fifteen, then demands an answer."),
    Location(63732066, "colours", "The Cairn of Lost Colours", "The Last Muster",
             "No two of these standards flew over the same field. Each has been brought home by the last man of his company.",
             "colours", 4000, 10, 4, "anywhere", (),
             "Every field army you lose in battle adds a standard, wherever it fought. Each gives +1 provincial recruit rank, up to +5."),
    Location(63732067, "sawbones", "The Wandering Ogre Sawbones", "Spare Parts",
             "The patient asked if he would walk again. The surgeon asked how many legs he would like.",
             "sawbones", 6000, 15, 4, "anywhere", (("recovery", -2), ("growth", -20)),
             "Each recovering Lord or Hero has a 50% chance of a permanent operation. The surgeon never operates twice on the same patient.",
             ("wh3_main_ogr_inf_maneaters_0",) + ("wh3_main_ogr_inf_ogres_0",)*2),
    Location(63732068, "altar", "The Altar of the Unslain Goat", "A Matter of Precedence",
             "The intended sacrifice is wearing the high priest’s helmet. The priest and his assistants are dead. Nobody has volunteered to fetch it.",
             "altar", 8000, 8, 4, "anywhere", (("cleanse", -5),),
             "The first Lord you send into the settlement acquires a transferable follower. Six victories bring the matter before the general staff."),
    Location(63732069, "ribs", "The Ribcage of Something Enormous", "Eight Good Reasons",
             "The town has eight arches and no mason. Lightning struck the first last night. The other seven answered.",
             "ribs", 12000, 5, 3, "anywhere", (("animals", 8), ("supplies", 2000)),
             "Eight ribs give the defenders +40 armour and 2,000 supplies. Bring a Lord into the settlement to investigate."),
    Location(63732070, "chains", "A Tempest in Chains", "The Last Link",
             "The smith has been paid to replace the chains. He would like to know who is going to hold the other end.",
             "chains", 8000, 25, 3, "anywhere", (),
             "At Tempestuous Winds the chains break. A Storm of Magic strikes every army for ten turns and permanently changes the Winds."),
)
BY_KEY.update({s.key: s for s in LOCATIONS[-10:]})
OUTCOMES += (
    variant("footprint", 1, "tracks", name="Gork’s Footprints", effects=(("greenskins", 15),),
            story="It was the other foot. The surveyor has asked for a longer chain."),
    variant("footprint", 2, "footsie", name="Shrine to the Footsie WAAAGH!", effects=(("greenskins", 30),),
            story="The argument over whose foot was bigger is over. So is most of the town.",
            units=("wh_main_grn_inf_savage_orcs",)*3),
    variant("pocket", 1, "rewound", effects=(("growth", -50), ("build_time", 50), ("recovery", -2))),
    variant("derby", 1, "racing", name="Da Never-Endin’ Derby", effects=(("income", -10),),
            story="A fourth lap has been announced. The baker has moved.",
            rules="The races continue every five turns. The faction can recruit Da Last Lap Ladz. New cavalry and chariots keep +25% charge bonus and new Lords grant them +20% Speed."),
    variant("derby", 2, "circuit", name="A Proper Circuit", story="A stone wall now separates the course from the bakery.",
            rules="Cavalry and chariots recruited locally gain +50% charge bonus. New Lords grant +40% Speed to cavalry and chariots in their army."),
    variant("strongbox", 1, "feeding", name="The Ravenous Strongbox", effects=(("control", -3), ("chaos", 15), ("trinkets", 25))),
    variant("altar", 1, "goatshrine", name="Shrine of the Unslain Goat", units=GOR_GUARD,
            story="Four rival congregations have agreed on precisely one point. No one is to touch the goat."),
    variant("ribs", 1, "bones", name="The Bones of the Storm", cost=60000,
            effects=(("animals", 10),) + tuple((k, 5) for k in ("chaos", "khorne", "nurgle", "slaanesh", "tzeentch")),
            story="A Dragon Ogre Shaggoth lay here. Every thunderclap sets the bones humming.",
            rules="Local recruits keep +24 armour. Defenders have +40 armour. All armies in the province gain three uses of Chain Lightning per battle."),
    variant("chains", 1, "unchained", name="The Broken Chains", story="One end is still bolted to the rock. The other has not been seen since."),
)

WRECK_INCOME = 200
EFFECTS["idols"] = ("wh2_main_effect_region_resource_gold_idols_production", REGION)
WRECK = Location(
    63732071, "wreck", "The Wretched Wreck", "High and Dry",
    "The remains of a great galleon of the Vampire Coast lie astride the road. The ground beneath her is "
    "perpetually sodden and, at night, the crashing of waves can be heard for miles. Her crew have complained "
    "repeatedly about the lack of a suitable harbour.",
    "wretched_wreck", 4000, 5, 4, "anywhere",
    (("growth", 30), ("idols", 5)),
    "Grants line of sight over this province to all Vampire Coast factions.",
    ("wh2_dlc11_cst_inf_zombie_gunnery_mob_0",) * 2,
)
LOCATIONS += (WRECK,)
BY_KEY[WRECK.key] = WRECK
