"""Check the six launches made with one mod and no staging tools.

The campaigns have different histories. The Host was created in the final
build. The first Reikland save predates the redesign. The additional four
locations were staged in a different save, then saved under the old build.
The comparisons below use screenshots alone, without instrumenting the game.
"""

import json
from pathlib import Path

import numpy as np
from check_captures import alpha, openrgb, repo
from check_card_captures import SCALES, centre, match
from check_full_captures import BASE, LOCATIONS, PACK, normalise, sample
from full_art_evidence import INDEX, digest
from locations import JUDY, KNIGHT, LUNA

CLEAN = BASE / "clean"
SESSIONS = CLEAN / "sessions.json"
BEFORE = repo / "preview/evidence/art-overhaul/released"
# The 160% test opens the four neighbouring slots separately. The door
# and sword are new. The Black Coach and inn are controls.
MARKS = {"door": (57, 958), "knight": (58, 1184), "coach": (9, 621), "inn": (60, 1410)}
HISTORICAL = "6b6261f8aa677ab56b31f99ba294b4bf52f1008dc0c8fbb36154c3ce8e9596d5"


def verify_runs():
    audit = json.loads(INDEX.read_text())
    runs = json.loads(SESSIONS.read_text())
    assert digest(PACK) == audit["preview_sha256"]
    assert set(runs) == {"clean-fresh", "clean-reload", "prior-140", "prior-160", "clean-140", "clean-160"}
    assert runs["prior-140"]["input"]["sha256"] == HISTORICAL
    for start, resume in (
        ("clean-fresh", "clean-reload"),
        ("prior-140", "clean-140"),
        ("prior-160", "clean-160"),
    ):
        assert runs[start]["save"] == runs[resume]["input"]
    files = {}
    for tag, run in runs.items():
        assert run["pack"] == audit["baseline_sha256" if tag.startswith("prior") else "preview_sha256"]
        assert run["scale"] == (140 if tag.endswith("-140") else 160)
        assert run["portrait"] == ("3D" if tag in ("clean-fresh", "clean-reload") else "2D")
        if tag == "clean-fresh":
            assert 'campaign "wh3_main_combi"' in run["launch"][0]
        else:
            assert run["launch"][0] == 'game_startup_mode campaign_load "' + run["input"]["file"] + '";'
        assert run["launch"][1:] == ['mod "' + PACK.name + '";']
        assert not files.keys() & run["captures"].keys()
        files.update(run["captures"])
    assert len(files) == 22
    assert files == {p.name: digest(p) for p in CLEAN.glob("*.png")}
    print(f"PASS  {len(files)} full frames, six single-mod launches and three matched saves.")


def paired(label, older, newer, boxes):
    first, second = (openrgb(CLEAN / (f + ".png")) for f in (older, newer))
    scores = []
    for x, y, r, b in boxes:
        crop = np.stack((first[y:b, x:r], second[y:b, x:r]))
        old, new = normalise(crop)
        scores.append(float(old @ new))
    worst = min(scores)
    assert worst > 0.97, (label, worst)
    print(f"PASS  {label} · minimum panel correlation {worst:.3f}.")


def settlement_marks():
    ratio = SCALES[160]
    y, x = np.mgrid[0.12:0.88:50j, 0.12:0.88:50j]
    for tag, (n, left) in MARKS.items():
        item = LOCATIONS[n - 1]
        folder = repo / item.art_folder
        path = Path("ui/buildings/icons") / (item.icon + ".png")
        versions = normalise([sample(alpha(p / path), True) for p in (folder, BEFORE / folder.name)])
        for build in ("prior", "clean"):
            image = openrgb(CLEAN / (build + "-" + tag + ".png"))
            ink = (
                255
                - image[
                    np.int32((962 + (y - 0.5) * 64) * ratio), np.int32((left + 32 + (x - 0.5) * 64) * ratio), 0
                ]
            )
            scores = (normalise([ink]) @ versions.T)[0]
            expected = int(n in (57, 58) and build == "prior")
            assert scores.argmax() == expected and scores[expected] > 0.7, (tag, scores)
    results = {}
    for build in ("prior", "clean"):
        frame = openrgb(CLEAN / (build + "-garrison.png"))
        knight = "earlier-" + KNIGHT if build == "prior" else KNIGHT
        for unit, left in [(knight, 1135), (LUNA, 1361), (JUDY, 1384)]:
            match(results, build + "-" + unit, frame, "unit", unit, centre((left, 898, 23, 50), ratio))
    print("PASS  Both new marks and the new Knight card supersede the old ones. Four controls match.")


def check():
    verify_runs()
    paired(
        "Black Pyramid and treasury",
        "fresh-save",
        "fresh-reload",
        [(991, 1089, 1510, 1351), (1020, 7, 1425, 43)],
    )
    paired("Fightin’ Pit at 2/3", "prior-pit", "clean-pit", [(949, 698, 1380, 1302), (859, 1220, 904, 1270)])
    paired(
        "Long Range Waaagh!",
        "prior-waaagh",
        "clean-waaagh",
        [(1340, 450, 1781, 1315), (1250, 1220, 1295, 1261)],
    )
    settlement_marks()


if __name__ == "__main__":
    check()
