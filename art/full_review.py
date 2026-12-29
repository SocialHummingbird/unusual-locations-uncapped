"""Build the private, file:// illustration reader and complete the existing checklist.

The reader uses the frozen art-plan inventory. It is intentionally local. It
links the inspected game originals but never packages them with the mod.
"""

import csv
import json
import os
import sys
from collections import Counter
from io import StringIO
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "preview"))
from check_card_captures import BATTLES, ITEMS
from check_clean_art import CLEAN, SESSIONS
from check_full import ART, LOCAL, PACK, ROOT, WORKS, digest, read_json
from check_full_captures import CHOICES, DILEMMAS, FORMS, INCIDENTS, NOTICES
from full_art_evidence import BASE, INDEX, LEDGER, decisions
from locations import LOCATIONS

DIR = LOCAL / "full-art"
PLAN = LOCAL / "art-plan"
CHECKLIST = LOCAL / "full-visual-rework-checklist.csv"
FROZEN = DIR / "baseline"
CAPTAINS = ("u58", "u60luna")


def relative(path, start=DIR):
    assert path.is_file(), path
    return Path(os.path.relpath(path, start)).as_posix()


def reference(ref, attempt):
    path = PLAN / ref["src"]
    (used,) = (
        attempt["roles"][i]
        for i, item in enumerate(attempt["inputs"])
        if item["role"] == "vanilla" and ref["sha"] == item["sha256"]
    )
    assert digest(path) == ref["sha"]
    return {**ref, "src": relative(path), "role": used}


def source_row(key, plan, data, original, record):
    item = data["designs"][key]
    new = item["action"] == "redraw"
    attempt, other = record
    before = FROZEN / (key + ".png")
    work = WORKS[item["packed"][0]]
    assert item["attempt"] == attempt["id"] and item["master_sha256"] == digest(work.master)
    assert item["export_sha256"] == digest(work.export)
    assert plan["art"]["path"] == work.path and plan["art"]["sha"] == digest(before)
    assert new == (digest(before) != digest(work.export))
    refs = [reference(ref, attempt) for ref in plan["refs"]]
    assert [r["sha"] for r in refs] == item["references"]
    original["Inputs checked"] = f"Both originals verified, build {data['build']}"
    original["Future attempt or record"] = f"{item['record']} · {item['attempt']}"
    original["Decision and reason"] = ("Redrawn. " if new else "Kept. ") + item["reason"]
    original["Final master and export"] = f"{item['master']} | {item['export']}"
    original["Verified in rebuilt pack"] = (
        f"{len(item['packed'])} path(s) matched, SHA-256 {item['export_sha256']}"
    )
    notes = []
    if key in CAPTAINS:
        notes.append(
            "When first in the garrison the card can use the commander's name on hover. "
            "The unit ID, artwork and battle title match."
        )
    if key in ("u58", "u60", "u60luna"):
        notes.append("The 2D battle porthole can stay on the general when selecting a defender.")
    if key == "u58":
        notes.append("The live 3D battle portrait shows a close crop of the Knight’s equipment.")
    if key in ("u68", "p68"):
        notes.append("The 2D portrait displays correctly. The live 3D battle portrait shows the Goat’s legs.")
    original["Final check"] = "Pass with display note" if notes else "Pass"
    original["Notes"] = " · ".join([f"full-art/index.html#{work.number:02}", *notes])
    for scale in ("140", "160"):
        paths = [relative(BASE / scale / p, LOCAL) for p in item[scale]]
        original[scale + "% evidence"] = " | ".join(paths)
    assert original["Location ID"] == f"{work.number:02}"
    assert original["Starting SHA-256"] == digest(before)
    assert (original["Work required"] == "Redraw") == new
    assert ([original["Duplicate path"]] if original["Duplicate path"] else []) == item["packed"][1:]
    row = {
        "key": key,
        "type": original["Type"],
        "name": work.name,
        "width": work.width,
        "height": work.height,
        "old": relative(before),
        "now": relative(work.export),
        "source": relative(work.master),
        "hash": item["export_sha256"],
        "refs": refs,
        "brief": plan["brief"],
        "new": new,
        "reason": item["reason"],
        "record": relative(ROOT / item["record"]),
        "attempt": item["attempt"],
        "packed": item["packed"],
        "mixed": relative(DIR / "compare" / ((item["attempt"] if new else key) + ".png")),
        "variants": [],
        "models": [],
    }
    for trial in other:
        info = {
            "id": trial["id"],
            "outcome": trial["outcome"],
            "reason": trial["decision"],
            "receipt": relative(DIR / "receipts" / (trial["id"] + ".json")),
        }
        if trial["outcome"] != "no image":
            info["study"] = relative(DIR / "studies" / (trial["id"] + ".png"))
            info["strip"] = relative(DIR / "compare" / (trial["id"] + ".png"))
        row["variants"].append(info)
    if new:
        row["models"] = [relative(LOCAL / f["file"]) for f in attempt["inputs"] if f["role"] == "model"]
    strip = Path(row["mixed"])
    order = [Path(p) for p in read_json(DIR / strip.with_suffix(".json"))]
    (featured,) = (n for n, p in enumerate(order, 1) if p.name == strip.name)
    row["position"] = featured
    row["sequence"] = [{"path": relative(p), "name": p.stem} for p in order]
    return row


def clips(site, data, scale):
    ids = {s for d in data["designs"].values() if d["location"] == site["id"] for s in d[scale]}
    folder = BASE / scale
    panels = {}
    for name in sorted(ids):
        img = folder / name
        key = img.stem
        record = {"pic": relative(img)}
        if not name.startswith("events"):
            record["log"] = relative(folder / "logs" / (key + ".txt"))
            if not name.startswith("battles"):
                record["screen"] = relative(DIR / "screens" / scale / (key + ".webp"))
        panels[name[:-4]] = record
    return panels


def panel_labels():
    labels = {}
    for tag, (index, phase) in CHOICES.items():
        _, title, _, *options = DILEMMAS[tag]
        n = FORMS[phase].id % 100
        labels[f"panels/{n:02}-choice-{tag}"] = f"{title} · {options[index - 1][0]}"
        labels[f"forms/{n:02}-{phase}"] = FORMS[phase].name
    for tag, phase in NOTICES.items():
        n = FORMS[phase].id % 100
        labels[f"panels/{n:02}-incident-{tag}"] = INCIDENTS[tag][1]
        labels[f"forms/{n:02}-{phase}"] = FORMS[phase].name
    for tag, (_, unit) in BATTLES.items():
        labels["battles/" + tag] = unit + " · Manual battle"
        if not tag.startswith("ulu-ror"):
            labels["battles/" + tag + "-3d"] = unit + " · 3D portraits enabled"
    for tag, (_, title) in ITEMS.items():
        labels[f"cards/{tag[:2]}-reward-{tag[3:]}"] = title + " · Dilemma"
        for step, label in [
            ("pool", "Inventory"),
            ("assigned", "Equipped"),
            ("prebattle", "Before battle"),
            ("on-unit", "Assigned to a regiment"),
        ]:
            labels[f"cards/{tag}-{step}"] = title + " · " + label
    return labels


def clean_views():
    sections = [
        (
            "A new campaign",
            (
                "The game opened as the Host of Nagash. A quick save made on turn one was "
                "loaded after restarting the game. The Black Pyramid, treasury and missions carried over. The "
                "turn advanced normally."
            ),
            [
                ("fresh-start", "Path to Glory at the Black Pyramid"),
                ("fresh-save", "Turn one before restarting"),
                ("fresh-reload", "Turn one after the restart"),
                ("fresh-turn", "Turn two in the Great Mortis Delta"),
            ],
        ),
        (
            "An existing campaign at 140%",
            (
                "This Reikland save predates the artwork pass. The starting pack "
                "saved it again with the Fightin’ Pit on two of three recruits. The new build loaded that copy "
                "with the same count and the Long Range Waaagh! still in Eilhart."
            ),
            [
                ("prior-pit", "Starting preview · Two recruits"),
                ("clean-pit", "New preview · Two recruits"),
                ("prior-waaagh", "Starting preview · Long Range Waaagh!"),
                ("clean-waaagh", "New preview · Long Range Waaagh!"),
            ],
        ),
        (
            "Karl orders Halberdiers",
            (
                "I placed the third local order after loading the save. On the next turn "
                "the incident appeared with the Pit painting. The Halberdiers arrived at rank five and the Pit "
                "returned to zero of three."
            ),
            [
                ("clean-hire", "Recruitment Options · Two of three"),
                ("clean-champion", "Who’s Next? · Altdorf"),
                ("clean-halberdiers", "New Halberdiers · Unit rank five"),
                ("clean-count", "Fightin’ Pit · Zero of three"),
            ],
        ),
        (
            "Four neighbouring settlements at 160%",
            (
                "An additional copy started with staged locations. "
                "I saved it under the starting pack alone and reloaded that save under the finished pack alone. "
                "The door, the bridge and the Knight’s card changed. The inn, the burned coach, Judy and Luna "
                "kept their artwork."
            ),
            [
                (prefix + "-" + name, label + " · " + alt)
                for name, alt in (
                    ("door", "Door left alone in Eilhart"),
                    ("knight", "Ubersreik’s bridge"),
                    ("garrison", "The Knight, Luna and Judy in the garrisons"),
                    ("coach", "The Black Coach’s Remains"),
                    ("inn", "Grunburg’s inn"),
                )
                for prefix, label in (("prior", "Starting preview"), ("clean", "New preview"))
            ],
        ),
    ]
    sessions = read_json(SESSIONS)
    frames = {k: v for run in sessions.values() for k, v in run["captures"].items()}
    result = []
    for title, text, items in sections:
        images = []
        for name, alt in items:
            path = CLEAN / (name + ".png")
            assert frames.pop(path.name) == digest(path)
            images.append({"pic": relative(path), "alt": alt})
        result.append({"title": title, "text": text, "images": images})
    assert not frames
    return result


def build():
    plan = read_json(PLAN / "works.json")
    ledger = read_json(LEDGER)
    data = read_json(INDEX)
    assert data["preview_sha256"] == digest(PACK) and data["requests_sha256"] == digest(LEDGER)
    assert data["baseline_sha256"] == plan["build"] == digest(FROZEN / PACK.name)
    with (FROZEN / CHECKLIST.name).open(encoding="utf-8-sig", newline="") as f:
        original = list(csv.DictReader(f))
    by_path = {r["Original path in pack"]: r for r in original}
    records = {
        a["output"]: (k, a, [x for x in ledger["attempts"] if x["key"] == k]) for k, _, _, a, _ in decisions()
    }
    assert records.keys() == by_path.keys() and len(by_path) == len(original) == 154
    sites = []
    for i, site in enumerate(plan["sites"]):
        number = site["id"]
        loc = LOCATIONS[i]
        assert number == i + 1 == loc.id % 100 and loc.name == site["title"]
        designs = []
        for design in site["designs"]:
            path = design["art"]["path"]
            key, record, others = records[path]
            designs.append(source_row(key, design, data, by_path[path], (record, others)))
        sites.append(
            {
                "id": f"{number:02}",
                "slug": loc.key,
                "title": site["title"],
                "story": site["story"],
                "group": site["batch"],
                "designs": designs,
                "views": {scale: clips(site, data, scale) for scale in ("140", "160")},
                "slide": 1 + number + sum(number > n for n in (9, 33, 34, 63, 68)),
            }
        )
    assert len(sites) == 70 and sum(d["new"] for s in sites for d in s["designs"]) == 97
    assert not [
        row
        for row in original
        if not all(v and v != "Pending" for k, v in row.items() if k != "Duplicate path")
    ]
    buffer = StringIO(newline="")
    writer = csv.DictWriter(buffer, fieldnames=list(original[0]))
    writer.writeheader()
    writer.writerows(original)
    comparators = {
        p.stem: relative(p)
        for p in sorted((DIR / "compare").glob("*.png"))
        if "all" in p.stem or "set" in p.stem
    }
    sources = sorted(PACK.parent.glob("* - Art *.zip"))
    archive = {p.stem.split()[-1]: relative(p) for p in sources}
    assert len(archive) == 7 and len(comparators) == 21
    staged = DIR / "verification/test-build.json"
    audit = read_json(staged)
    assert audit["final"] == data["preview_sha256"] == digest(PACK)
    assert audit["evidence_sha256"] == digest(INDEX) and audit["clean_sessions_sha256"] == digest(SESSIONS)
    sessions = read_json(SESSIONS)
    saves = {}
    for run, name in [
        ("clean-reload", "Host of Nagash · Turn one"),
        ("clean-140", "Reikland · Two of three recruits"),
        ("clean-160", "Reikland · Four staged locations"),
    ]:
        source = sessions[run]["input"]
        path = DIR / "saves" / source["file"]
        assert path.parent == DIR / "saves" and digest(path) == source["sha256"]
        saves[name] = relative(path)
    checksums = DIR / "verification/checksums.sha256"
    result = {
        "build": data["build"],
        "sha": digest(PACK),
        "before": plan["build"],
        "sites": sites,
        "pack": relative(PACK),
        "ledger": relative(LEDGER),
        "proof": relative(INDEX),
        "groups": plan["groups"],
        "notes": ledger["comparisons"],
        "sheets": comparators,
        "labels": panel_labels(),
        "totals": dict(Counter(r["outcome"] for r in ledger["attempts"])),
        "archives": archive,
        "clean": clean_views(),
        "sessions": relative(SESSIONS),
        "staged": relative(staged),
        "saves": saves,
        "checksums": checksums.relative_to(DIR).as_posix(),
        "checkout": ledger["checkout"],
        "settings": {
            kind: relative(DIR / "verification/character-160" / (kind + ".png")) for kind in ("2D", "3D")
        },
        "gallery": relative(DIR / "gallery/preview.html"),
        "archive": relative(DIR / "Workshop gallery.zip"),
        "overview": {
            p.stem: relative(p) for p in DIR.glob("*.png") if p.stem.startswith(("slots-", "standards-"))
        },
    }
    template = (ART / "full-review.html").read_text()
    assert template.count("<!--DATA-->") == 1
    output = template.replace("<!--DATA-->", json.dumps(result, ensure_ascii=False).replace("</", "<\\/"))
    (DIR / "clean.json").write_text(json.dumps(result["clean"], ensure_ascii=False, indent=2) + "\n")
    CHECKLIST.write_bytes(buffer.getvalue().encode("utf-8-sig"))
    (DIR / "index.html").write_text(output)
    deliverables = [
        PACK,
        *sources,
        DIR / "Workshop gallery.zip",
        CHECKLIST,
        LEDGER,
        INDEX,
        SESSIONS,
        staged,
        *(DIR / path for path in saves.values()),
        DIR / "index.html",
        DIR / "gallery/preview.html",
    ]
    checksums.write_text("".join(f"{digest(p)}  {relative(p, ROOT)}\n" for p in deliverables))
    print(f"70 locations, {len(original)} designs, 97 replacements and 57 retained. {DIR / 'index.html'}")


if __name__ == "__main__":
    build()
