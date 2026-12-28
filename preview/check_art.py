"""Reconcile the 149 designs with the frozen r2.6 and r2.7 packs and the seven export ledgers."""

import json
import re
import subprocess
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from struct import unpack
from zipfile import ZipFile

from locations import GOAT, JUDY, KNIGHT, LAPS, LOCATIONS, LUNA, TRAM, WITNESSES, WYVERN

RELEASE = "6e2276d5a7333bb2c8b22030c6e1ba53bc9a3601fab195081deb39acbd0ce0cd"


def expected():
    for item in LOCATIONS:
        yield (
            f"ui/buildings/icons/{item.icon}.png",
            (item.id % 100, item.art_folder, 74, 74),
        )
        yield (
            f"ui/eventpics/all/{item.icon}.png",
            (item.id % 100, item.art_folder, 380, 214),
        )
    for key, n in (
        (KNIGHT, 58),
        (JUDY, 60),
        (LUNA, 60),
        (WYVERN, 33),
        (TRAM, 34),
        (LAPS, 63),
        (GOAT, 68),
        (WITNESSES, 68),
    ):
        batch = 6 if key in (KNIGHT, JUDY, LUNA) else 7
        yield f"ui/units/icons/{key}.png", (n, f"art/batch-{batch:02}", 60, 130)
    yield f"ui/campaign ui/agents/{GOAT}.png", (68, "art/batch-07", 128, 128)


def pixels(blob, width, height):
    assert blob.startswith(b"\x89PNG\r\n\x1a\n")
    assert unpack(">II", blob[16:24]) == (width, height)
    raw = subprocess.run(
        ["magick", "png:-", "-depth", "8", "rgba:-"],
        input=blob,
        stdout=subprocess.PIPE,
        check=True,
    ).stdout
    assert len(raw) == width * height * 4
    return raw


def check_art(root, files, scripts):
    record = json.loads((root / "workshop/r2.6/release.json").read_text())
    pack = root / "dist-preview/r2.6" / record["pack"]
    assert record["sha256"] == sha256(pack.read_bytes()).hexdigest() == RELEASE
    old = dict(scripts(pack, 3, re.compile(".*")))
    unit = f"ui/units/icons/{GOAT}.png"
    hero = f"ui/portraits/units/no_culture/{GOAT}_0.png"
    assert files.keys() == old.keys() | {hero}, "The pack index has changed"
    assert files[hero] == files[unit] and hero not in old
    paths = dict(expected())
    port = f"ui/portraits/portholes/no_culture/{GOAT}_0.png"
    agent = f"ui/campaign ui/agents/{GOAT}.png"
    changed = {k for k in old if files[k] != old[k]}
    allowed = set(paths) | {port}
    assert len(paths) == 149 and changed == allowed, sorted(changed ^ allowed)
    assert files[port] == files[agent]
    # Keep the four approved sites separate from the 135 unmodified designs.
    r27 = root / "dist-preview/r2.7" / record["pack"]
    pilot = json.loads((root / "art/pilot/exports.json").read_text())
    assert sha256(r27.read_bytes()).hexdigest() == pilot["baseline_sha256"]
    before = dict(scripts(r27, 3, re.compile(".*")))
    assert before.keys() == old.keys()
    selected = {r["path"]: r for r in pilot["exports"]}
    assert len(selected) == 14
    assert selected.keys() == {k for k, v in paths.items() if v[0] in (1, 34, 60, 68)}
    assert {k for k in before if files[k] != before[k]} == selected.keys() | {port}
    assert all(sha256(files[k]).hexdigest() == r["sha256"] for k, r in selected.items())
    copies = {agent: port, unit: hero}
    ledgers = {}
    masters = set()
    for n in range(1, 8):
        folder = f"art/batch-{n:02}"
        batch = root / folder
        records = json.loads((batch / "exports.json").read_text())
        sites = [x.id % 100 for x in LOCATIONS if x.art_folder == folder]
        archive = (
            root
            / "dist-preview"
            / f"Unusual Locations Uncapped - Art {min(sites):02}-{max(sites):02}.zip"
        )
        with ZipFile(archive) as z:
            assert z.testzip() is None
            for name in ("exports.json", "index.html", "overview.png", "PROMPTS.md"):
                assert z.read(name) == (batch / name).read_bytes()
            for row in records:
                key = row["path"]
                assert key not in ledgers and paths[key] == (
                    row["site"],
                    folder,
                    *row["pixels"],
                ), key
                assert row.get("also_packed_as") == copies.get(key)
                if key in selected:
                    assert row["source_sha256"] == selected[key]["source_sha256"]
                master = batch / row["source"]
                assert row["source_sha256"] == sha256(master.read_bytes()).hexdigest()
                assert row["source_sha256"] not in masters, master
                masters.add(row["source_sha256"])
                assert z.read(row["source"]) == master.read_bytes()
                assert z.read(key) == (batch / key).read_bytes() == files[key]
                assert sha256(files[key]).hexdigest() == row["sha256"]
                ledgers[key] = row
    assert ledgers.keys() == paths.keys()

    def check_one(key):
        _, _, w, h = paths[key]
        data = pixels(files[key], w, h)
        assert data != pixels(old[key], w, h), key
        alpha = data[3::4]
        if w == 74:
            assert min(alpha) == 0 and max(alpha) > 224, key
            assert 0.04 < sum(alpha) / (255 * w * h) < 0.8, key
            assert not any(alpha[:w] + alpha[-w:] + alpha[::w] + alpha[w - 1 :: w]), key
        else:
            assert min(alpha) == 255 and len(set(data[::4])) > 24, key
        return sha256(data).digest()

    with ThreadPoolExecutor(max_workers=6) as pool:
        assert len(set(pool.map(check_one, paths))) == 149
    print(
        f"PASS  70 paintings, 70 woodcuts, 8 cards, 1 portrait twice. 15 replacements since r2.7, one additional Hero card path and {len(before) - 15} unchanged payloads. Seven source archives verified."
    )
    return old
