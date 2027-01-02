"""Named field regiments, the Goat, battle phases and worldwide site data."""
from pathlib import Path
from struct import pack, unpack
import keepers
import locksmith
import wardancers
import caskguard
import bellringers
from locations import BELLRINGERS, CASKGUARD, MASQUE
from locations import LOCKSMITH, KEEPERS, TRAM, LAPS, WITNESSES, WYVERN, GOAT, GOR_GUARD, FERAL
from goat_records import add_goat
from sixth_records import ABILITIES, PHASES

REFERENCE_HERO = "wh3_pro12_kho_cha_karanak"
ROSTER = {
    GOAT: (REFERENCE_HERO, "The Unslain Goat", "The only officer in the army who eats his orders.", 0, 50),
    LAPS: ("wh2_dlc15_grn_veh_snotling_pump_wagon_roller_0","Da Last Lap Ladz","They have yet to discover what the lever marked Stop does.",1200,300),
    WITNESSES: ("wh_dlc03_bst_inf_bestigor_herd_0","The Witnesses","They insist they arrived afterwards. One carries the General’s lunch.",1500,375),
    TRAM: ("wh_main_emp_veh_steam_tank","The Last Tram to Nuln","The last service of the evening carries an armed guard.",2500,625),
    WYVERN: (FERAL,"The Crag-Eater","The quarrymen have taught it to let go on command.",1300,325),
    KEEPERS: (keepers.BASE, keepers.TITLE, keepers.STORY, 1200, 300),
    LOCKSMITH: (locksmith.BASE, locksmith.TITLE, locksmith.STORY, 2400, 600),
    MASQUE: (wardancers.WARDANCERS[0], wardancers.TITLE, wardancers.STORY, 1200, 300),
    CASKGUARD: (caskguard.BASE, caskguard.TITLE, caskguard.STORY, 1000, 250),
    BELLRINGERS: (bellringers.BASE, bellringers.TITLE, bellringers.STORY, 1000, 250),
}
CULTURES = {
    BELLRINGERS: "wh_main_group_dwarfs",
    CASKGUARD: "wh_main_group_dwarfs",
    MASQUE: "wh_dlc05_group_wood_elves", LOCKSMITH: "wh2_main_skv", KEEPERS: "wh_main_group_empire",
    LAPS: "wh_main_group_greenskins", WITNESSES: "wh_dlc03_group_beastmen", TRAM: "wh_main_group_empire",
}
AUX = ("land_units_to_battle_personalities_junctions", "unit_missile_weapon_junctions",
       "projectiles","missile_weapons","battle_entities","melee_weapons","unit_attributes_to_groups_junctions","campaign_character_arts","agent_subtypes",
       "building_levels","battlefield_engines","character_skills","special_ability_phases","special_ability_to_invalid_usage_flags",
       bellringers.HINTS)
CASTS = {
    "stamp":("Foot of Gork","wh3_dlc26_army_abilities_da_plan_foot_of_gork",1),
    "stamp3":("Foot of Gork","wh3_dlc26_army_abilities_da_plan_foot_of_gork",3),
    "dance":("Dance of Despair","wh3_dlc20_cataclysm_bound_dance_of_despair",1),
    "chain":("Chain Lightning","wh2_dlc15_spell_bound_chain_lightning",3),
    "bolt":("Urannon’s Thunderbolt","wh2_dlc17_spell_bound_urannons_thunderbolt",2),
    "thirteenth":("The Dreaded Thirteenth Spell","wh3_dlc29_spell_bound_the_dreaded_thirteenth",1),
}
ON="wh_main_character_abilities_deadly_onslaught"
AURA="wh2_dlc09_unit_passive_guardian"
SUMMON="wh2_dlc16_spell_bound_vampires_lesser_raise_dead"
ACTIVE="wh_main_character_abilities_stand_your_ground"
# ability, unit or skill, template, charges, duration, range, effect values
FRENZY="wh_main_unit_passive_frenzy"
CROWD="ulu_grn_inf_spectators"
POWERS={
    "spectators":("Spectator Participation",LAPS,"wh2_dlc11_unit_passive_abandon_ship",1,0,0,{}),
    "witness":("We Know What We Saw",WITNESSES,FRENZY,-1,-1,0,{"attribute":"unbreakable"}),
    "protect":("Protect the Goat!",WITNESSES,FRENZY,-1,-1,0,
               {"melee_damage_base":1.3,"melee_damage_ap":1.3,"resistance_all":20}),
    "revenge":("An Extremely Poor Decision",WITNESSES,FRENZY,1,60,0,
               {"attribute":"rampage","melee_attack":50,"melee_damage_base":2,"melee_damage_ap":2}),
    "laps":("Three Laps, No Brakes!",LAPS,ON,3,15,0,{"mass":2,"speed":1.5,"charge_bonus":2}),
    "red":("Red Wunz Go Fasta",LAPS,AURA,-1,-1,40,{"speed":1.15}),
    "escort":("Make Way for the General!",WITNESSES,AURA,-1,-1,40,{"mass":1.5,"charge_bonus":25,"speed":1.15}),
    "quarry":("A Quarry to Drop",WYVERN,"wh2_main_unit_abilities_drop_rocks",2,0,0,{}),
    "tram":("All Change!",TRAM,SUMMON,1,0,0,{}),
    "pressure":("Boiler Overpressure",TRAM,ON,2,20,0,{"mass":1.5,"speed":1.5,"charge_bonus":40}),
    "flank":("An Unexpected Angle",None,"wh_main_unit_passive_frenzy",-1,-1,0,{"attribute":"devastating_flanker"}),
    "headbutt":("Absolutely Sent Flying",None,ON,3,10,0,{"mass":2.5,"melee_damage_ap":2}),
    "unstoppable":("The Unstoppable Object",None,"wh3_dlc20_unit_passive_murderous_charge",-1,-1,0,
                   {"mass":2,"entity_acceleration_modifier":1.5,"charge_speed":1.5}),
    "spoken":("The General Has Spoken",None,ACTIVE,1,30,1000,{"melee_attack":20,"melee_defence":20,"attribute":"unbreakable"}),
    "twins":("There Was Only One Yesterday",None,SUMMON,2,0,0,{}),
    "refuses":("It Refuses to Die",None,"wh3_dlc20_unit_passive_murderous_charge",1,15,0,{"attribute":"invulnerable"}),
    "brass":("Blood for the Goat God!",None,SUMMON,2,0,0,{}),
    "pestigors":("The Unwashed Herd",None,SUMMON,1,0,0,{}),
    "tzaangors":("A Change of Guard",None,SUMMON,1,0,0,{}),
    "slaangors":("A Captive Audience",None,SUMMON,1,0,0,{}),
    "gateway":("An Unexpected Development",None,"wh3_dlc20_spell_bound_infernal_gateway",2,0,0,{}),
    "aroma":("An Unpleasant Aroma",None,ACTIVE,2,30,35,{"melee_attack":-20}),
    "handsome":("Irresistibly Handsome",None,ACTIVE,2,30,40,{"melee_defence":-30,"attribute":"rampage"}),
    "silence":("The Silence of the Goats",None,ACTIVE,1,30,100,{"freeze":True}),
}
SUMMONS={"tram":"wh_main_emp_inf_handgunners","brass":GOR_GUARD[0],"pestigors":GOR_GUARD[1],
         "tzaangors":GOR_GUARD[2],"slaangors":GOR_GUARD[3],"twins":"ulu_goat_echo"}

def row(data,name,key,index=0):
    return list(next(r for r in data[name] if r[index]==key))

def f32(n):
    return unpack("<f",pack("<f",n))[0]

def add_units(t,loc,data):
    base=row(data,"main_units","wh_main_grn_inf_goblin_spearmen",14)
    foot=row(data,"land_units",base[5],7)
    base[5]=base[14]=foot[7]=CROWD
    base[6],base[13],base[15],base[19]=80,0,0,False
    foot[1],foot[8],foot[19]="wh2_main_body_30","hu5_goblin_sword","none"
    foot[10:13]=[21,16,30]
    t["land_units"].append(tuple(foot))
    t["main_units"].append(tuple(base))
    t["unit_variants"].append((None,CROWD,CROWD,"wh2_dlc15_grn_snotling",LAPS))
    loc["land_units_onscreen_name_"+CROWD]="Snotling Spectators"
    for no,(key,(src,title,desc,price,upkeep)) in enumerate(ROSTER.items()):
        main=row(data,"main_units",src,14)
        land=row(data,"land_units",main[5],7)
        source=land[7]
        skin=next(r for r in data["unit_variants"] if r[2]==source and r[0] is None)
        if key==WYVERN:
            t["unit_variants"][0]=(*t["unit_variants"][0][:4],key)
            land=list(t["land_units"][0])
        else:
            main[1],main[5],main[13:16],main[32],main[44]=1,key,[price,key,upkeep],key!=LOCKSMITH,key!=GOAT
            land[7]=key
            if key!=GOAT:
                main[19],main[37]=True,1
                t["campaign_mercenary_unit_character_level_restrictions"].append((1,key,None))
                t["units_to_groupings_military_permissions"].append((key,CULTURES[key]))
                t["mercenary_unit_groups"].append((100.,key,1,key,True,f32(.1),0))
                t["unit_set_to_unit_junctions"].append((False,None,None,None,key,"wh2_main_ror_units_all"))
                t["mercenary_pool_to_groups_junctions"].append((key,0,63739100+no,"wh_dlc04_emp_units_of_renown_pool",
                                                              "wh3_main_rogue_minor_cults",None,None))
            t["unit_variants"].append((None,key,key,key if key in (GOAT,WITNESSES,KEEPERS,LOCKSMITH,MASQUE,CASKGUARD,BELLRINGERS) else skin[3],key))
            for a,u,scope in data[ABILITIES]:
                if key!=GOAT and u==source and scope=="*": t[ABILITIES].append((a,key,scope))
        if key in (LAPS,TRAM):
            riders="land_units_to_battle_personalities_junctions"
            t[riders].extend((*r[:3],key,*r[4:]) for r in data[riders] if r[3]==source)
            guns="unit_missile_weapon_junctions"
            t[guns].extend((r[0],key,63739800+10*no+i,r[3])
                           for i,r in enumerate(r for r in data[guns] if r[1]==src))
        if key in (GOAT,LAPS,WITNESSES):
            ent=row(data,"battle_entities",land[9])
            land[9]=ent[0]=key
            ent[3]=f32({GOAT:8.5,LAPS:9.5,WITNESSES:4.3}[key])
            ent[6]=max(ent[6],ent[3])
            if key!=WITNESSES: ent[13]=1500.
            if key==GOAT:
                ent[10],ent[14],ent[23],ent[40]=f32(.65),f32(1.1),"small",0
                land[13]=3200-ent[17]
            t["battle_entities"].append(tuple(ent))
        if key in (GOAT,WITNESSES,WYVERN):
            weapon=row(data,"melee_weapons",land[16],2)
            land[16]=weapon[2]=key
            if key==GOAT: weapon[3:5]=80,200
            elif key==WITNESSES: weapon[3:5],weapon[13]=(12,44),True
            else: weapon[11]=f32(weapon[11]*1.5)
            t["melee_weapons"].append(tuple(weapon))
        if key in (GOAT,WITNESSES):
            t["variants"].append((key,None,key,None,1.,f32(.56 if key==GOAT else 1.05),0.,None))
            land[28]=key
            t["unit_attributes_groups"].append((key,))
            attrs=("unbreakable","guerrilla_deploy","strider","fatigue_immune") if key==GOAT else (
                "immune_to_psychology","strider","charge_defense_vs_large","hide_forest")
            t["unit_attributes_to_groups_junctions"].extend((a,key) for a in attrs)
        if key==GOAT:
            land[1],land[4],land[8]="wh2_main_body_30",100,"st1_dlc16_great_stag"
            land[10:13]=45,60,100
            land[39:41],land[42:45]=(0,40),(30,35,0)
            main[24],main[35]="vamp_dire_wolf",False
        elif key==LAPS:
            land[1],land[4],land[42],land[43]="wh2_dlc15_body_65",100,15,25
            engine=row(data,"battlefield_engines",land[24],4)
            land[24]=engine[4]=engine[7]=key
            t["battlefield_engines"].append(tuple(engine))
        elif key==WITNESSES:
            main[6]=80
            land[1],land[4],land[42],land[43]="wh2_main_body_110",45,15,10
            land[10:13]=48,46,90
            t[ABILITIES].extend([(AURA,key,"*"),(FRENZY,key,"*")])
        elif key==LOCKSMITH: locksmith.add(t, loc, data, land)
        elif key==MASQUE: wardancers.add_regiment(t, loc, data, main, land)
        elif key==BELLRINGERS: bellringers.add_regiment(t, loc, data, main, land)
        elif key==CASKGUARD: caskguard.add_regiment(t, loc, data, main, land)
        elif key==KEEPERS: keepers.add_keepers(t,loc,data,main,land)
        elif key==WYVERN: land[1]="wh2_dlc10_bone_90"
        for col,kind in [(6,"historical"),(20,"short")]:
            land[col]=key
            table=f"unit_description_{kind}_texts"
            t[table].append((key,))
            loc[table+"_text_"+key]=desc
        loc["land_units_onscreen_name_"+key]=title if key!=WYVERN else title+" (Feral Wyvern)"
        if key==WYVERN: t["land_units"][0]=tuple(land)
        else:
            t["main_units"].append(tuple(main))
            t["land_units"].append(tuple(land))
        if key==GOAT:
            # No agent or skills on a temporary battle double.
            echo="ulu_goat_echo"
            main[14]=main[5]=land[7]=echo
            main[2],main[1],main[15]="monstrous_infantry",-1,0
            t["land_units"].append(tuple(land))
            t["main_units"].append(tuple(main))
            t["unit_variants"].append((None,echo,echo,key,key))
            loc["land_units_onscreen_name_"+echo]="The Other Goat"

def add_battle(t,loc,data):
    for no,(slug,(name,source,uses)) in enumerate(CASTS.items()):
        k="ulu_seven_"+slug
        unit=row(data,"unit_abilities",source)
        unit[0:2]=k,True
        unit[3],unit[9]=None,"army"
        rules=row(data,"unit_special_abilities",source)
        rules[0],rules[3],rules[19],rules[22],rules[23],rules[30]=k,uses,63739200+no,None,0.,0.
        rules[14]=-1.
        t["unit_abilities"].append(tuple(unit))
        t["unit_special_abilities"].append(tuple(rules))
        for i,p,a,*opts in data[PHASES]:
            if a==source: t[PHASES].append((i,p,k,*opts))
        t["army_special_abilities"].append((k,k,63739300+no,False))
        effect="ulu_"+slug+"_charge"
        t["effects"].append((effect,"general_ability.png",101,"general_ability.png","battle",True))
        t["effect_bonus_value_military_force_ability_junctions"].append(("enable",effect,k))
        loc["effects_description_"+effect]=name+f" ({uses} per battle)"
        loc["unit_abilities_onscreen_name_"+k]=name
        loc["unit_abilities_tooltip_text_"+k]=f"Call down {name} without spending Winds of Magic."
    for n,(slug,(name,unit,src,uses,duration,radius,stats)) in enumerate(POWERS.items()):
        k="ulu_power_"+slug
        ability=row(data,"unit_abilities",src)
        ability[0],ability[1],ability[3]=k,unit is None,None
        t["unit_abilities"].append(tuple(ability))
        spec=row(data,"unit_special_abilities",src)
        spec[0],spec[3],spec[19]=k,uses,63739400+n
        spec[23],spec[30],spec[38]=0.,0.,None
        if slug=="spectators":
            spec[21]=CROWD
            t["special_ability_to_invalid_usage_flags"].append(("health_above_50%",k))
        if slug in SUMMONS:
            spec[21],spec[22],spec[17],spec[2]=SUMMONS[slug],None,0.,30.
        if duration:
            spec[1],spec[4]=float(duration),float(radius)
            if slug in ("aroma","handsome","silence"):
                spec[5],spec[6],spec[7],spec[11],spec[12]=False,0,-1,False,False
            if slug in ("refuses","revenge"): spec[18],spec[2]=True,-1.
            if slug=="pressure": spec[1]=35.
        if slug in ("quarry","unstoppable","refuses"):
            t["special_ability_to_invalid_usage_flags"].append((dict(quarry="grounded",unstoppable="unit_is_not_charging",refuses="health_above_20%")[slug],k))
        if slug=="escort": t["special_ability_to_invalid_target_flags"].append(("unit_is_not_commander_class",k))
        t["unit_special_abilities"].append(tuple(spec))
        loc["unit_abilities_onscreen_name_"+k]=name
        loc["unit_abilities_tooltip_text_"+k]={
            "spectators":"At half strength the spectators run onto the course.",
            "witness":"Unbreakable while the General is on the battlefield.",
            "protect":"When the General falls below half health, the bodyguard fights on with Frenzy, increased weapon strength and ward save.",
            "revenge":"If the General falls, the Witnesses go on the rampage for a minute.",
            "tram":"Disembark a detachment of Handgunners for the rest of this battle.",
            "laps":"Fifteen seconds of double mass, double charge bonus and half as much speed again.",
            "quarry":"Drop a load of rock on the troops below.",
            "pressure":"Open the regulator for twenty seconds. Half speed for the next fifteen.",
            "escort":"Friendly characters nearby gain mass, speed and charge bonus.",
            "twins":"Call another Goat onto the battlefield.",
        }.get(slug,name)
        if unit: t[ABILITIES].append((k,unit,"*"))
        else:
            effect="ulu_enable_"+slug
            t["effects"].append((effect,"general_ability.png",101,"general_ability.png","battle",True))
            t["effect_bonus_value_unit_ability_junctions"].append((effect,"enable",k))
            loc["effects_description_"+effect]=name
        if not stats:
            for i,p,a,*opts in data[PHASES]:
                if a==src: t[PHASES].append((i,p,k,*opts))
            continue
        hostile=slug in ("handsome","aroma","silence")
        phase=[float(duration),"negative" if hostile else "positive",k,None,False,False,0.,0.,0.,0.,0,0,False,
               0.,0.,False,0,None,None,None,False,not hostile,hostile,0.,None,None,False,0.,0.,False,0.]
        if slug=="silence": phase[26]=True
        if slug=="spoken": phase[6]=-1.
        if slug=="refuses": phase[9],phase[27]=1.,f32(.25/15)
        if slug=="aroma": phase[9:12]=1.,8,5
        t["special_ability_phases"].append(tuple(phase))
        t[PHASES].append((1,k,k,not radius,not hostile and bool(radius),hostile))
        if slug=="pressure":
            exhaust=phase.copy()
            exhaust[0:3]=[15.,"negative","ulu_exhaust"]
            t["special_ability_phases"].append(tuple(exhaust))
            t[PHASES].append((2,"ulu_exhaust",k,True,False,False))
            t["special_ability_phase_stat_effects"].append(("ulu_exhaust",.5,"scalar_speed","mult"))
        if slug=="unstoppable":
            t["special_ability_phase_attribute_effects"].append(("ignore_imbue_contact_effects_enemy",k,"positive"))
        for stat,value in stats.items():
            if stat=="attribute": t["special_ability_phase_attribute_effects"].append((value,k,"positive"))
            elif stat!="freeze":
                scalar=stat in ("speed","charge_speed","entity_acceleration_modifier")
                mode="mult" if scalar or stat in ("mass","melee_damage_ap","melee_damage_base") or stat=="charge_bonus" and value==2 else "add"
                t["special_ability_phase_stat_effects"].append((k,f32(value),("scalar_" if scalar else "stat_")+stat,mode))

def records(t,loc,data):
    add_units(t,loc,data)
    add_battle(t,loc,data)
    add_goat(t,loc,data)
    wardancers.add_echoes(t, loc, data)
    wardancers.powers(t, loc, data)
    levels=data["building_levels"]
    ruins={r[1]:r[0] for r in levels if r[2]==0 and "ruin" in r[0]}
    ruin_for={r[0]:ruins[r[1]] for r in levels if r[1] in ruins}
    eligible={r[14]:r[13] for r in data["main_units"] if r[5] and not r[4] and not r[44]
              and r[1]==-1 and r[2] not in ("hero","lord") and "_summon" not in r[14]
              and "_ror" not in r[14] and "_qb" not in r[14]}
    # Three auxiliary foreign slots let WH3 rebuild real garrison units, including
    # duplicates. Their stable keys follow the unit, never the order of the DB.
    from sixth_records import GROUP, PERMISSIONS
    glass="ulu_glass"
    slot="wh3_main_slot_set_minor_cult_63732064"
    for n in range(3):
        t["slot_set_items"].append((63739960+n,"wh3_main_minor_cults","foreign",slot,"ulu_empty_reflection_1"))
    extra={(unit,GROUP) for unit in eligible}-set(data[PERMISSIONS])-set(t[PERMISSIONS])
    t[PERMISSIONS].extend(sorted(extra))
    for n,unit in enumerate([""]+sorted(eligible)):
        k="ulu_reflect_"+unit+"_1" if unit else "ulu_empty_reflection_1"
        t["building_levels"].append((k,glass,0,1,0,0,None,False,False,None,None,False,"wh3_main_minor_cult",
                                     False,0.,0,False,1,None,True,0,0,None,0,None,-1,False))
        t["building_culture_variants"].append((k,"wh2_main_rogue","wh_main_PLACEHOLDER","ulu_glass",
                                                None,None,False,k,True,None))
        loc["building_culture_variants_name_"+k+"wh2_main_rogue"]="A Reflection" if unit else "Unlit Glass"
        loc["building_short_description_texts_short_description_"+k]="Figures stir in the glass."
        if unit:
            t["armed_citizenry_unit_groups"].append((k,))
            t["building_level_armed_citizenry_junctions"].append((k,63741000+n,k))
            t["armed_citizenry_units_to_unit_groups_junctions"].append((637410000+n,2000,unit,k))
    def lua(mapping):
        return "{"+",".join('["'+k+'"]='+repr(v) for k,v in sorted(mapping.items()))+"}"
    return "    seventh.prices = "+lua(eligible)+"\n    seventh.ruins = "+lua(ruin_for)+"\n"+wardancers.armies(data)

def files(folder=None):
    art=Path(__file__).resolve().parents[1]/"art/batch-07"
    for p in sorted((art/"ui").rglob("*.png")):
        yield p.relative_to(art).as_posix(),p.read_bytes()
    yield "script/battle/mod/ulu_witnesses.lua", Path(__file__).with_name("witnesses.lua").read_bytes()
    import goat_mesh
    yield from goat_mesh.files()
    yield from keepers.files(folder)
    yield from locksmith.files()
    yield from wardancers.files()
    yield from caskguard.files()
    yield from bellringers.files()
    def label(text):
        return pack("<H",len(text))+text.encode()
    portrait=f"ui/portraits/portholes/no_culture/{GOAT}_0.png"
    yield portrait,(art/"ui/campaign ui/agents"/(GOAT+".png")).read_bytes()
    # The campaign Hero row uses the portrait variant, including when embedded.
    yield f"ui/portraits/units/no_culture/{GOAT}_0.png",(art/"ui/units/icons"/(GOAT+".png")).read_bytes()
    record=pack("<II",4,1)+label(GOAT)+pack("<5fHB5fHI",9.,1.6,0.,0.,30.,0,1,14.,.8,0.,0.,30.,0,1)
    record+=label(GOAT+"_campaign")+label(portrait)+bytes(6)
    for purpose in ("portholes","units"):
        yield f"ui/portraits/{purpose}/portrait_settings_ulu.bin",record
    for key,model in ((WITNESSES,"bst_bestigors_ror"),):
        yield f"variantmeshes/variantmeshdefinitions/{key}.variantmeshdefinition", (
            '<VARIANT_MESH><SLOT name="body"><VARIANT_MESH_REFERENCE definition="VariantMeshes/VariantMeshDefinitions/'
            +model+'.VariantMeshDefinition"/></SLOT></VARIANT_MESH>').encode()
