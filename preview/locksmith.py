"""The Breeding Pits' hireable monster and the ironwork on its native rig."""
from math import cos, pi, sin
from pathlib import Path
from struct import pack_into

from goat_mesh import Mesh, ROOT
from locations import LOCKSMITH
from sixth_records import ABILITIES, PHASES

BASE = "wh2_main_skv_mon_hell_pit_abomination"
TITLE = "The Locksmith (Hell Pit Abomination)"
STORY = ("The Packmasters have abandoned all attempts to keep the creature in a cage. "
         "They have instead bolted the cage to the creature.")
IRONS, GRAFTS, PENS, HOLD, TWISTED = ("ulu_lock_" + name for name in
                                     ("irons", "grafts", "pens", "hold", "twisted"))
BARE = "ulu_lock_broken"
PASSIVE = "wh_main_unit_passive_frenzy"
TARGET = "wh2_dlc13_lord_abilities_hunters_snare"
CONTACT = "wh3_dlc24_unit_passive_dark_blood"
GEAR = ROOT + "locksmith_irons"


def add(t, loc, data, land):
    from seventh_records import row, f32

    # Script-created RoR pools can start at rank zero. Scope the native
    # mercenary recruit-rank modifier to this unit alone.
    t["unit_sets"].append((LOCKSMITH, False, -1, -1, None))
    t["unit_set_to_unit_junctions"].append((False, None, None, None, LOCKSMITH, LOCKSMITH))
    t["effects"].append(("ulu_lock_rank", "experience.png", 0, "experience.png", "campaign", True))
    loc["effects_description_ulu_lock_rank"] = "Recruit rank: %+n for The Locksmith"
    t["effect_bonus_value_ids_unit_sets"].append(("mercenary_unit_xp_mod", "ulu_lock_rank", LOCKSMITH))

    # The stat panel looks these up by unit key, independently of abilities.
    t["ui_unit_bullet_point_enums"].append((GRAFTS, "negative", 66, None))
    t["ui_unit_bullet_point_unit_overrides"].extend((key, LOCKSMITH) for key in
        ("too_horrible_to_die", "armour_piercing", "regeneration", GRAFTS))
    loc["ui_unit_bullet_point_enums_onscreen_name_" + GRAFTS] = "Rejected Grafts"
    loc["ui_unit_bullet_point_enums_tooltip_" + GRAFTS] = (
        "Healing cap: −30%. The creature regenerates at the usual rate but can recover less health in battle.")

    attrs = "unit_attributes_to_groups_junctions"
    group = land[28]
    t["unit_attributes_groups"].append((LOCKSMITH,))
    t[attrs].extend((a, LOCKSMITH) for a, k in data[attrs] if k == group)
    t[attrs].append(("wallbreaker", LOCKSMITH))
    land[28] = LOCKSMITH
    t["variants"].append((LOCKSMITH, None, LOCKSMITH, None, 1., 1., 0., None))
    weapon = row(data, "melee_weapons", land[16], 2)
    weapon[2], weapon[14] = LOCKSMITH, TWISTED
    land[16] = LOCKSMITH
    t["melee_weapons"].append(tuple(weapon))

    powers = [
        (IRONS, PASSIVE, "Still in Irons", "The cage weighs heavily on the beast until it breaks free."),
        (GRAFTS, PASSIVE, "Rejected Grafts", "Some of the limbs still belong to their previous owners."),
        (PENS, PASSIVE, "Out of the Pens!", "Below 50% health the restraints break. The beast Rampages "
         "for 30 seconds and loses the protection of its irons for the rest of the battle."),
        (HOLD, TARGET, "Hold Still-Still!", "Immobilises one large enemy single entity."),
        (TWISTED, CONTACT, "Twisted Iron", "Further blows refresh the duration."),
    ]
    for idx, (key, source, name, description) in enumerate(powers):
        ability = row(data, "unit_abilities", source)
        ability[:4] = key, False, key, None
        ability[7] = False
        spec = row(data, "unit_special_abilities", source)
        spec[0], spec[19] = key, 63739520 + idx
        if key == HOLD:
            # Single targeted hex, no ground target or surrounding area.
            ability[4] = "wh_type_hex"
            spec[1:10] = 15., 90., 3, 0., False, 0, 1, False, 0.
            spec[11:17] = False, True, False, 15., False, True
            spec[25:28] = None, None, None
            spec[32], spec[57] = "hex_melee", False
            t["special_ability_to_invalid_target_flags"].extend([
                ("unit_is_not_large", HOLD), ("unit_is_not_single_entity", HOLD)])
        elif key == PENS:
            spec[3] = 1
        t["unit_abilities"].append(tuple(ability))
        t["unit_special_abilities"].append(tuple(spec))
        # Contact is delivered by the weapon alone, including its UI phase.
        if key != TWISTED:
            t[ABILITIES].append((key, LOCKSMITH, "*"))
        loc["unit_abilities_onscreen_name_" + key] = name
        loc["unit_abilities_tooltip_text_" + key] = description
        loc["special_ability_phases_onscreen_name_" + key] = name

    loc["special_ability_phases_onscreen_name_" + BARE] = "Broken Irons"

    def phase(key, duration, benefit, enemy=False, source=PASSIVE):
        rec = row(data, "special_ability_phases", source, 2)
        rec[0:3] = float(duration), "positive" if benefit else "negative", key
        rec[21:23] = not enemy, enemy
        t["special_ability_phases"].append(tuple(rec))
        order, ability = (2, PENS) if key == BARE else (1, key)
        t[PHASES].append((order, key, ability, not enemy, False, enemy))

    phase(IRONS, -1, True)
    phase(GRAFTS, -1, False)
    phase(PENS, 30, True)
    phase(BARE, -1, False)
    phase(HOLD, 15, False, True, TARGET)
    phase(TWISTED, 15, False, True)
    t["special_ability_phase_attribute_effects"].append(("rampage", PENS, "positive"))
    # The healing ceiling is a campaign unit-record bonus. stat_healing_power
    # would slow each tick, leaving the ceiling unchanged.
    t["unit_abilities_additional_ui_effects"].append((GRAFTS, 1, "negative"))
    t["special_ability_phases_to_additional_ui_effects_junctions"].append((GRAFTS, GRAFTS))
    loc["unit_abilities_additional_ui_effects_localised_text_" + GRAFTS] = "Healing cap: −30%"
    t["special_ability_phase_stat_effects"].extend([
        (IRONS, .75, "scalar_speed", "mult"),
        (IRONS, .5, "stat_charge_bonus", "mult"),
        (IRONS, 1.25, "stat_mass", "mult"),
        (IRONS, 20., "stat_armour", "add"),
        (PENS, 1.25, "scalar_speed", "mult"),
        (PENS, f32(1.3), "stat_melee_damage_base", "mult"),
        (PENS, f32(1.3), "stat_melee_damage_ap", "mult"),
        (PENS, -20., "stat_armour", "add"),
        (BARE, -20., "stat_armour", "add"),
        (TWISTED, -40., "stat_armour", "add"),
    ])


def ironwork():
    """Original weighted accessories for hybridcreature05, in bind pose."""
    mesh = Mesh(False)

    def bar(points, radius, joint, colour=3):
        mesh.rings([(*p, radius, joint) for p in points], colour, 8)

    def arc(centre, width, height, depth, start=0, end=2*pi, count=16):
        x, y, z = centre
        for i in range(count + 1):
            a = start + (end - start) * i / count
            yield x + width*cos(a), y + height*sin(a), z + depth*cos(a)

    # Bent ribs on the upper back. A single spine joint keeps the crossbars rigid.
    for h, depth, width in ((3.65, 2.5, 1.57), (4.4, 2.19, 1.72), (5.15, 2.05, 1.68)):
        bow = [(width*cos(i*pi/14), h+.24*sin(i*pi/14), depth-1.24*sin(i*pi/14))
               for i in range(15)]
        bar([(width*.67, h, 3.56), *bow, (-width*.67, h, 3.56)], .115, 25)
        for p in bow[::2]:
            mesh.oval(*p, .146, .146, .146, 7, 25, 6)
    for i in range(1, 14, 2):
        c, s = cos(i*pi/14), sin(i*pi/14)
        bar([(1.38*c, 3.32, 2.64-s), (1.68*c, 4.6, 2.2-1.25*s),
             (1.68*c, 5.45, 2.05-1.24*s), (1.35*c, 6.32-.06*i, 2.73-1.39*s),
             (1.01*c, 6.46-.06*i, 3.05-1.2*s)], .082, 25, 7)
    # A manacle on each middle wrist, with alternating links and a torn end.
    for side, joint, pos in ((-1, 42, (-2.18, 3.39, 4.23)), (1, 43, (2.65, 3.12, 4.53))):
        x, y, z = pos
        for dz in (-.11, .11):
            bar(arc((x, y, z+dz), .56, .55, 0), .15, joint)
        for i in range(5):
            width = .18 if i % 2 else 0
            bar(arc((x+side*.29, y-.65-i*.36, z), width, .263, .18-width,
                    .2, 1.59*pi if i == 4 else 2*pi+.2, 12), .058, joint, 7)
    # Tendons sit beneath a second cuff. Stagger the three knuckles and hook
    # each talon back towards the wrist, keeping the silhouette open in motion.
    mesh.oval(3.15, 2.85, 5.02, .69, .49, .56, 10, 43)
    for i in (-1, 0, 1):
        x = 3.19 + .38*i
        z = 5.36 - .18*i - .08*abs(i)
        tip = 1.92 + .17*abs(i)
        mesh.rings([(2.62+.25*i, 3.15, 4.59, .17, 43),
                    (x-.1, 3.08, z-.22, .21, 43), (x, 2.97, z, .22, 43),
                    (x+.13, 2.73, z+.26, .17, 43),
                    (x+.21, 2.56, z+.37, .18, 43),
                    (x+.3, tip+.44, z+.49, .12, 43)], 1, 9)
        mesh.oval(x+.15, 2.72, z+.25, .204, .174, .202, 3, 43, 7)
        mesh.oval(x+.25, 2.82, z+.37, .066, .066, .066, 4, 43, 6)
        mesh.rings([(x+.29, tip+.48, z+.45, .135, 43),
                    (x+.36+.05*i, tip+.26, z+.53, .115, 43),
                    (x+.38+.08*i, tip, z+.48, .07, 43),
                    (x+.34+.12*i, tip-.14, z+.31, .032, 43),
                    (x+.28+.15*i, tip-.18, z+.13, .003, 43)], 0, 9)
    bar([(2.51,3.13,5.24),(2.78,3.32,5.15),(3.24,3.36,4.99),(3.61,3.08,4.76)],
        .106,43)
    for i in range(5):
        mesh.oval(2.69+.17*i, 3.33+.06*sin(i*pi/4), 5.24-.086*i, .068,.068,.068, 4,43,6)
    blob = bytearray(mesh.export(b"hybridcreature05"))
    pack_into("<6f", blob, 168 + 24, -5, -1, -3, 5, 8, 8)
    return bytes(blob)


def files():
    here = Path(__file__).resolve().parent
    art = here.parent / "art/locksmith"
    for p in sorted((art / "ui").rglob("*.png")):
        yield p.relative_to(art).as_posix(), p.read_bytes()
    yield "script/battle/mod/ulu_locksmith.lua", (here / "locksmith.lua").read_bytes()
    body = "variantmeshes/wh_variantmodels/hc5/skv/skv_hellpit_abomination/skv_hellpit_abomination_01.wsmodel"
    model = (f'<model version="1"><geometry>{GEAR}.rigid_model_v2</geometry><materials>'
             f'<material part_index="0" lod_index="0">{ROOT}officer.xml.material</material></materials></model>')
    variant = (f'<VARIANT_MESH><SLOT name="body"><VARIANT_MESH model="{body}">'
               '<META_DATA>audio_entity_type:wh2_hell_pit_abomination</META_DATA>'
               '<META_DATA>audio_armour_type:body</META_DATA><META_DATA>audio_melee_weapon_type:unarmed</META_DATA>'
               f'</VARIANT_MESH></SLOT><SLOT name="irons"><VARIANT_MESH model="{GEAR}.wsmodel"/></SLOT></VARIANT_MESH>')
    yield GEAR + ".rigid_model_v2", ironwork()
    yield GEAR + ".wsmodel", model.encode()
    yield f"variantmeshes/variantmeshdefinitions/{LOCKSMITH}.variantmeshdefinition", variant.encode()
