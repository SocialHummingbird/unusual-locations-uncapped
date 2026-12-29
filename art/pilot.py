"""Validate the attached originals and export the four-site pilot as released in r2.8."""

from __future__ import annotations

import argparse
from copy import deepcopy
from dataclasses import replace
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import re
import sys

from PIL import Image
from package import ART, PORTRAIT, ROOT, catalogue, digest, export

sys.path.insert(0, str(ROOT / "tests"))
import build_preview
from check import scripts
from locations import GOAT
from recruitment import DEFAULT_DATA

PILOT = ART / "pilot"
LOCAL = ROOT / "dist-preview/vanilla-pilot"
FROZEN = ROOT / "dist-preview/r2.7" / build_preview.OUTPUT.name
BASE = "3cac4a2813be244ffc2969018c6b82dc151315993eeab116e9f02bcd2ddb10ce"
GOAT_CARD = f"ui/units/icons/{GOAT}.png"
AGENT_CARD = f"ui/portraits/units/no_culture/{GOAT}_0.png"
SITES = {1, 34, 60, 68}
WORKS = {w.path: w for w in catalogue() if w.number in SITES}
FAMILIES = {
    380: ("ui/eventpics/",),
    74: ("ui/buildings/icons/",),
    60: ("ui/units/icons/", "ui/portraits/units/"),
    128: ("ui/portraits/portholes/",),
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read_json(path):
    return json.loads(path.read_text())


def unpack(path):
    return dict(scripts(path, 3, re.compile(".*")))


def originals(data, attempts):
    """Read original PNGs from the specified game packs, never a comparison sheet."""
    result = {}
    for pack in ("ui.pack", "ui2.pack"):
        paths = {
            i["internal"]
            for r in attempts
            for i in r["inputs"]
            if i.get("pack") == pack and i["role"] == "vanilla"
        }
        wanted = re.compile("|".join(re.escape(s) for s in paths))
        blobs = dict(scripts(data / pack, 1, wanted))
        require(paths == blobs.keys(), f"Missing references in {pack}: {paths - blobs.keys()}")
        for path, blob in blobs.items():
            with Image.open(BytesIO(blob)) as im:
                im.load()
                require(im.format == "PNG", path)
            result[pack, path] = sha256(blob).hexdigest()
    return result


def check_request(r, attempts, hashes, release, *, works=WORKS, baseline="r27"):
    tag = r["id"]
    args, inputs = r["args"], r["inputs"]
    paths = args["referenced_image_paths"]
    work = works[r["output"]]
    require(r["tool"] == "image_gen.imagegen" and r["build"] == 27229048, tag)
    require(args["transparent_background"] == (work.width == 74), tag)
    require(len(inputs) >= 3 and len(paths) == len(set(paths)) == len(inputs), tag)
    require(paths == [x["file"] for x in inputs], f"{tag} input order")
    require(len(inputs) == len(r["roles"]) and r["decision"], tag)
    for n, role in enumerate(r["roles"], 1):
        require(f"Image {n} — {role}" in args["prompt"], f"{tag} image {n} role")
    target = inputs[0]
    parent = r["parent"]
    if parent:
        src = attempts[parent]
        require(src["key"] == r["key"] and src["output"] == work.path, tag)
        require(
            target
            == {
                "file": f"attempts/{parent}/image.png",
                "role": "draft",
                "parent": parent,
                "sha256": src["sha256"],
            },
            tag,
        )
        require(src["received"] <= r["submitted"], f"{tag} parent chronology")
    else:
        require(target["role"] == baseline and target["internal"] == work.path, tag)
        require(target["sha256"] == sha256(release[work.path]).hexdigest(), tag)
        if baseline == "r27":
            require(target["file"] == "r27/" + work.path, tag)
        else:
            part = "icon" if work.width == 74 else "scene"
            require(target["file"] == f"{baseline}/{Path(work.path).stem}-{part}.png", tag)
    pair = inputs[1:3]
    require(pair[0]["sha256"] != pair[1]["sha256"], f"{tag} repeated reference")
    for image in pair:
        require(image["role"] == "vanilla", f"{tag} missing original")
        path = image["internal"]
        require(path.startswith(FAMILIES[work.width]), f"{tag} wrong artwork family")
        source = "vanilla/" + path if baseline == "r27" else Path(path).name
        require(image["file"] == source, f"{tag} reference path")
        require(hashes.get((image["pack"], path)) == image["sha256"], f"{tag} changed reference")
    if work.width == 74:
        require(pair[0]["internal"].startswith("ui/buildings/icons/minor_cult_"), tag)
    if work.width == 60:
        primary = "ui/portraits/units/" if r["key"] in ("judy", "luna", "goat") else "ui/units/icons/"
        require(pair[0]["internal"].startswith(primary), tag)
    extras = r.get("support", [])
    require(len(inputs[3:]) == len(extras), tag)
    for image, source in zip(inputs[3:], extras, strict=True):
        src = attempts[source]
        require(src["received"] <= r["submitted"] and src["selected"], tag)
        require(
            image
            == {
                "file": f"attempts/{source}/image.png",
                "role": "identity",
                "parent": source,
                "sha256": src["sha256"],
            },
            tag,
        )


def verify_local(attempts, local=LOCAL):
    """Compare the portable ledger with the original, machine-local tool arguments."""
    submitted = read_json(local / "submitted.json")
    require(attempts.keys() == submitted.keys(), "Submission coverage")
    for tag, r in attempts.items():
        folder = local / "attempts" / tag
        request = read_json(folder / "request.json")
        receipt = read_json(folder / "record.json")
        require(request["args"] == submitted[tag] == receipt["args"], tag)
        require(receipt["sha256"] == digest(folder / "image.png") == r["sha256"], tag)
        args = deepcopy(r["args"])
        args["referenced_image_paths"] = [str(local / f) for f in args["referenced_image_paths"]]
        require(args == submitted[tag], f"{tag} submitted arguments")
        for item in r["inputs"]:
            require(digest(local / item["file"]) == item["sha256"], f"{tag} source changed")


def verify_master(r, master):
    require(digest(master) == r["sha256"], f"{r['id']} unrecorded final edit")


def rejection_tests(attempts, refs, release):
    original = next(r for r in attempts.values() if r["selected"] and r["parent"])
    for n, case in enumerate(
        ("text only", "target only", "wrong family", "altered input", "unrecorded edit")
    ):
        r = deepcopy(original)
        if n < 2:
            r["args"]["referenced_image_paths"] = r["args"]["referenced_image_paths"][:n]
            r["inputs"] = r["inputs"][:n]
            r["roles"] = r["roles"][:n]
        elif n == 2:
            bad = next(a for a in attempts.values() if a["key"] == "i01")
            r["inputs"][1] = bad["inputs"][1]
            r["args"]["referenced_image_paths"][1] = bad["inputs"][1]["file"]
        elif n == 3:
            r["inputs"][1]["sha256"] = "0" * 64
        else:
            r["sha256"] = "0" * 64
        try:
            check_request(r, attempts, refs, release)
            verify_master(r, PILOT / "masters" / (r["key"] + ".png"))
        except ValueError:
            print("Rejected", case)
        else:
            raise AssertionError(case)


def audit(data, local=False):
    book = read_json(PILOT / "requests.json")
    attempts = {r["id"]: r for r in book["attempts"]}
    require(len(attempts) == len(book["attempts"]), "Duplicate attempts")
    require(digest(FROZEN) == BASE, "Expected the unmodified r2.7 pack")
    release = unpack(FROZEN)
    refs = originals(data, attempts.values())
    for r in attempts.values():
        check_request(r, attempts, refs, release)
    selected = [attempts[tag] for tag in book["order"]]
    require({r["id"] for r in attempts.values() if r["selected"]} == set(book["order"]), "Selection")
    require(len(selected) == len({r["sha256"] for r in selected}) == 14, "One master per design")
    require({r["output"] for r in selected} == WORKS.keys(), "Pilot coverage")
    for r in selected:
        verify_master(r, PILOT / "masters" / (r["key"] + ".png"))
    if local:
        verify_local(attempts)
        print("All tool argument lists, inputs and returned PNGs verified locally")
    print(
        f"{len(attempts)} requests with two attached originals each, {len(refs)} distinct vanilla PNGs"
    )
    rejection_tests(attempts, refs, release)
    return selected, release


def proof_paths(work, key):
    from locations import LOCATIONS

    stem = f"{work.number:02}-{LOCATIONS[work.number - 1].key}"
    if work.width == 380:
        return [f"{s}/events/{stem}-screen.webp" for s in (140, 160)]
    if work.width == 74:
        return [f"{s}/png/{stem}.png" for s in (140, 160)]
    if key in ("luna", "judy"):
        return [f"{s}/garrison/{stem}.png" for s in (140, 160)]
    if key in ("goat", "portrait"):
        names = ["portrait"] if key == "portrait" else ["goat", "roster"]
        battle = "goat.png"
    else:
        names = ["recruitment", "roster"]
        battle = f"ulu-ror-{work.number}.png"
    return [f"cards/{n}-{s}.png" for s in (140, 160) for n in names] + ["battles/" + battle]


def render(selected, release):
    """Keep all review renders and packs separate from the seven source batches."""
    from check_art import pixels

    rows, images = [], {}
    for r in selected:
        key = r["key"]
        w = WORKS[r["output"]]
        source = f"masters/{key}.png"
        path = LOCAL / "build" / w.path
        row = export(replace(w, source=str(PILOT / source), path=str(path)))
        row.update(
            source=source,
            path=w.path,
            attempt=r["id"],
            comparison=f"review.html#{key}",
            evidence=proof_paths(w, key),
        )
        data = path.read_bytes()
        raw = pixels(data, w.width, w.height)
        require(raw != pixels(release[w.path], w.width, w.height), key)
        alpha, width = raw[3::4], w.width
        if width == 74:
            require(0.04 < sum(alpha) / (255 * width * width) < 0.8 and max(alpha) > 224, key)
            require(
                not any(alpha[:width] + alpha[-width:] + alpha[::width] + alpha[width - 1 :: width]),
                key,
            )
        else:
            require(min(alpha) == 255 and len(set(raw[::4])) > 24, key)
        if key == "goat":
            row["also_packed_as"] = AGENT_CARD
        if extra := row.get("also_packed_as"):
            alias = LOCAL / "build" / extra
            alias.parent.mkdir(parents=True, exist_ok=True)
            alias.write_bytes(data)
        images[w.path] = data
        if key == "portrait":
            images[PORTRAIT] = data
        rows.append(row)
    return rows, images


def rebuild(selected, release):
    def replacement(art):
        return build_preview.encode_pack({**release, **art, AGENT_CARD: art[GOAT_CARD]})

    require(sha256(build_preview.encode_pack(release)).hexdigest() == BASE, "r2.7 build drift")
    rows, images = render(selected, release)
    blob = replacement(images)
    rows2, images2 = render(selected, release)
    require(rows == rows2 and images == images2, "Exports changed between runs")
    require(blob == replacement(images2), "Packs changed between runs")
    path = LOCAL / "build" / build_preview.OUTPUT.name
    path.write_bytes(blob)
    packed = unpack(path)
    require(packed.keys() == release.keys() | {AGENT_CARD}, "Packed path drift")
    require(len(images) == 15 and len(release) == 284, "Pilot count changed")
    require(packed == {**release, **images, AGENT_CARD: images[GOAT_CARD]}, "Unexpected payload")
    require(all(release[k] != packed[k] for k in images), "Stale r2.7 export")
    require(len({digest(LOCAL / "build" / k) for k in images}) == 14, "Duplicated artwork")
    result = {"baseline_sha256": BASE, "pack_sha256": digest(path), "exports": rows}
    (PILOT / "exports.json").write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
    print("Two identical exports and builds. 15 replacements, 1 Hero card alias, 269 unchanged files.")
    print("Pilot SHA-256", result["pack_sha256"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=DEFAULT_DATA)
    parser.add_argument(
        "--verify-local", action="store_true", help="Check local requests and receipts as well"
    )
    opt = parser.parse_args()
    choices, baseline = audit(opt.data, opt.verify_local)
    rebuild(choices, baseline)
