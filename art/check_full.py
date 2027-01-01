"""Verify all 154 original designs and their bindings in the local preview.

Run with --verify-local to include the private submissions, both reference
attachments for each request, model frames and unsuccessful studies.
"""

import argparse
import sys
from collections import Counter
from copy import deepcopy
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "preview"))
from check_art import REDRAW_PACK, before_redraw
from events import DANCE_PICTURES, DILEMMAS, INCIDENTS
from locations import LOCATIONS, OUTCOMES
from package import ART, PORTRAIT, ROOT, catalogue, digest, ledger_icon, standards
from pilot import (
    AGENT_CARD,
    DEFAULT_DATA,
    FAMILIES,
    GOAT_CARD,
    originals,
    read_json,
    require,
    unpack,
    verify_master,
)
from records import read_table

PACK = ROOT / "dist-preview/uncapped_unusual_locations.pack"
WORKS = {w.path: w for w in (*catalogue(), *standards(), ledger_icon()) if w.batch <= 7}
LOCAL = ROOT / "dist-preview/location-review"
EXTRA = {GOAT_CARD: AGENT_CARD, next(w.path for w in WORKS.values() if w.width == 128): PORTRAIT}
GROUPS = (
    (5, 10, 17, 27, 31, 45, 57, 58),
    (11, 24, 21, 50, 26, 42, 30, 65),
    (14, 15, 18, 32, 37, 38, 39, 47),
    (12, 20, 22, 28, 49, 52, 59, 67),
    (13, 23, 25, 29, 48, 54, 56, 61),
    (40, 44, 51, 53, 62, 64, 66, 70),
)


def check_pair(inputs, refs, work, tag):
    pair = [i for i in inputs if i["role"] == "vanilla"]
    require(len(pair) == len({i["sha256"] for i in pair}) == 2, f"{tag} reference pair")
    prefix = FAMILIES.get(work.width, ("ui/campaign ui/ancillaries/",))
    for i in pair:
        key = i["pack"], i["internal"]
        require(i["internal"].startswith(prefix) and refs.get(key) == i["sha256"], f"{tag} {key}")
    if work.width == 74:
        require(
            any(i["internal"].startswith("ui/buildings/icons/minor_cult_") for i in pair),
            f"{tag} missing an Unusual Location",
        )
    return pair


def check_attempt(r, attempts, refs, prior):
    tag, key, files, args = r["id"], r["key"], r["inputs"], r["args"]
    w = WORKS[r["output"]]
    require(r["tool"] == "image_gen.imagegen" and r["build"] == "27229048", tag)
    require(r["batch"] == w.batch and r["origin"] == w.number and w.number in GROUPS[r["group"] - 1], tag)
    require(key == {380: "e", 74: "i", 60: "u"}[w.width] + f"{w.number:02}" and tag[:-1] == key, tag)
    require(args["transparent_background"] == (w.width == 74), tag)
    require(len(files) == len(r["roles"]) == (5 if key in {"e58", "u58"} else 3), tag)
    require(args["referenced_image_paths"] == [i["file"] for i in files], f"{tag} attachments")
    require(len(set(args["referenced_image_paths"])) == len(files), tag)
    for n, role in enumerate(r["roles"], 1):
        require(role and f"Image {n} — {role}" in args["prompt"], f"{tag} input {n}")
    for item in files:
        require(LOCAL in (LOCAL / item["file"]).resolve().parents, f"{tag} private path")
    target = files[0]
    if r["parent"]:
        parent = attempts[r["parent"]]
        require(
            parent["outcome"] == "reject" and parent["key"] == key and parent["received"] <= r["submitted"], tag
        )
        require(target["role"] == "study" and target["sha256"] == parent["sha256"], f"{tag} parent")
        require(target["internal"] == f"studies/{r['parent']}.png", tag)
    else:
        require(target["role"] == "baseline" and target["internal"] == w.path, tag)
        require(target["sha256"] == sha256(prior[w.path]).hexdigest(), f"{tag} starting preview")
    pair = check_pair(files, refs, w, tag)
    require(files[1:3] == pair, f"{tag} attachment order")
    for src in pair:
        require(src["file"] == "art-plan/references/" + src["internal"], tag)
    for n, src in enumerate(files[3:], 1):
        require(src["role"] == "model" and src["internal"] == f"model/model-{n}-crop.png", tag)
    require(r["decision"] and r["selected"] == (r["outcome"] == "select"), tag)
    if r["outcome"] == "no image":
        require("sha256" not in r and "generation" not in r and not r["selected"], tag)
        return
    require(r["submitted"] <= r["received"] and r["generation"].endswith(".png"), tag)
    require(r["sha256"] not in refs.values() and r["export_sha256"] not in refs.values(), tag)
    if r["selected"]:
        verify_master(r, w.master)
        require((r["master"], r["pixels"]) == (w.source, [w.width, w.height]), tag)
        require(digest(w.export) == r["export_sha256"], tag)
        require(args["prompt"].strip() in (w.base / "PROMPTS.md").read_text(), tag)
        with Image.open(w.master) as im:
            require(list(im.size) == r["size"] and im.mode == r["mode"], tag)
            if w.width != 74:
                require(abs(im.width / im.height - w.width / w.height) < 0.003, f"{tag} framing")
    else:
        require(r["outcome"] == "reject", tag)


def check_local(r):
    tag = r["id"]
    folder = LOCAL / "full-art"
    raw = read_json(folder / "receipts" / (tag + ".json"))
    for field in ("id", "key", "build", "tool", "parent", "submitted", "output", "roles"):
        require(raw[field] == r[field], f"{tag} original {field}")
    paths = [str(LOCAL / i["file"]) for i in r["inputs"]]
    require(raw["args"] == dict(r["args"], referenced_image_paths=paths), f"{tag} actual tool arguments")
    for file, original, path in zip(r["inputs"], raw["inputs"], paths, strict=True):
        expected = dict(file, path=path)
        del expected["file"]
        require(expected == original and digest(Path(path)) == original["sha256"], f"{tag} {path}")
    if r["outcome"] == "no image":
        require(raw.get("error") and "file" not in raw, tag)
        return
    for field in ("received", "generation", "sha256", "size", "mode"):
        require(raw[field] == r[field], f"{tag} {field}")
    require(Path(raw["file"]) == folder / f"studies/{tag}.png", tag)
    verify_master(r, Path(raw["file"]))
    require(digest(folder / f"exports/{tag}.png") == r["export_sha256"], tag)
    compared = [Path(x) for x in read_json(folder / f"compare/{tag}.json")]
    require(compared[0] == folder / f"baseline/{r['key']}.png", tag)
    require(folder / f"exports/{tag}.png" in compared[1:], tag)
    require(all(Path(i["path"]) in compared[1:] for i in raw["inputs"][1:3]), tag)
    require((folder / f"compare/{tag}.png").is_file(), tag)


def check_bindings(packed):
    def table(name):
        return read_table(packed[f"db/{name}_tables/uncapped_unusual_locations"], name)

    def index(name, first, second):
        rows = table(name)
        mapping = {row[first]: row[second] for row in rows}
        require(len(mapping) == len(rows), f"Duplicate {name} mapping")
        return mapping

    entries = (*LOCATIONS, *OUTCOMES)
    require((len(LOCATIONS), len(OUTCOMES)) == (71, 306), "Location catalogue")
    slots = index("slot_set_items", 0, 4)
    buildings = index("building_culture_variants", 0, 3)
    # The glass also has three auxiliary garrison slots and one variant for
    # every eligible reflection. They all use its original slot art.
    extra = {n: slots[n] for n in slots.keys() - {s.id for s in entries}}
    # The owner’s empty recruitment slot is populated from script. Its
    # visible icon is still the original cairn or oath belonging to the cult.
    if "db/building_units_allowed_tables/uncapped_unusual_locations" in packed:
        require(63772222 in extra and extra.pop(63772222) is None, "Cairn recruitment slot")
    require(extra == dict.fromkeys(range(63739960, 63739963), "ulu_empty_reflection_1"), "Mirror slots")
    glass = buildings.keys() - {f"ulu_{s.key}_1" for s in entries}
    require("ulu_empty_reflection_1" in glass and len(glass) > 1, "Empty reflection")
    for key in glass:
        require(
            (key.startswith("ulu_reflect_") or key == "ulu_empty_reflection_1")
            and buildings[key] == LOCATIONS[63].icon,
            key,
        )
    special = {"clearing": "ulu_departed_clearing", "last_dance": "ulu_last_dance", "glade": "ulu_glade_remembrance"}
    for entry in entries:
        site = LOCATIONS[entry.id % 100 - 1]
        level = f"ulu_{entry.key}_1"
        require(slots[entry.id] == level and buildings[level] == entry.icon == special.get(entry.key, site.icon), entry.key)
        require(f"ui/buildings/icons/{entry.icon}.png" in packed, level)
    intros = {f"intro_{s.key}": (s.key,) for s in LOCATIONS}
    owners = {entry.key: entry.icon for entry in entries}
    for name, keys, field in (("incidents", intros | INCIDENTS, 2), ("dilemmas", DILEMMAS, 4)):
        events = index(name, 1, field)
        require(len(events) == len(keys), name)
        for event, (slug, *_) in keys.items():
            if name == "incidents":
                slug = DANCE_PICTURES.get(event, slug)
            picture = events["ulu_" + event]
            require(picture == "all/" + owners[slug] and f"ui/eventpics/{picture}.png" in packed, event)
    print(
        f"PASS  71 initial and {len(OUTCOMES)} later buildings, {len(glass)} glass variants, "
        f"71 discoveries, {len(INCIDENTS)} further incidents "
        f"and {len(DILEMMAS)} dilemmas resolve to the intended designs."
    )


def check_archives(packed):
    designs, pixels, sources = {}, set(), set()
    for batch in range(1, 8):
        base = ART / f"batch-{batch:02}"
        rows = read_json(base / "exports.json")
        if batch == 1:
            rows += read_json(base / "standards.json") + [read_json(base / "ledger.json")]
        numbers = [w.number for w in WORKS.values() if w.batch == batch and w.width == 380]
        name = f"Unusual Locations Uncapped - Art {min(numbers):02}-{max(numbers):02}.zip"
        with ZipFile(PACK.parent / name) as z:
            expected = {
                p.relative_to(base).as_posix()
                for p in base.rglob("*")
                if p.is_file() and p.suffix in {".html", ".md", ".json", ".png", ".svg"}
            }
            require(set(z.namelist()) == expected and len(z.namelist()) == len(expected), name)
            for path in expected:
                require(z.read(path) == (base / path).read_bytes(), path)
            for row in rows:
                path = row["path"]
                w = WORKS[path]
                require(w.base == base and w.source == row["source"] and path not in designs, path)
                require(row.get("also_packed_as") == EXTRA.get(path), path)
                require(row["source_sha256"] == digest(w.master) and row["source_sha256"] not in sources, path)
                require(packed[path] == w.export.read_bytes() and row["sha256"] == digest(w.export), path)
                sources.add(row["source_sha256"])
                designs[path] = row
                with Image.open(BytesIO(packed[path])) as img:
                    require(
                        img.mode == "RGBA" and img.size == (w.width, w.height) == tuple(row["pixels"]), path
                    )
                    alpha = img.getchannel("A")
                    if w.width in (59, 74):
                        require(alpha.getextrema() == (0, 255), path)
                        if w.width == 74:
                            x, y, right, bottom = alpha.getbbox()
                            require(min(x, y, 74 - right, 74 - bottom) >= 3, f"{path} margin")
                            # The individually reviewed marks retain their original margins.
                            minimum = 63 if row["crop"].startswith("open ink cuts") else 56
                            require(minimum <= max(right - x, bottom - y) <= 66, f"{path} ink bounds")
                    else:
                        require(alpha.getextrema() == (255, 255), path)
                    pixels.add(sha256(img.tobytes()).digest())
    require(designs.keys() == WORKS.keys() and len(pixels) == len(sources) == 154, "Design coverage")
    for path, alias in EXTRA.items():
        require(packed[path] == packed[alias], f"Mismatched duplicate of {path}")
    images = {path for path in packed if path.endswith(".png")}
    require(len(images - designs.keys() - set(EXTRA.values())) == 22, "Unrelated icons")
    print("PASS  Seven source archives, 154 distinct decoded designs, 156 packed paths and 22 other icons.")
    return designs


def check_rejections(attempts, refs, prior):
    sample = next(r for r in attempts.values() if r["selected"] and r["parent"] and r["key"][0] == "e")
    icon = next(r for r in attempts.values() if r["key"].startswith("i"))
    for case in ("missing input", "different panel", "changed input", "edited master", "wrong order"):
        r = deepcopy(sample)
        if case == "missing input":
            r["inputs"].pop()
        elif case == "different panel":
            r["inputs"][1] = icon["inputs"][1]
            r["args"]["referenced_image_paths"][1] = r["inputs"][1]["file"]
        elif case == "changed input":
            r["inputs"][2]["sha256"] = "0" * 64
        elif case == "edited master":
            r["sha256"] = "0" * 64
        else:
            r["args"]["referenced_image_paths"].reverse()
        try:
            check_attempt(r, attempts, refs, prior)
        except ValueError:
            continue
        raise AssertionError("Accepted " + case)
    print("PASS  Rejected missing, miscategorised, changed and reordered attachments and unrecorded edits.")


def audit(data, local):
    book = read_json(ART / "full-requests.json")
    packed = unpack(PACK)
    # The full-art comparison belongs to r2.9. Check the working UI as well.
    redraw = unpack(ROOT / REDRAW_PACK)
    prior = before_redraw(ROOT, redraw)
    from locksmith import files as locksmith_files
    extra = {k: v for k, v in locksmith_files() if k.startswith("ui/")}
    require(len(extra) == 6 and not extra.keys() & redraw.keys(), "Locksmith artwork")
    from wardancers import files as wardancer_files
    troupe = {k: v for k, v in wardancer_files() if k.startswith("ui/")}
    require(len(troupe) == 9 and not troupe.keys() & (redraw.keys() | extra.keys()), "Wardancer artwork")
    from caskguard import files as caskguard_files
    inn = {k: v for k, v in caskguard_files() if k.startswith("ui/")}
    require(len(inn) == 2 and not inn.keys() & (redraw.keys() | extra.keys() | troupe.keys()), "Caskguard artwork")
    from bellringers import files as bellringer_files
    squadron = dict(bellringer_files())
    require(len(squadron) == 1 and not squadron.keys() & (redraw.keys() | extra.keys() | troupe.keys() | inn.keys()),
            "Bellringers artwork")
    wreck = read_json(ART / "batch-08/requests.json")
    additions = {w.path: w for w in catalogue() if w.number == 71}
    ship = {key: (work.base / key).read_bytes() for key, work in additions.items()}
    require(len(ship) == len(wreck) == 2 and {a["export"] for a in wreck} == ship.keys(), "Wreck designs")
    require({k: v for k, v in packed.items() if k.startswith("ui/")} ==
            {k: v for k, v in redraw.items() if k.startswith("ui/")} | extra | troupe | inn | squadron | ship,
            "Working artwork differs outside the Locksmith, Wardancer, Caskguard, Bellringers and Wreck reviews")
    check_bindings(packed)
    designs = check_archives(redraw)
    if local:
        frozen = LOCAL / "full-art/baseline" / PACK.name
        require(digest(frozen) == book["baseline"] and prior == unpack(frozen), "Frozen preview")
    attempts = {r["id"]: r for r in book["attempts"]}
    require(len(attempts) == len(book["attempts"]), "Duplicate attempt")
    require(book["root"] == str(LOCAL.relative_to(ROOT)) and book["build_id"] == "27229048", "Build")
    keys = [k + f"{n:02}" for group in GROUPS for n in group for k in ("eiu" if n == 58 else "ei")]
    require(book["order"] == keys and len(book["comparisons"]) == 7 and all(book["comparisons"]), "Groups")
    prior_records = {}
    for key, row in book["retained"].items():
        records = read_json(ROOT / row["ledger"])["attempts"]
        (r,) = [item for item in records if item["id"] == row["id"] and item["selected"]]
        require(row["output"] == r["output"] and row["decision"], key)
        prior_records[key] = r
    locksmith = read_json(ART / "locksmith/requests.json")
    checks = []
    for request in wreck:
        work = additions[request["export"]]
        inputs = request["inputs"]
        icon = work.width == 74
        prefix = "ui/buildings/icons/" if icon else "ui/eventpics/"
        require(request["tool"] == "imagegen" and request["outcome"] == "select"
                and request["transparent_background"] == icon, request["id"])
        require(len({i["sha256"] for i in inputs}) >= 2 and all(
            i["path"].startswith(prefix) for i in inputs), request["id"])
        require(work.source == request["master"] and digest(work.base / work.source) == request["master_sha256"]
                and sha256(ship[work.path]).hexdigest() == request["export_sha256"], request["id"])
        with Image.open(BytesIO(ship[work.path])) as tile:
            require(tile.size == (work.width, work.height), work.path)
            if icon:
                require(tile.getchannel("A").getextrema() == (0, 255), work.path)
        checks.append({"inputs": [dict(i, internal=i["path"], role="vanilla") for i in inputs]})
    for request in locksmith:
        inputs = request["inputs"]
        prefix = "ui/units/icons/" if request["id"] == "locksmith" else "ui/battle ui/ability_icons/"
        if request["id"] == "locksmith":
            subject, *inputs = inputs
            require(subject["path"] == "ui/eventpics/all/ulu_moulder_pits.png"
                    and sha256(redraw[subject["path"]]).hexdigest() == subject["sha256"], "Pits painting")
        require(len(inputs) == 2 and all(i["path"].startswith(prefix) for i in inputs), request["id"])
        checks.append({"inputs": [dict(i, internal=i["path"], pack="ui.pack", role="vanilla") for i in inputs]})
    dancers = read_json(ART / "wardancers/requests.json")
    require({r["export"] for r in dancers} == troupe.keys(), "Wardancer exports")
    for request in dancers:
        inputs = request["inputs"]
        prefix = request["export"].rsplit("/", 1)[0] + "/"
        pack = "ui.pack"
        if prefix == "ui/eventpics/all/":
            prefix, pack = "ui/eventpics/wef/", "ui2.pack"
            *inputs, original = inputs
            require(original["path"] == "ui/eventpics/all/ulu_wardancers.png"
                    and sha256(redraw[original["path"]]).hexdigest() == original["sha256"], "Troupe painting")
        require(len(inputs) == 2 and all(i["path"].startswith(prefix) for i in inputs), request["id"])
        checks.append({"inputs": [dict(i, internal=i["path"], pack=pack, role="vanilla") for i in inputs]})
    for folder, exports in (("caskguard", inn), ("bellringers", squadron)):
        records = read_json(ART / folder / "requests.json")
        require({r["export"] for r in records} == exports.keys(), folder + " exports")
        for request in records:
            inputs = request["inputs"]
            prefix = request["export"].rsplit("/", 1)[0] + "/"
            require(len(inputs) == len({i["sha256"] for i in inputs}) == 3
                    and all(i["path"].startswith(prefix) for i in inputs), request["id"])
            require(digest(ART / folder / request["master"]) == request["master_sha256"]
                    and sha256(exports[request["export"]]).hexdigest() == request["export_sha256"], request["id"])
            checks.append({"inputs": [dict(i, internal=i["path"], pack="ui.pack", role="vanilla") for i in inputs]})
    refs = originals(data, [*attempts.values(), *prior_records.values(), *checks])
    require(not {sha256(b).hexdigest() for b in (inn | squadron).values()}.intersection(refs.values()), "Original regiment art")
    for design in checks:
        for item in design["inputs"]:
            key = (item["pack"], item["internal"])
            require(refs.get(key) == item["sha256"], f"Reference source {key}")
    require(not {sha256(b).hexdigest() for b in extra.values()}.intersection(refs.values()),
            "Unmodified reference in Locksmith artwork")
    selected = set()
    for r in attempts.values():
        check_attempt(r, attempts, refs, prior)
        if local:
            check_local(r)
        if r["selected"]:
            path = r["output"]
            require(r["crop"] == designs[path]["crop"] and path not in selected, path)
            selected.add(path)
    require(selected == {p for p in prior if redraw[p] != prior[p]}, "Unexpected changes in r2.9")
    unchanged = set()
    for key, r in prior_records.items():
        w = WORKS[r["output"]]
        check_pair(r["inputs"], refs, w, key)
        verify_master(r, w.master)
        require(w.export.read_bytes() == prior[w.path] == packed[w.path], key)
        if local:
            paths = [Path(path) for path in read_json(LOCAL / f"full-art/compare/{key}.json")]
            require(LOCAL / f"full-art/baseline/{key}.png" in paths, key)
            require(
                all(
                    LOCAL / "art-plan/references" / i["internal"] in paths
                    for i in r["inputs"]
                    if i["role"] == "vanilla"
                ),
                key,
            )
        unchanged.add(w.path)
    require(
        len(unchanged) == len(prior_records) == 57 and selected | unchanged == WORKS.keys(), "Prior coverage"
    )
    require(
        not set(refs.values()).intersection(sha256(v).hexdigest() for v in packed.values()), "Packed original"
    )
    outcome = Counter(r["outcome"] for r in attempts.values())
    require(outcome == {"select": 97, "reject": 14, "no image": 1}, "Unrecorded request")
    check_rejections(attempts, refs, prior)
    print(
        f"PASS  {len(refs)} vanilla references, {len(attempts)} submissions, {len(selected)} selected, "
        f"{len(unchanged)} retained. Local receipts {'checked' if local else 'skipped'}."
    )
    print("SHA-256", digest(PACK))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=DEFAULT_DATA)
    parser.add_argument("--verify-local", action="store_true")
    opts = parser.parse_args()
    audit(opts.data, opts.verify_local)
