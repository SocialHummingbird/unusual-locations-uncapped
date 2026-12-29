"""Match the new images to their submitted references, masters and working pack."""

import argparse
from hashlib import sha256
from pathlib import Path

from package import ROOT, catalogue, digest, ledger_icon, standards
from PIL import Image
from pilot import (
    DEFAULT_DATA, PILOT, check_request, originals, read_json, require,
    unpack, verify_local, verify_master,
)


def check_selected(data, local, release, current, number, slug):
    folder = ROOT / "art/batch-01"
    book = read_json(folder / f"{slug}-requests.json")
    attempts = book["attempts"]
    refs = originals(data, attempts)
    works = {w.path: w for w in [*catalogue(), *standards(), ledger_icon()] if w.number == number}
    require(book["baseline"] == "r2.8" and len(attempts) == len(works) >= 2
            and len(refs) == 2 * len(works), f"{slug} artwork coverage")
    archive = ROOT / "dist-preview/location-review" / f"{number:02}"
    for r in attempts:
        w = works.pop(r["output"])
        tag, args, files = r["id"], r["args"], r["inputs"]
        require(r["tool"] == "image_gen.imagegen" and r["selected"], tag)
        require(args["referenced_image_paths"] == [x["file"] for x in files], tag)
        require(args["transparent_background"] == (w.width != 380), tag)
        # Preserve the original request in JSON. Omit trailing spaces in the Markdown copy.
        prompt = "\n".join(line.rstrip() for line in args["prompt"].splitlines())
        require(prompt in (folder / "PROMPTS.md").read_text(), tag)
        require(len(files) == len(r["roles"]) == (2 if w.width == 59 else 3), tag)
        for n, role in enumerate(r["roles"], 1):
            require(f"Image {n} — {role}" in args["prompt"], tag)
        if w.width != 59:
            require(files[0]["role"] == "r28" and files[0]["internal"] == w.path, tag)
            require(files[0]["sha256"] == sha256(release[w.path]).hexdigest(), tag)
            require(current[w.path] != release[w.path], tag)
        prefix = {380: "ui/eventpics/", 74: "ui/buildings/icons/", 59: "ui/campaign ui/ancillaries/"}
        for src in files[-2:]:
            require(src["role"] == "vanilla" and src["internal"].startswith(prefix[w.width]), tag)
            require(refs[src["pack"], src["internal"]] == src["sha256"], tag)
        verify_master(r, w.master)
        require(r["master"] == w.source and w.export.read_bytes() == current[w.path], tag)
        if "export_sha256" in r:
            require(digest(w.export) == r["export_sha256"], tag)
        with Image.open(w.export) as im:
            require(im.size == (w.width, w.height), tag)
            if w.width == 59:
                require(im.getchannel("A").getextrema() == (0, 255), tag)
                require(max(im.getpixel((x,y))[3] for x in (0,58) for y in (0,58)) < 10, tag)
        if local:
            source = archive / "attempts" / tag
            raw = read_json(source / "request.json")["args"]
            require(raw == dict(args, referenced_image_paths=[str(archive / i["file"]) for i in files]), tag)
            require(digest(source / "image.png") == r["sha256"], tag)
            for item in files:
                require(digest(archive / item["file"]) == item["sha256"], tag)
    print(f"PASS  {slug}. {len(attempts)} masters, {len(refs)} vanilla references, {len(attempts)} packed images.")


def check_native(data, local, release, current):
    """Verify each generation against the installed game, including every rejected study."""
    book = read_json(ROOT / "art/native-requests.json")
    attempts = book["attempts"]
    refs = originals(data, attempts)
    numbers = {9, 16, 19, 33, 35, 36, 41, 43, 46, 55, 63, 69}
    prefix = {380: "e", 74: "i", 60: "u"}
    folder = ROOT / book["root"]
    works = {prefix[w.width] + f"{w.number:02}": w for w in catalogue() if w.number in numbers}
    require(len(works) == 27 and book["baseline"] == "r2.8", "Training artwork coverage")
    selected, studies, ids = set(), {}, set()
    for r in attempts:
        tag, args, inputs = r["id"], r["args"], r["inputs"]
        w = works[tag[:3]]
        require(tag not in ids and r["tool"] == "image_gen.imagegen", tag)
        ids.add(tag)
        require(w.number == r["origin"] and r["batch"] == w.batch, tag)
        require(args["transparent_background"] == (w.width == 74), tag)
        require(args["referenced_image_paths"] == [i["file"] for i in inputs], tag)
        require(len(inputs) == len(r["roles"]) and all(r["roles"]), tag)
        vanilla = [i for i in inputs if i["role"] == "vanilla"]
        kind = {380: "eventpics", 74: "buildings/icons", 60: "units/icons"}[w.width]
        require(len({i["sha256"] for i in vanilla}) == 2 and all(
            i["internal"].startswith("ui/" + kind + "/") for i in vanilla), tag)
        require(any(i["role"] == "model" for i in inputs) == (w.width == 60), tag)
        if w.path in release:
            require(any(i["role"] in ("before", "study") for i in inputs), tag)
        if local:
            raw = read_json(folder.parent / "receipts" / (tag + ".json"))
            require(raw == dict(args, referenced_image_paths=raw["referenced_image_paths"]), tag)
            require(len(raw["referenced_image_paths"]) == len(inputs), tag)
        for index, i in enumerate(inputs):
            key = i["sha256"]
            if i["role"] == "vanilla":
                require(refs[i["pack"], i["internal"]] == key, tag)
            elif i["role"] == "before":
                require(i["internal"] == w.path and sha256(release[w.path]).hexdigest() == key, tag)
            elif i["role"] == "study":
                require(studies.get(tag[:3]) == key, tag)
            else:
                require(i["role"] == "model" and digest(ROOT / i["file"]) == key, tag)
            if local:
                require(digest(Path(raw["referenced_image_paths"][index])) == key, tag)
                require(digest((ROOT if i["role"] == "model" else folder) / i["file"]) == key, tag)
        if not r["selected"]:
            require(bool(r.get("rejected")) and tag[:3] not in selected, tag)
            if local:
                verify_master(r, folder.parent / r["master"])
                require(digest(folder.parent / r["output"]) == r["export_sha256"], tag)
            studies[tag[:3]] = r["export_sha256"]
            continue
        require(tag[:3] not in selected and (r["master"], r["output"]) == (w.source, w.path), tag)
        selected.add(tag[:3])
        verify_master(r, w.master)
        require(args["prompt"].strip() in (w.base / "PROMPTS.md").read_text(), tag)
        require(r["export_sha256"] == digest(w.export) == sha256(current[w.path]).hexdigest(), tag)
        require(current[w.path] != release.get(w.path) and digest(w.export) not in refs.values(), tag)
        with Image.open(w.export) as image:
            require(image.size == (w.width, w.height), tag)
            if w.width == 74:
                require(image.getchannel("A").getextrema() == (0, 255), tag)
    require(selected == works.keys(), "Missing training artwork")
    print(f"PASS  Training artwork. {len(attempts)} requests, {len(refs)} originals, {len(selected)} packed designs.")


def audit(data, local):
    pack = ROOT / "dist-preview/uncapped_unusual_locations.pack"
    frozen = pack.parent / "r2.8" / pack.name
    require(digest(frozen) == read_json(PILOT / "exports.json")["pack_sha256"], "r2.8")
    release, current = unpack(frozen), unpack(pack)
    check_native(data, local, release, current)
    check_selected(data, local, release, current, 3, "carrion-exchange")
    check_selected(data, local, release, current, 4, "crooked-observatory")
    check_selected(data, local, release, current, 6, "second-muster")
    check_selected(data, local, release, current, 7, "shrine-of-stromfels")
    check_selected(data, local, release, current, 8, "gnoblar-scrapheap")
    works = {w.path: w for w in catalogue() if w.number == 2}
    book = read_json(ROOT / "art/batch-01/last-loaf-requests.json")
    attempts = {r["id"]: r for r in book["attempts"]}
    require(book["baseline"] == "r2.8" and len(attempts) == len(book["attempts"]), "Request ledger")
    refs = originals(data, attempts.values())
    selected = set()
    for r in attempts.values():
        check_request(r, attempts, refs, release, works=works, baseline="r28")
        if not r["selected"]:
            continue
        w = works[r["output"]]
        require(w.path not in selected and w.source == r["master"], r["id"])
        verify_master(r, w.master)
        require(r["args"]["prompt"] in (w.base / "PROMPTS.md").read_text(), r["id"])
        require(r["export_sha256"] == digest(w.export) == sha256(current[w.path]).hexdigest(), w.path)
        require(current[w.path] != release[w.path], w.path)
        selected.add(w.path)
    require(selected == works.keys() and len(refs) == 4, "Missing site artwork or references")
    if local:
        verify_local(attempts, pack.parent / "location-review/02")
    print(f"PASS  The Last Loaf. {len(attempts)} requests, four vanilla originals and two packed images.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=DEFAULT_DATA)
    parser.add_argument("--verify-local", action="store_true", help="Compare the original tool receipts")
    args = parser.parse_args()
    audit(args.data, args.verify_local)
