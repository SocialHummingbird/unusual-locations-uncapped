"""Keep the 11th review separate from the other sites and vanilla units."""
from collections import Counter
from math import isclose
import subprocess
from hashlib import sha256
import json

import locksmith as lock
from locations import LOCKSMITH, ABOMINATION
from records import read_table
from sixth_records import ABILITIES, PHASES


def compare_pits(files, old, read_text):
    extras = dict(lock.files())
    assert len(extras) == 10 and files.keys() == old.keys() | extras.keys()
    assert all(files[p] == data for p, data in extras.items())
    allowed = {LOCKSMITH, "ulu_lock_rank", "ulu_grafts", "ulu_tip_locksmith", "ulu_tip_rampage",
               lock.IRONS, lock.GRAFTS, lock.TWISTED, lock.HOLD, lock.PENS, lock.BARE}
    removed = {"ulu_tip_thing", "ulu_thing"}
    for p, data in old.items():
        if files[p] == data or p.startswith("script/campaign/mod/"):
            continue
        if p.startswith("text/"):
            before, after = read_text(data), read_text(files[p])
            assert before.keys() - after.keys() == {
                "effects_description_ulu_thing", "effects_description_ulu_tip_thing",
                "effects_additional_tooltip_details_localised_description_ulu_tip_thing"}
            assert all(k.endswith(tuple(allowed)) for k in after.keys()-before.keys())
            continue
        assert p.startswith("db/"), p
        name = p[3:].split("_tables/")[0]
        before, after = (Counter(read_table(x, name)) for x in (data, files[p]))
        for diff, permitted in ((before - after, removed), (after - before, allowed)):
            for row in diff:
                if name == "effects" and row[0] in {"ulu_tip_crown_ambush", "ulu_tip_crown_stealth",
                                                   "ulu_tip_rising", "ulu_tip_investigate"}:
                    continue
                assert permitted.intersection(row), (name, row)
                if name == "building_effects_junction":
                    assert row[0] == "ulu_pits_1"


def check_locksmith(t, texts, mod, root):
    def row(table, key, index=0):
        result, = (r for r in t[table] if r[index] == key)
        return result

    main = row("main_units", LOCKSMITH, 14)
    land = row("land_units", LOCKSMITH, 7)
    assert main[1] == main[6] == main[37] == 1 and main[13:16] == (2400, LOCKSMITH, 600)
    assert row("mercenary_unit_groups", LOCKSMITH, 1)[2:5] == (1, LOCKSMITH, True)
    assert land[16] == land[28] == LOCKSMITH and land[8] == "hc5_skv_hell_pit"
    assert {k for k, u in t["ui_unit_bullet_point_unit_overrides"] if u == LOCKSMITH} == {
        "too_horrible_to_die", "armour_piercing", "regeneration", lock.GRAFTS}
    assert row("ui_unit_bullet_point_enums", lock.GRAFTS)[1] == "negative"
    assert "−30%" in texts["ui_unit_bullet_point_enums_tooltip_" + lock.GRAFTS]
    assert ("wallbreaker", LOCKSMITH) in t["unit_attributes_to_groups_junctions"]
    assert row("melee_weapons", LOCKSMITH, 2)[14] == lock.TWISTED
    bound = {k for k, u, _ in t[ABILITIES] if u == LOCKSMITH}
    assert {lock.IRONS, lock.GRAFTS, lock.PENS, lock.HOLD, "wh_main_unit_passive_regeneration",
            "wh2_main_unit_passive_too_horrible_to_die"} <= bound and lock.TWISTED not in bound
    assert row("effect_bonus_value_unit_record_junctions", "ulu_grafts", 1) == (
        "battle_healing_cap_mod", "ulu_grafts", LOCKSMITH)
    assert ("mercenary_unit_xp_mod", "ulu_lock_rank", LOCKSMITH) in t["effect_bonus_value_ids_unit_sets"]
    assert not any(r[2] == ABOMINATION for r in t["effect_bonus_value_unit_record_junctions"])
    assert not any("The Thing-Thing" in v for v in texts.values())
    assert texts["incidents_localised_description_ulu_intro_pits"].endswith("Once to make them, and once to untie them.")
    assert "Allows recruitment of " + lock.TITLE in texts["effects_description_ulu_tip_locksmith"]
    assert "lose the settlement" in texts["effects_additional_tooltip_details_localised_description_ulu_tip_locksmith"]
    assert "2%" in texts["effects_description_ulu_tip_rampage"]
    assert {r[:2] for r in t[PHASES] if r[2] == lock.PENS} == {(1, lock.PENS), (2, lock.BARE)}
    for key, duration in ((lock.IRONS, -1), (lock.PENS, 30), (lock.BARE, -1),
                          (lock.HOLD, 15), (lock.TWISTED, 15)):
        assert row("special_ability_phases", key, 2)[0] == duration
    hold = row("unit_special_abilities", lock.HOLD)
    assert hold[1:5] == (15., 90., 3, 0.) and hold[11:17] == (False, True, False, 15., False, True)
    assert row("special_ability_phases", lock.HOLD, 2)[4]
    assert {a for a, k in t["special_ability_to_invalid_target_flags"] if k == lock.HOLD} == {
        "unit_is_not_large", "unit_is_not_single_entity"}
    assert ("rampage", lock.PENS, "positive") in t["special_ability_phase_attribute_effects"]
    for key, expected in (
        (lock.IRONS, {"scalar_speed": .75, "stat_charge_bonus": .5, "stat_mass": 1.25, "stat_armour": 20}),
        (lock.PENS, {"scalar_speed": 1.25, "stat_melee_damage_base": 1.3, "stat_melee_damage_ap": 1.3,
                     "stat_armour": -20}),
        (lock.BARE, {"stat_armour": -20}), (lock.TWISTED, {"stat_armour": -40}),
        (lock.HOLD, {}), (lock.GRAFTS, {})):
        actual = {k: (v, mode) for a, v, k, mode in t["special_ability_phase_stat_effects"] if a == key}
        assert actual.keys() == expected.keys()
        for k, value in expected.items():
            assert isclose(actual[k][0], value, rel_tol=1e-6)
            assert actual[k][1] == ("add" if k == "stat_armour" else "mult")
    files = dict(lock.files())
    subprocess.run(["lua5.1", str(root / "tests/locksmith.lua")],
                   input=files["script/battle/mod/ulu_locksmith.lua"], check=True)
    for path, obj in files.items():
        if path.endswith(".png"):
            size = (60, 130) if path.endswith(LOCKSMITH + ".png") else (
                (59, 59) if path.endswith(lock.HOLD + ".png") else (38, 38))
            assert obj[16:24] == b"".join(n.to_bytes(4, "big") for n in size)
    ledger = json.loads((root / "art/locksmith/requests.json").read_text())
    assert {d["export"] for d in ledger} == {k for k in files if k.endswith(".png")}
    for d in ledger:
        assert len({i["sha256"] for i in d["inputs"] if i["path"].startswith(
            ("ui/units/icons/", "ui/battle ui/ability_icons/"))}) == 2
        assert sha256(files[d["export"]]).hexdigest() == d["export_sha256"]
        assert sha256((root / "art/locksmith" / d["master"]).read_bytes()).hexdigest() == d["master_sha256"]
    print("PASS  The Locksmith, native healing cap, attack, target rules, armour and recruitment")
