"""Progression, equipment and skills for the Unslain Goat."""
from locations import GOAT
from air_support import CHAR, ARMY, TRAITS

REGION = "character_to_region_own"
PROVINCE = "character_to_province_own"
MASS = "wh3_main_effect_character_stat_unit_mass_percentage_mod"
S = "wh_main_effect_character_stat_"
F = "wh_main_effect_force_stat_"
A = "wh_main_effect_attribute_enable_"
CAM = "wh_main_effect_force_all_campaign_"
WIND = "wh3_main_effect_winds_of_magic_pool_cap"
WOUND = "wh_main_effect_character_wound_recovery_time_mod"
REGEN = "wh2_main_effect_ability_enable_regeneration"
POISON = S+"enable_poison_attacks"
XP = "wh3_dlc20_effect_xp_gain_all_units"
CHAMP = "wh2_main_effect_agent_action_enable_champion_"
ACTIONS = ("hinder_agent_wound","hinder_army_block_army","hinder_settlement_damage_building",
           "hinder_army_assault_units","hinder_army_hinder_replenishment")

def personal(stat,n):
    return S+stat,CHAR,n

def force(stat,n):
    return F+stat,ARMY,n

def mass(n):
    return MASS,CHAR,n

def enable(name):
    return "ulu_enable_"+name,CHAR,1

def mark(god):
    return "wh3_main_effect_corruption_"+god+"_characters",REGION,5

PROMOTIONS = [
    force("leadership",5), (CAM+"movement_range",ARMY,5), force("melee_defence",5),
    (A+"immune_to_psychology",ARMY,1), force("weapon_strength",10), force("physical_resistance",10)]
RANKS = ("Regimental Mascot","Lance Corporal","Sergeant","Sergeant Major","Lieutenant","Colonel","General")
OPERATIONS = [
    ("Troll Heart", [(REGEN,CHAR,1),personal("fire_resistance",-25)]),
    ("Rhinox Bones", [personal("armour",30),mass(50)]),
    ("Wyvern Glands", [(POISON,CHAR,1),personal("speed",15)]),
    ("Ogre Stomach", [("wh3_main_effect_attrition_immunity_all_except_plague",ARMY,1),
                       ("wh2_dlc16_effect_attrition_immunity_plague",ARMY,1),(CAM+"upkeep",ARMY,10)]),
    ("Mechanical Arm", [personal("ap_damage",40),personal("melee_defence",-5)]),
    ("Squig Leg", [personal("speed",40),personal("melee_defence",-10)]),
    ("Third Lung", [("wh2_dlc10_effect_attribute_enable_perfect_vigour",CHAR,1)]),
    ("Something Extra", [personal("unit_health",20),personal("weapon_strength",10),mark("chaos")]),
    ("Spider Eyes", [("wh_main_effect_character_line_of_sight_mod",CHAR,30),
                     ("wh_main_effect_force_army_campaign_ambush_defence_success_chance",ARMY,10),
                     ("wh_main_effect_public_order_base",PROVINCE,-5)]),
    ("Dragon Skin", [personal("armour",30),personal("missile_resistance",10),personal("speed",-30)]),
]
TRAITS.update({"ulu_operation_"+str(i):(name,"The Sawbones has signed the stitches.",effects)
               for i,(name,effects) in enumerate(OPERATIONS,1)})
TRAITS.update({
    "ulu_outside": ("Outside of Time","The last hour is still in there somewhere.",[("ulu_dance_charge",ARMY,1)]),
    "ulu_commission": ("An Unfortunate Matter of Seniority","The regulations are quite clear. The goat is the senior officer present.",
                       PROMOTIONS+[("wh2_main_effect_grant_immortality_hero",CHAR,1)]),
})

ITEMS = {
    "ulu_mascot": ("The Unslain Goat","general","altar","Salutes are to be given before offering it a biscuit.",[]),
    "ulu_goat_helmet": ("The Helmet of Its Former Owner","armour","helmet","A remarkably good fit.",[personal("armour",20),personal("melee_defence",10)]),
    "ulu_goat_bell": ("The Bell of Unquestionable Authority","talisman","bell","The army advances at the first clang.",[personal("aura_leadership_effect",10),personal("leadership_aura_size",50)]),
    "ulu_goat_shoes": ("The Horseshoes of Considerable Misfortune","enchanted_item","shoes","They have been unlucky for three regiments of horse.",[personal("speed",30),personal("charge_bonus_add",50),mass(25)]),
    "ulu_goat_book": ("The Half-Eaten Grimoire","weapon","book","The instructions for reversing the spell are missing.",[personal("magic_resistance",25), (S+"miscast","character_to_force_enemy_regionwide",30)]),
    "ulu_goat_medal": ("The Medal of Distinguished Service","general","medal","One side bears a likeness of the General. The other has teeth marks.",[personal("ward_save",10),force("melee_attack",5),force("melee_defence",5)]),
    "ulu_lockjaw": ("The Last Key","talisman","strongbox","Every locked door opens for this key. So do most mouths.",[personal("ward_save",15),personal("ap_damage",25)]),
}

# Each row specifies the maximum. Multi-point nodes interpolate towards that
# value. A binary unlock belongs only to the final rank of its node.
LINES = [
    [
        ("A Thick Skull",3,1,"helmet",[personal("armour",30),personal("unit_health",15),mass(30)]),
        ("Particularly Sharp Horns",3,1,"altar",[personal("melee_attack",15),personal("weapon_strength",25)]),
        ("A Surprisingly Low Centre of Gravity",2,1,"ribs",[personal("melee_defence",15),(A+"expert_charge_defence",CHAR,1),mass(20)]),
        ("A Considerable Run-Up",3,1,"shoes",[personal("charge_bonus_add",75),personal("speed",25)]),
        ("Aim for the Knees",2,1,"sawbones",[personal("bonus_vs_large",30)]),
        ("The Bigger They Are",1,1,"footprint",[mass(50),enable("flank")]),
        ("Absolutely Sent Flying",1,1,"derby",[enable("headbutt")]),
        ("The Unstoppable Object",1,30,"chains",[enable("unstoppable")]),
    ],[
        ("An Inspiring Example",2,1,"bell",[personal("aura_leadership_effect",10)]),
        ("An Impeccable Sense of Direction",2,1,"shoes",[(CAM+"movement_range",ARMY,15)]),
        ("A Strict Training Regime",3,1,"book",[(XP,ARMY,200)]),
        ("Unorthodox Formations",2,1,"derby",[force("speed",10),(S+"charge_bonus_add",ARMY,15)]),
        ("A Balanced Diet",2,1,"strongbox",[(CAM+"replenishment_rate",ARMY,10),(CAM+"upkeep",ARMY,-10)]),
        ("Lead from the Front",1,1,"colours",[(A+"vanguard_deployment",ARMY,1)]),
        ("The General Has Spoken",1,1,"medal",[enable("spoken")]),
    ],[
        ("Eats Literally Anything",1,8,"strongbox",[(REGEN,CHAR,1),("wh3_dlc20_effect_attribute_immune_to_contact_stat_effects",CHAR,1),mass(25)]),
        ("Impervious to Reason",1,12,"helmet",[personal("magic_resistance",30),personal("enable_magic_attacks",1)]),
        ("Where Did It Go?",1,16,"glass",[(A+"stalk",CHAR,1),("wh2_dlc10_effect_attribute_enable_snipe",CHAR,1)]),
        ("Should Have Been Dead",1,20,"sawbones",[(WOUND,CHAR,-4)]),
        ("That’s Not Its Shadow",1,24,"ribs",[(A+"causes_terror",CHAR,1),personal("ward_save",15)]),
        ("There Was Only One Yesterday",1,28,"altar",[enable("twins")]),
        ("It Refuses to Die",1,35,"pocket",[enable("refuses")]),
    ],[
        ("Innocent Expression",3,1,"altar",[("wh_main_effect_agent_action_success_chance",CHAR,20)]),
        ("Nobody Suspects the Goat",2,1,"glass",[("wh_main_effect_agent_action_cost_mod",CHAR,-50)]),
        ("Escape Artist",2,1,"chains",[("wh_main_effect_agent_action_success_chance_enemy",CHAR,-40)]),
        ("Insatiable Appetite",2,1,"strongbox",[("wh2_main_effect_agent_action_hinder_army_assault_units_buff",CHAR,100),
                                                ("wh2_main_effect_agent_action_hinder_settlement_damage_building_buff",CHAR,100)]),
        ("An Agricultural Disaster",1,1,"footprint",[(k,"character_to_province_enemy",n) for k,n in (
            ("wh_main_effect_province_growth_building",-100),("wh_main_effect_public_order_base",-10),("wh_main_effect_economy_gdp_mod_all",-30))]),
    ],
]
PATHS = [
    ("The Brass Billy","helmet",[(mark("khorne"),("wh_dlc08_effect_ability_enable_frenzy",CHAR,1)),
        (personal("weapon_strength",50),),(("wh2_main_effect_character_stat_enable_flaming_attacks",CHAR,1),),(enable("brass"),)]),
    ("The Unwashed","sawbones",[(mark("nurgle"),personal("unit_health",50)),((POISON,CHAR,1),),
        (("wh3_dlc20_effect_healing_cap_modifier",CHAR,50),enable("pestigors")),(enable("aroma"),)]),
    ("The Goatchanger","book",[(mark("tzeentch"),("wh3_main_effect_battle_barrier_health_add",CHAR,1500)),
        (personal("enable_magic_attacks",1),),((WIND,ARMY,30),enable("tzaangors")),(enable("gateway"),)]),
    ("The Magnificent","medal",[(mark("slaanesh"),personal("speed",40)),(personal("melee_defence",30),),
        (enable("flank"),enable("slaangors")),(enable("handsome"),)]),
    ("The Goat Refuses","strongbox",[(("wh3_main_effect_corruption_reduction_characters",REGION,-10),),
        (("wh3_main_effect_character_stat_melee_attack_vs_daemons",CHAR,20),("ulu_refusal_damage",CHAR,30)),
        (("wh3_main_effect_attrition_immunity_chaos_corruption",ARMY,1),),(enable("silence"),)]),
]

def add_goat(t,loc,data):
    # Use the same daemon battle context as the personal melee attack bonus.
    # The existing weapon damage effect also includes Undead opponents.
    t["effects"].append(("ulu_refusal_damage","weapon_damage.png",102,"weapon_damage.png","battle",True))
    t["effect_bonus_value_battle_context_junctions"].append(
        ("fighting_culture_daemons","melee_damage_mod_mult","ulu_refusal_damage"))
    loc["effects_description_ulu_refusal_damage"]="Weapon strength: %+n%% when fighting against Daemons of Chaos"
    source = "wh3_pro12_kho_cha_karanak"
    sub = list(next(r for r in data["agent_subtypes"] if r[0]==source))
    sub[0],sub[3],sub[4],sub[16],sub[21] = GOAT,"ui/campaign ui/agents/"+GOAT+".png",GOAT,False,0
    t["agent_subtypes"].append(tuple(sub))
    loc["agent_subtypes_onscreen_name_override_"+GOAT]="The Unslain Goat"
    loc["agent_subtypes_description_text_override_"+GOAT]="Its commission appears to be in order."
    t["campaign_character_art_sets"].append(("champion",GOAT,None,None,None,False,True,GOAT,0.5,0.))
    art=list(next(r for r in data["campaign_character_arts"] if r[0]==source))
    art[0],art[5],art[13]=GOAT,GOAT,63739000
    t["variants"].append((GOAT+"_campaign",None,GOAT+"_campaign",None,1.,.75,0.,None))
    t["agent_uniforms"].append((GOAT+"_campaign",GOAT,GOAT,GOAT+"_campaign",None,None))
    t["campaign_character_arts"].append(tuple(art))
    t["character_skill_node_sets"].append(("champion",False,None,GOAT,None,False,None,GOAT))

    def node(row,col,skill,prev=None,hidden=False):
        k=f"ulu_goat_node_{row}_{col}"
        t["character_skill_nodes"].append((None,skill,None,row,k,col,None,int(hidden),int(bool(prev)),not hidden))
        t["character_skill_node_set_items"].append((GOAT,k,False))
        if prev: t["character_skill_node_links"].append((k,0,prev,1,1,0.,0.,"REQUIRED"))
        return k

    def skill(row,col,title,rank,icon,levels,prev=None,hidden=False):
        k=f"ulu_goat_skill_{row}_{col}"
        text="From the service record of the Unslain Goat."
        t["character_skills"].append(("ulu_"+icon+".png",k,text,title,rank-1,False,False,False,0.,0))
        loc["character_skills_localised_name_"+k]=title
        loc["character_skills_localised_description_"+k]=text
        for i,level in enumerate(levels,1):
            if rank > 1:
                t["character_skill_level_details"].append((None,None,"x",i,k,None,rank-1))
            for key,scope,value in level:
                t["character_skill_level_to_effects_junctions"].append((k,key,scope,i,value))
        return node(row,col,k,prev,hidden)

    for row,entries in enumerate(LINES):
        prev=None
        for col,(name,points,rank,icon,effects) in enumerate(entries):
            levels=[[(k,s,round(v*i/points)) for k,s,v in effects if abs(v)>1 or i==points] for i in range(1,points+1)]
            prev=skill(row,col,name,rank,icon,levels,prev if row in (0,1,3) and col else None)
    for i,action in enumerate(ACTIONS):
        node(4,i,"wh2_main_skill_all_hero_"+action)
    skill(8,0,"Standing Orders",1,"book",[[(CHAMP+a,CHAR,1) for a in (*ACTIONS,"assist_army_training")]],hidden=True)
    for col,(name,icon,levels) in enumerate(PATHS):
        # The engine replaces a rank's complete effect list on investment.
        skill(5,col,name,20,icon,[sum(levels[:i],()) for i in range(1,5)])
        for other in range(len(PATHS)):
            if col!=other: t["character_skill_nodes_skill_locks"].append((f"ulu_goat_skill_5_{col}",f"ulu_goat_node_5_{other}",1))

    trait="ulu_seniority"
    t["trait_info"].append((trait,))
    t["character_traits"].append((trait,1,False,1,"personality",1,None,False))
    for i,rank in enumerate(RANKS,1):
        k=trait+str(i)
        t["character_trait_levels"].append((k,i,trait,i))
        t["trait_level_effects"].extend((k,*v) for v in PROMOTIONS[:i])
        loc["character_trait_levels_onscreen_name_"+k]="The Unslain Goat · "+rank
        loc["character_trait_levels_colour_text_"+k]="The army is learning to salute."
        loc["character_trait_levels_explanation_text_"+k]="Win battles while carrying the Goat."
    for k,(name,category,icon,desc,effects) in ITEMS.items():
        typ="ulu_type_"+icon
        t["ancillary_types"].append((typ,"ui/campaign ui/ancillaries/ulu_"+icon+".png"))
        t["ancillary_info"].append((k,))
        if k.startswith("ulu_goat_"): t["ancillaries_included_agent_subtypes"].append((GOAT,k))
        t["ancillaries"].append((k,typ,".",True,True,True,1,0,9999,None,None,True,False,False,category,
                                  1,1,50,75,True,None,None,100,0,"follower" if category=="general" else None,False,False,False,"all"))
        loc["ancillaries_onscreen_name_"+k]=name
        loc["ancillary_info_ancillary_description_"+k]=desc
        t["ancillary_to_effects"].extend((k,*v) for v in effects)
