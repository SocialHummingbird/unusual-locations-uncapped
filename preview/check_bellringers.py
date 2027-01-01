"""Test the actual regiment, and recover the cairn preview for the historical checks."""

from hashlib import sha256
import re

from bellringers import BASE, BELLRINGERS, BOMB, DROP, FLAGS, HINTS, TITLE, files
from build_preview import ROOT, SCRIPT, encode_pack, encode_table, encode_text
from records import read_table
from seventh_records import f32
from sixth_records import ABILITIES

PREVIOUS = "bee317f50396f68afa27e5ee5f1dca19de0e06db6ce9b98f1739e0722a989c83"
LOC = "text/db/uncapped_unusual_locations.loc"


def before_bellringers(packed, scripts, read_text):
    """Reverse only location 23. Other than the inn helper, its old rows and Lua survive in r2.10."""
    archive = ROOT / "dist-preview/r2.10/uncapped_unusual_locations.pack"
    reference = dict(scripts(archive, 3, re.compile(
        r"db/(effects|building_effects_junction)_tables/.*|text/db/.*\.loc|"+re.escape(SCRIPT))))
    old = packed.copy()
    for path, blob in files():
        assert old.pop(path) == blob
    additions = re.compile("ulu_(?:dwf_veh_bellringers|bellringers|tip_bellringers|tip_pilot_artillery)")
    tips = ("ulu_tip_scouting", "ulu_tip_bombs", "ulu_tip_pilot", "ulu_tip_pilot_wait",
            "ulu_tip_airfield", "ulu_tip_reserve", "ulu_progress_reserve")
    for path, buf in packed.items():
        if not path.startswith("db/"):
            continue
        table = path[3:].split("_tables/")[0]
        rows = [r for r in read_table(buf, table) if not additions.search(str(r))]
        if table == "building_levels":
            rows = [(*r[:4], 1000, *r[5:]) if r[0] in ("ulu_gyro_1", "ulu_airfield_1") else r for r in rows]
        if table == HINTS:
            assert not rows
            old.pop(path)
            continue
        if table in ("effects", "building_effects_junction"):
            original = read_table(reference[path], table)
            # Restore both groups in their original display order.
            col = int(table == "building_effects_junction")
            for site, size in (("scouting", 4), ("airfield", 2 if not col else 3)):
                key = "ulu_tip_" + site
                indices = [i for i, r in enumerate(rows) if r[col] == key]
                pos = indices[0] - int(col and site == "airfield")
                prior = next(i for i,r in enumerate(original) if r[col] == ("ulu_tip_bombs" if site == "scouting" else key))
                rows[pos:pos + size - 1] = original[prior:prior + size]
            if not col:
                i = next(i for i,r in enumerate(original) if r[0] == "ulu_progress_reserve")
                rows.insert(next(j for j,r in enumerate(rows) if r[0] == "ulu_progress_risk") + 1, original[i])
        old[path] = encode_table(table, rows)
    labels = {k:v for k,v in read_text(old[LOC]).items() if not additions.search(k)}
    labels.update({k:v for k,v in read_text(reference[LOC]).items()
                   if k.endswith(tips + ("_ulu_airfield", "_ulu_intro_gyro", "_ulu_flight"))})
    old[LOC] = encode_text(labels)
    lua, prior = packed[SCRIPT].decode(), reference[SCRIPT].decode()

    def block(body, start, stop):
        i = body.index(start)
        return body[i:body.index(stop, i)]

    inn = (ROOT / "tests/fixtures/caskguard-pool.txt").read_text() + "\n"
    lua = lua.replace(block(lua, "    -- Stock, cooldown and fielded", "    function third.sync("), inn)
    lua = lua.replace('regiment(s, true, "caskguard")', 'caskguard(s, true)')
    lua = lua.replace('regiment(s, false, "caskguard")', 'caskguard(s, false)')
    lua = re.sub(r"(?m)^.*(?:third\.bellringers = |regiment\(s, false, \"bellringers\").*\n", "", lua)
    lua = lua.replace('register("gyro", 5,', 'register("gyro", 10,')
    lua = lua.replace('riot="ulu_tip_riot"', 'reserve="ulu_tip_reserve", riot="ulu_tip_riot"')
    lua = lua.replace(' or key == third.bellringers then', ' then')
    lua = lua.replace("repair(site,region)", "repair(site,region,visitor)")
    for first, last in (
        ("    function third.sync(s, r)", '        elseif s.kind == "loft"'),
        ("    local function repair(s,r", "    local function benefit(s,r,c)"),
        ('        elseif s.kind=="gyro" then', '        elseif s.kind=="brood"'),
        ('        colossal={key=', '    }\n'),
        ('        if s.kind=="brood" and f:subculture()', '        if kind=="regulars"'),
        ("        if spec.food then third.spend", "        third.sync(s,c:region())"),
    ):
        lua = lua.replace(block(lua, first, last), block(prior, first, last))
    for first, last in (('        elseif key == "reserve" then', '        elseif key == "risk" then'),
                        ("    function third.deliver(", "    local function source(c)")):
        lua = lua.replace(last, block(prior, first, last) + last, 1)
    old[SCRIPT] = lua.encode()
    assert sha256(encode_pack(old)).hexdigest() == PREVIOUS, "Unexpected changes outside the Gyrocopter review"
    return old


def check_bellringers(t, labels, vanilla):
    def entry(table, index, key=BELLRINGERS, base=False):
        rows = read_table(vanilla[table], table) if base else t[table]
        result, = [r for r in rows if r[index] == key]
        return result

    main = entry("main_units", 14)
    assert main[1] == 1 and main[13:16] == (1000, BELLRINGERS, 250) and not main[32] and main[44]
    assert main[6] == entry("main_units", 14, BASE, True)[6] == 12
    ordinary = list(entry("land_units", 7, BASE, True))
    assert ordinary[38] == 60
    ordinary[6] = ordinary[7] = ordinary[20] = BELLRINGERS
    ordinary[38] = 48
    assert tuple(ordinary) == entry("land_units", 7)
    assert entry("unit_variants", 2)[3:] == (BELLRINGERS, BELLRINGERS)
    assert entry("variants", 0)[2] == "dwf_gyrocopter_brimstone"
    assert entry("unit_variants_colours", 12)[1:8] == (28, 22, 132, 55, 125, 198, "soldier")
    assert (BELLRINGERS, "wh_main_group_dwarfs") in t["units_to_groupings_military_permissions"]
    assert entry("mercenary_unit_groups", 1) == (100.0, BELLRINGERS, 1, BELLRINGERS, True, f32(.1), 0)
    assert entry("mercenary_pool_to_groups_junctions", 0)[3:5] == (
        "wh_dlc04_emp_units_of_renown_pool", "wh3_main_rogue_minor_cults")
    assert (1, BELLRINGERS, None) in t["campaign_mercenary_unit_character_level_restrictions"]
    assert ("mercenary_unit_xp_mod", "ulu_bellringers_rank", BELLRINGERS) in t["effect_bonus_value_ids_unit_sets"]
    assert {r[4] for r in t["unit_set_to_unit_junctions"] if r[5] == BELLRINGERS} == {BELLRINGERS}
    assert [r for r in t[ABILITIES] if r[1] == BELLRINGERS or r[0] == DROP] == [(DROP, BELLRINGERS, "*")]
    assert entry("unit_abilities", 0, DROP)[1:] == entry("unit_abilities", 0, BOMB, True)[1:]
    spec = list(entry("unit_special_abilities", 0, BOMB, True))
    assert spec[3] == 2
    spec[0], spec[3], spec[19] = DROP, 4, 63742304
    assert tuple(spec) == entry("unit_special_abilities", 0, DROP)
    assert entry("unit_special_abilities", 0, "ulu_strike_gyro")[3] == 2
    for name, col in ((HINTS, 0), (FLAGS, 1)):
        expected = {r[1-col] for r in read_table(vanilla[name], name) if r[col] == BOMB}
        assert expected and expected == {r[1-col] for r in t[name] if r[col] == DROP}
    assert labels["land_units_onscreen_name_"+BELLRINGERS] == TITLE
    assert labels["incidents_localised_description_ulu_intro_gyro"] == labels["building_short_description_texts_short_description_ulu_gyro_1"]
    assert labels["building_chains_chain_tooltip_ulu_airfield"] == "The Airfield"
    assert not any(k.endswith(("ulu_tip_reserve", "ulu_progress_reserve", "ulu_tip_pilot_wait")) for k in labels)
    for stage, expected in (("gyro", ["scouting", "bombs", "pilot", "pilot_artillery"]),
                            ("airfield", ["scouting", "airfield", "bellringers"])):
        level = "ulu_"+stage+"_1"
        assert entry("building_levels", 0, level)[4] == 4000
        assert not any(r[0] == level for r in t["building_level_armed_citizenry_junctions"])
        keys = [r[1] for r in t["building_effects_junction"] if r[0] == level]
        assert keys == ["ulu_tip_"+k for k in expected]
        text = " ".join(labels["effects_description_"+k] for k in keys)
        if stage == "gyro":
            assert not re.search("Bellringers|Brimstone|Landing Ground|recruit|Rattle|five turns", text, re.I)
            assert text.count("col:yellow") == 2
        else:
            assert TITLE in text and "col:yellow" not in text
    print("PASS  Bell Tower and Airfield, Brimstone armament, four native drops, two army calls and rank 9 access")
