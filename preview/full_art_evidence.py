"""Bind each full-review asset to the built bytes, source request and live captures.

The index contains hashes and local paths only. The originals from the game and
raw generations stay outside the repository. Run the art audits first. Use
--write only after intentionally replacing and rechecking the evidence.
"""

import argparse
import json
import sys
from collections import Counter
from pathlib import Path

from check_card_captures import BATTLES, ITEMS, REGIMENTS, SCALES, check_cards
from check_full_captures import BASE, LOCATIONS, PACK, campaign
from locations import GOAT

sys.path.insert(0, str(BASE.parents[2] / "art"))
from check_full import ART, EXTRA, ROOT, WORKS, digest, read_json, unpack

INDEX = BASE / "evidence.json"
LEDGER = ART / "full-requests.json"
UNIT_TAG = {k: tag for tag, (k, _) in BATTLES.items()}
ITEM_TAG = {k: tag for tag, (k, _) in ITEMS.items()}


def decisions():
    record = read_json(LEDGER)
    for key, row in record["retained"].items():
        path = ROOT / row["ledger"]
        (attempt,) = (r for r in read_json(path)["attempts"] if r["id"] == row["id"])
        assert attempt["selected"] and attempt["output"] == row["output"]
        yield key, False, path, attempt, row["decision"]
    for attempt in record["attempts"]:
        if attempt["selected"]:
            yield attempt["key"], True, LEDGER, attempt, attempt["decision"]


def related(work, folder):
    """Canonical relative evidence paths. Every game view belongs to a design."""
    n = f"{work.number:02}"
    key = Path(work.path).stem
    site = LOCATIONS[work.number - 1]
    stem = n + "-" + site.key
    matches = []
    if work.width == 380:
        matches = [f"panels/{n}-discovery", f"events/{stem}"]
        for glob in (
            f"panels/{n}-discovery-end",
            f"panels/{n}-choice-*",
            f"panels/{n}-incident-*",
            f"cards/{n}-reward-*",
        ):
            matches.extend(
                str(p.relative_to(folder).with_suffix("")) for p in sorted(folder.glob(glob + ".png"))
            )
        if n == "09":
            matches.append("cards/09-earned")
    elif work.width == 74:
        matches = [f"png/{stem}"]
        for form in [stem, *(p.stem for p in sorted((folder / "forms").glob(n + "-*.png")))]:
            if form != stem:
                matches.append(f"forms/{form}")
            matches.extend("panels/" + p.stem for p in sorted((folder / "panels").glob(form + "-detail*.png")))
    elif work.width == 59:
        slug = ITEM_TAG[key]
        matches = [f"cards/{n}-reward-{slug[3:]}", "cards/" + slug + "-pool", "cards/" + slug + "-assigned"]
        if n == "03":
            matches.extend(["cards/" + slug + "-prebattle", "cards/" + slug + "-on-unit"])
    elif work.width == 128:
        matches = ["cards/68-roaming", "cards/68-embedded", "battles/68-goat"]
    elif work.width == 60:
        if n in REGIMENTS and REGIMENTS[n][0] == key:
            matches = [f"cards/{n}-ror", f"cards/{n}-army"]
            if n == "09":
                matches.extend(["cards/09-earned", "cards/09-active", "cards/09-hired"])
        elif key == GOAT:
            matches = ["cards/68-commission", "cards/68-embedded"]
        else:
            matches = [f"garrison/{n}-garrison", f"cards/{n}-garrison-{key[4:]}"]
            if folder.name == "160":
                matches.extend([f"garrison/{n}-village", "cards/68-embedded"])
        matches.append("battles/" + UNIT_TAG[key])
        if folder.name == "160" and not UNIT_TAG[key].startswith("ulu-ror"):
            matches.append("battles/" + UNIT_TAG[key] + "-3d")
    assert matches
    return [m + ".png" for m in matches]


def designs():
    payload = unpack(PACK)
    rows = {}
    for key, redraw, ledger, attempt, reason in decisions():
        work = WORKS[attempt["output"]]
        assert key not in rows and reason and digest(work.master) == attempt["sha256"]
        destinations = [work.path] + ([EXTRA[work.path]] if work.path in EXTRA else [])
        assert all(work.export.read_bytes() == payload[d] for d in destinations)
        refs = [item["sha256"] for item in attempt["inputs"] if item["role"] == "vanilla"]
        assert len(set(refs)) == len(refs) == 2
        rows[key] = {
            "location": work.number,
            "name": LOCATIONS[work.number - 1].name if work.width in (380, 74) else work.name,
            "record": ledger.relative_to(ROOT).as_posix(),
            "attempt": attempt["id"],
            "references": refs,
            "action": "redraw" if redraw else "retain",
            "reason": reason,
            "master": work.master.relative_to(ROOT).as_posix(),
            "master_sha256": digest(work.master),
            "export": work.export.relative_to(ROOT).as_posix(),
            "export_sha256": digest(work.export),
            "packed": destinations,
        }
    assert len(rows) == 154 and Counter(row["action"] for row in rows.values()) == {"retain": 57, "redraw": 97}
    assert sum(len(row["packed"]) for row in rows.values()) == 156
    return dict(sorted(rows.items(), key=lambda pair: (pair[1]["location"], pair[0])))


def evidence(scale, rows):
    folder = BASE / str(scale)
    images = campaign(scale)
    images["cards"] = check_cards(scale)
    seen = set()
    for row in rows.values():
        views = related(WORKS[row["packed"][0]], folder)
        row[str(scale)] = views
        seen.update(views)
    files = {p.relative_to(folder).as_posix(): digest(p) for p in sorted(folder.rglob("*")) if p.is_file()}
    missing = seen - files.keys()
    unmatched = {k for k in files if k.endswith(".png")} - seen
    assert not (missing or unmatched), (scale, missing, unmatched)
    expected = {"logs/" + Path(k).stem + ".txt" for k in seen if not k.startswith("events/")}
    assert expected == set(files) - seen, (scale, expected.symmetric_difference(set(files) - seen))
    print(f"PASS  {scale}% · {len(seen)} images and {len(expected)} UI traces assigned to designs.")
    return {"files": files, "correlations": images}


def materialise():
    rows = designs()
    ledger = read_json(LEDGER)
    reports = {str(s): evidence(s, rows) for s in SCALES}
    return {
        "build": ledger["build_id"],
        "baseline_sha256": ledger["baseline"],
        "preview_sha256": digest(PACK),
        "requests_sha256": digest(LEDGER),
        "designs": rows,
        "staged": reports,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    data = materialise()
    if args.write:
        INDEX.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    assert data == read_json(INDEX), "Capture, metadata or pack has changed since review"
    print("PASS  154 visual decisions, 156 packed paths and both campaign scales match", data["preview_sha256"])
