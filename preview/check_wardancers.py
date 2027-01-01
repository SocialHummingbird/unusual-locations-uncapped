"""Keep the first 19 reviews intact and check the new location in the built pack."""
from hashlib import sha256
from struct import pack, unpack_from
import re
from xml.etree import ElementTree

from build_preview import SCRIPT, encode_pack, encode_table, wide
from locations import ECHOES, MASQUE, WARDANCERS, LAST_DANCE, LOCKSMITH
from records import read_table
import wardancers

PREVIOUS_SHA = "0a7c6e8c61942ed7bd1a89005fb546c8a2074cd287abdc4b0176050faf7c851b"
LOC = "text/db/uncapped_unusual_locations.loc"
ADDITION = re.compile(r"ulu_(?:loec_|last_dance|clearing|glade|captivating_dance|dance_(?:broken|chaos|skaven|nagash)|troupe_returns|last_step|"
                      r"wef_inf_(?:last_masque|spectral_wardancers)|tip_(?:dance_|glade|last_masque|troupe|end_times))"
                      r"|63732[123]20")


def old_script(lua):
    # Remove only the dedicated module, its data and its integration points.
    body = re.sub(r"(?ms)^-- A single discovery\. All four buildings.*?(?=^local function lord_in\()", "", lua.decode())
    body = re.sub(r'^    dance\.invasions = .*\n.*\n.*\n', '', body, flags=re.M)
    body = re.sub(r'(?s)if key == "end_times" then.*?elseif key == "crow" then', 'if key == "crow" then', body)
    body = re.sub(r'(?m)^(?:local dance = .*|    slots\.(?:clearing|glade|last_dance) = .*|'
                  r'    if s.kind == "dancers" then (?:return )?dance\..*|    batch.pool_entry = pool_entry|'
                  r' +dance\.(?:completed|restore|listen|pending|transfer)\(.*\))\n', '', body)
    for k in (ECHOES, MASQUE):
        body = body.replace(f'["{k}"]=true,', '')
    for k in ('clearing', 'glade', 'last_dance'):
        body = body.replace(f'{k}=true,', '')
    for k in ('dance_due','end_times'):
        body = body.replace(f' {k}="ulu_tip_{k}",', '')
    body = body.replace('Both location-specific regiments leave stock and replacement time to the game.',
                        'Only the Pits supply this pool entry. Stock and replacement time belong to the game.')
    body = body.replace('site.kind == "dancers" and site.phase ~= "clearing"', 'site.phase == "dancers"')
    body = body.replace('s.phase == "dancers" then\n            dance.depart(s, site, pb)',
                        's.phase == "dancers" and cm:pending_battle_cache_faction_is_defender(s.owner)\n'
                        '            and (pb:has_contested_garrison() or pb:siege_battle() or pb:battle_type() == "settlement_standard") then\n'
                        '            if close(s) then incident(site, "farewell") end')
    return body.encode()


def before_wardancers(files, read_text):
    """Subtract the Wardancer additions, then demand the exact previous PFH5
    digest. No second copy of the 16 MB pack or installed game assets needed.
    """
    old = files.copy()
    for key, data in wardancers.files():
        assert old.pop(key) == data, key
    old[SCRIPT] = old_script(files[SCRIPT])
    for path, data in files.items():
        if not path.startswith('db/'):
            continue
        table = path[3:].rsplit('_tables/', 1)[0]
        keep = []
        for row in read_table(data, table):
            if table == "incidents" and row[1] == "ulu_farewell":
                row = (*row[:2], "all/ulu_wardancers", *row[3:])
            if table == "units_to_groupings_military_permissions" and row[0] == "wh_dlc05_wef_cha_spellsinger_life_0":
                continue
            if not ADDITION.search(str(row)):
                keep.append(row)
        if table == "units_to_groupings_military_permissions":
            # These defenders already had permission through the mirror list.
            # Move them back to that sorted block for a byte-for-byte check.
            start = next(i+1 for i, row in enumerate(keep) if row[0] == LOCKSMITH)
            new = set(LAST_DANCE) - set(WARDANCERS)
            keep = ([r for r in keep[:start] if r[0] not in new]
                    + sorted([r for r in keep[:start] if r[0] in new] + keep[start:]))
        if keep:
            old[path] = encode_table(table, keep)
        elif table == "unit_variants_colours":
            del old[path]
    scene = ("A Shadowdancer leads a performance depicting a battle that hasn’t happened yet. "
             "In the last act the dancers wear your colours.")
    text = {k:v for k,v in read_text(files[LOC]).items() if not ADDITION.search(k)}
    text.update({
        "building_chains_encyclopedia_description_ulu_dancers": scene,
        "building_short_description_texts_short_description_ulu_dancers_1": scene,
        "incidents_localised_description_ulu_intro_dancers": scene + "\n\nTwo Wardancers join the garrison. "
            "Your armies gain +40% ambush defence here. The troupe waits as long as it takes, "
            "fights in the first defence of the settlement, then departs.",
        "effects_description_ulu_tip_dance": "[[col:green]]Ambush defence +40%% for your armies in this region[[/col]]",
        "effects_description_ulu_tip_last_dance": "[[col:yellow]]The troupe leaves after the first defence of this settlement[[/col]]",
        "incidents_localised_title_ulu_farewell": "The Last Step",
        "incidents_localised_description_ulu_farewell":
            "The last blade falls exactly as the Shadowdancer foretold. By dawn, the clearing is empty."})
    old[LOC] = b"\xff\xfeLOC\0" + pack("<II", 1, len(text)) + b"".join(
        wide(k)+wide(v)+b"\0" for k,v in sorted(text.items()))
    assert sha256(encode_pack(old)).hexdigest() == PREVIOUS_SHA, "data outside location 20 changed"
    return old


def check_wardancers(tables, texts, files):
    import json
    from check_art import pixels
    from wardancers import ART, SPELLS, BOUND, FADE, AURA
    from wardancer_models import BASE, DEFS, FOLDER

    # All nine originals have their own reference list, source and native export.
    ledger = json.loads((ART / "requests.json").read_text())
    assert len(ledger) == len({r["export_sha256"] for r in ledger}) == 9
    assert {r["export"] for r in ledger} == {k for k,v in wardancers.files() if k.endswith(".png")}
    for row in ledger:
        key = row["export"]
        raw = files[key]
        original = (ART / row["master"]).read_bytes()
        assert row["prompt"] and len(row["inputs"]) >= 2
        assert sha256(original).hexdigest() == row["master_sha256"] and sha256(raw).hexdigest() == row["export_sha256"]
        assert not {row["master_sha256"], row["export_sha256"]} & {i["sha256"] for i in row["inputs"]}
        size = ((380,214) if "/eventpics/" in key else (74,74) if "/buildings/" in key
                else (60,130) if "/units/" in key else (59,59))
        rgba = pixels(raw, *size)
        if size in ((74,74),(59,59)):
            assert min(rgba[3::4]) == 0 and max(rgba[3::4]) == 255 and len(set(rgba[3::4])) > 64
        else:
            assert len(set(rgba[::4])) > 24 and min(rgba[3::4]) == 255

    for key, blob in wardancers.files():
        if key.endswith((".wsmodel", ".xml.material", ".variantmeshdefinition")):
            doc = ElementTree.fromstring(blob)
            for node in doc.iter():
                ref = node.get("model") or node.text or ""
                if ref.startswith(FOLDER):
                    assert ref in files, ref
            if key.endswith(".wsmodel"):
                assert doc.find("geometry").text.endswith(".rigid_model_v2")
            if key.endswith("xml.material"):
                living = key.startswith((FOLDER+"paint_", FOLDER+"velvet"))
                assert ("_emissive_ghost" in doc.find("shader").text) != living
    for unit in (MASQUE, ECHOES):
        doc = ElementTree.fromstring(files[DEFS + unit + ".variantmeshdefinition"])
        assert {s.get("attach_point") for s in doc if s.get("attach_point")} == {"be_prop_1","be_prop_5"}
        for slot, (part, count) in zip(doc[:3], (("head", 5), ("torso", 5), ("legs", 3)), strict=True):
            assert slot.get("name") == part and len(slot) == count
            for i, choice in enumerate(slot, 1):
                key = choice.get("model")
                base = BASE + f"{part}/wef_wardancers_{part}_{i:02}"
                if unit == MASQUE and part != "head":
                    assert key == base + ".wsmodel"
                    continue
                model = ElementTree.fromstring(files[key])
                assert model.findtext("geometry") == base + ".rigid_model_v2"
                for lod in range(4):
                    materials = [m.text for m in model.findall(f"./materials/material[@lod_index='{lod}']")]
                    assert materials
                    if unit == MASQUE:
                        # Hair shares the head texture. The first model drops
                        # its alpha layer at distance and keeps the opaque face.
                        weights = 4 if lod < 2 else 2
                        paint = FOLDER + f"paint_{weights}_"
                        assert materials.count(paint + "0.xml.material") == 1
                        assert materials.count(paint + "1.xml.material") == int(i != 1 or lod < 2)
                    else:
                        assert all(m.startswith(FOLDER) and "paint_" not in m for m in materials)
        if unit == MASQUE:
            assert doc.find("./SLOT[@name='ornament']/VARIANT_MESH").get("model") == FOLDER + "masque.wsmodel"
            assert all(v.get("model").startswith(FOLDER+"masque_") for v in doc[0])
    def pixel(name, x, y):
        dds = files[FOLDER + name + ".dds"]
        assert dds[:4] == b"DDS "
        height, width = unpack_from("<II", dds, 12)
        assert len(dds) == 128 + width * height * 4 and x < width and y < height
        return unpack_from("3B", dds, 128 + (width * y + x) * 4)

    # The eye holes should let the dark eye sockets show through. A bright
    # unit dye alone leaves the old dark tattoos visible across the paint.
    for y in (67, 235, 404):
        assert pixel("paint", 94, y) == (0, 0, 255)
        assert min(pixel("skin", 94, y)) > 191
        assert pixel("paint", 123, y) == (0, 0, 0)
        assert max(pixel("skin", 123, y)) < 48
        assert 50 < pixel("skin", 94, y + 26)[1] < 92
    assert pixel("paint", 400, 100) == (0, 240, 0)
    red, green, blue = pixel("velvet", 48, 48)
    assert red > 5 * max(green, blue)
    model = files[FOLDER+"masque.rigid_model_v2"]
    assert model[:4]==b"RMV2" and model[12:24].rstrip(b"\0")==b"humanoid01b"
    assert unpack_from("<I",model,168+12)[0]>200
    assert any(row[0] is None and row[12]==MASQUE and row[1:7]==(38,27,43,27,21,27)
               and row[8:11] == (212,236,252)
               for row in tables["unit_variants_colours"])
    units = {r[14]:r for r in tables["main_units"]}
    land = {r[7]:r for r in tables["land_units"]}
    weapon = {r[2]:r for r in tables["melee_weapons"]}
    assert units[MASQUE][13:16] == (1200,MASQUE,300)
    assert land[MASQUE][4]==36 and land[MASQUE][10:12]==(44,32)
    assert weapon[MASQUE][1:5]==(12,MASQUE,18,18)
    assert {a for a,u,_ in tables[wardancers.ABILITIES] if u==MASQUE} == {
        "wh_dlc05_unit_abilities_the_shadows_coil","wh_dlc05_unit_abilities_woven_mist"}
    assert weapon[MASQUE][13] and weapon[ECHOES][13]
    assert land[ECHOES][42]==55 and land[ECHOES][1]=="wh_main_body_0"
    assert ("unbreakable",ECHOES) in tables["unit_attributes_to_groups_junctions"]
    assert not any(ECHOES in row for row in tables["units_to_groupings_military_permissions"])
    spec = {r[0]:r for r in tables["unit_special_abilities"]}
    for suffix, (title, _, count, _) in SPELLS.items():
        key = "ulu_loec_" + suffix
        assert spec[key][3]==count and spec[key][23]==0 and spec[key][30]==0
        assert ("enable",key+"_charge",key) in tables["effect_bonus_value_military_force_ability_junctions"]
        assert texts["unit_abilities_onscreen_name_"+key]==title
    assert spec["ulu_loec_encore"][1:4]==(60.,0.,1) and not spec["ulu_loec_encore"][12]
    assert spec["ulu_loec_encore"][13] and spec["ulu_loec_encore"][21]==ECHOES
    assert next(r[8] for r in tables["unit_abilities"] if r[0]==BOUND)
    assert spec[AURA][4]==30 and spec[AURA][18]
    assert ("out_of_melee", AURA) in tables["special_ability_to_invalid_usage_flags"]
    phase = {r[2]:r for r in tables["special_ability_phases"]}
    assert phase[BOUND][0]==60 and phase[FADE][10:12]==(10000,500)
    assert {stat:round(n,2) for key,n,stat,op in tables["special_ability_phase_stat_effects"] if key==AURA} == {
        "stat_melee_defence":-12,"stat_morale":-10,"scalar_speed":.7}
    assert len(LAST_DANCE)==10 and len(set(LAST_DANCE))==7
    victory = texts["incidents_localised_description_ulu_last_step"]
    assert "permanently" in victory and "1 use per battle" in victory and "Loec’s Last Masque" in victory
    for name in ("dancers", "clearing"):
        description = texts["building_short_description_texts_short_description_ulu_"+name+"_1"]
        assert not any(secret in description for secret in ("The Last Dance", "Loec", "Glade", "Dryads"))
    assert all(sum(count for count,key in army)==19 for invasion in wardancers.INVASIONS.values() for army in invasion[2:])
    print("PASS  Wardancers, nine original images, fixed regimental colours, spirits and six defence abilities")
