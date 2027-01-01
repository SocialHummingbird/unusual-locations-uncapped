"""Check in-game frame crops against every candidate at each scale.

Run after capture at 2560 by 1440. Requires Pillow and NumPy.
The campaign UI scales the 74px icon to a different size at each setting.
Use the middle of the picture, excluding its frame and the parchment edge.
"""

from collections import Counter, defaultdict
from dataclasses import replace
from functools import cache
from pathlib import Path
import re

import numpy as np
from locations import LOCATIONS, OUTCOMES
from PIL import Image

repo = Path(__file__).resolve().parents[1]
root = repo / "preview/evidence/art-overhaul"


def openrgb(path):
    with Image.open(path) as im:
        return np.asarray(im.convert("RGB"))


def alpha(path):
    with Image.open(path) as im:
        return np.asarray(im)[:, :, 3]


def slot(frame, scale):
    # The tooltip crop can move a few pixels. Locate the cyan selection border
    # independently of the artwork, so the same check works on both captures.
    corner = frame[-155:, :108]
    border = (corner[:, :, 0] < 110) & (corner[:, :, 1] > 205) & (corner[:, :, 2] > 205)
    x = np.flatnonzero(border.sum(axis=0) > 60)
    y = np.flatnonzero(border.sum(axis=1) > 60)
    edge = {140: 91, 160: 99}[scale]
    assert len(x) == len(y) == 2
    assert all(abs(axis[1] - axis[0] - edge) <= 1 for axis in (x, y))
    return x.mean(), len(frame) - len(corner) + y.mean(), {140: 75, 160: 83}[scale]


def logged_slot(path, scale):
    """Use the UI's recorded slot bounds for a normal, unselected settlement."""
    log = (path.parent.parent / "logs" / (path.stem + ".txt")).read_text()
    left, top = map(int, re.search(r"ICON (\d+) (\d+)", log).groups())
    x, y = map(int, re.search(r"CROP \d+x\d+\+(\d+)\+(\d+)", log).groups())
    ratio = {140: 20/17, 160: 40/31}[scale]
    return (left + 32) * ratio - x, (top + 33) * ratio - y, 64 * ratio


def check(scale, part, *, evidence=root, pilot=None, sites=(), logged=False):
    """With a pilot, compare its captures against both the review and release artwork."""
    assert bool(pilot) == bool(sites)
    y, x = (
        np.mgrid[0.0625:0.9375:47j, 0.0625:0.9375:91j]
        if part == "events"
        else np.mgrid[0.12:0.88:50j, 0.12:0.88:50j]
    )

    def sample(a):
        return a[np.int32(y * len(a)), np.int32(x * a.shape[1])]

    def norms(a):
        a = np.array(a).astype(float).reshape(len(a), -1)
        a -= a.mean(axis=1)[:, None]
        return a / np.sqrt((a * a).sum(axis=1))[:, None]

    reference = []
    observed = []
    stems = []
    targets = []
    directory = "ui/eventpics/all" if part == "events" else "ui/buildings/icons"
    for i, s in enumerate(LOCATIONS[:70], 1):  # r2.7 and r2.8 predate the Wreck.
        stem = f"{i:02}-{s.key}"
        stems.append(stem)
        path = Path(directory) / (s.icon + ".png")
        # Every r2.7 image is frozen. Never compare a historic shot to a live export.
        baseline = root / "released" / Path(s.art_folder).name / path
        reference.append(sample((openrgb if part == "events" else alpha)(baseline)))
        if pilot:
            if i not in sites:
                continue
            stems.append(stem + "-pilot")
            folder = pilot / s.art_folder if logged else pilot
            reference.append(sample((openrgb if part == "events" else alpha)(folder / path)))
        targets.append(len(reference) - 1)
        p = evidence / str(scale) / part / (stem + ".png")
        assert p.is_file(), p
        b = openrgb(p)
        if part == "events":
            observed.append(sample(b))
        else:
            x0, y0, dim = logged_slot(p, scale) if logged else slot(b, scale)
            observed.append(
                255
                - b[np.int32(y0 + (y - 0.5) * dim), np.int32(x0 + (x - 0.5) * dim), 0]
            )
    correlations = norms(observed) @ norms(reference).T
    for i, row in zip(targets, correlations, strict=True):
        print(
            "PASS"
            if np.argmax(row) == i and row[i] > (0.68 if part == "events" else 0.52)
            else "CHECK",
            stems[i],
            f"{row[i]:.4f}",
            "closest",
            stems[np.argmax(row)],
            "second",
            f"{sorted(row)[-2]:.4f}",
        )
    minimum = min(correlations[np.arange(len(targets)), targets])
    print("Total", len(targets), "candidates", len(stems), "minimum", f"{minimum:.4f}")

    assert len(stems) == 70 + len(sites)
    assert (correlations.argmax(axis=1) == targets).all()
    assert minimum > (0.68 if part == "events" else 0.52)


TRAINING = (9, 16, 19, 33, 35, 36, 41, 43, 46, 55, 63, 69)


@cache
def archived_sites():
    """Read the titles and garrisons seen in the r2.9 campaign captures."""
    from check_preview import read_table, read_text, scripts

    archive = repo / "dist-preview/r2.9/uncapped_unusual_locations.pack"
    table = "armed_citizenry_units_to_unit_groups_junctions"
    files = dict(scripts(archive, 3, re.compile(f"(text/|db/{table}_tables/).*")))
    labels = read_text(files["text/db/uncapped_unusual_locations.loc"])
    units = defaultdict(list)
    for _, _, unit, level in read_table(files[f"db/{table}_tables/uncapped_unusual_locations"], table):
        units[level].append(unit)

    def previous(site):
        chain = "ulu_" + site.key
        return replace(site, name=labels["building_chains_encyclopedia_name_" + chain],
                       group=labels["building_chains_chain_tooltip_" + chain],
                       units=tuple(units[chain + "_1"]))

    initial = tuple(previous(s) for s in LOCATIONS[:70])
    variants = tuple(previous(s) for s in OUTCOMES if "building_chains_encyclopedia_name_ulu_" + s.key in labels)
    return initial, variants


def check_training_panels(scale):
    """Check the complete historical campaign panel."""
    initial, variants = archived_sites()
    base = repo / "preview/evidence/native" / str(scale)
    records = {f"{i.id % 100:02}-{i.key}": i for i in (*initial, *variants)
               if i.id % 100 in TRAINING}
    for alias, original in {
        "09-coach-two": "09-coach", "16-idle4": "16-workshop", "19-duel": "19-dragon",
        "43-pit-one": "43-pit", "43-pit-two": "43-pit", "43-pit-won": "43-pit",
        "55-anvil-nine": "55-anvil", "63-derby-two": "63-derby", "69-ribs-kept": "69-ribs",
    }.items():
        records[alias] = records[original]
    assert {p.stem for p in (base / "png").glob("*.png")} == records.keys()
    screens = {p.stem: p for d in ("png", "panels") for p in (base / d).iterdir()
               if p.suffix in (".png", ".webp")}
    assert screens.keys() == {p.stem for p in (base / "logs").glob("*.txt")}
    decisions, eyes, cards = set(), set(), {}
    ratio = {140: 20 / 17, 160: 40 / 31}[scale]
    for name, path in screens.items():
        log = (base / "logs" / (name + ".txt")).read_text()
        crop = re.search(r"^CROP (\d+)x(\d+)\+(\d+)\+(\d+)", log, re.M)
        assert crop, name
        w, h, x, y = map(int, crop.groups())
        with Image.open(path) as picture:
            assert picture.size == (w, h) and x+w <= 2560 and y+h <= 1440, name
        if name in records:
            entry = records[name]
            assert "ISSUES []" in log, name
            for key, text in (("dy_title", entry.name), ("dy_secondary_title", entry.group)):
                assert re.search(rf"^TEXT {key} (?:\d+ ){{4}}{re.escape(text)} 0$", log, re.M), name
            sizes = re.findall(r"^ +garrison_size (?:\d+ ){4}(\d+)$", log, re.M)
            assert sorted(map(int, sizes)) == sorted(Counter(entry.units).values()), name
            assert log.count("Provides garrison:") == int(bool(entry.units)), name
            a, b, width, height = map(int, re.search(r"^PANEL (.*)$", log, re.M).group(1).split())
            assert a*ratio >= x-1 and b*ratio >= y-1, name
            assert (a+width)*ratio <= x+w+1 and (b+height)*ratio <= y+h+1, name
        elif "-detail" in name:
            assert "tooltip_default " in log and name.split("-detail")[0] in records, name
            eyes.add(name)
        elif name.endswith(("-ror", "-army")):
            assert "unit_information " in log and w == 2560 and h == 1440, name
            cards[name] = re.search(r"^HOVER (\S+)", log, re.M).group(1)
        elif "ITEM dilemma " in log:
            assert log.count("ITEM choice_button ") == 2 and "CHOICE " in log, name
            rect = re.search(r"^ITEM dilemma (\d+) (\d+) (\d+) (\d+)", log, re.M)
            left, top, width, height = map(int, rect.groups())
            entries = re.findall(r"^ITEM CcoCampaignPayloadInfoEntry\d+ (\d+) (\d+) (\d+) (\d+)", log, re.M)
            assert len(entries) >= 2, name
            for row in entries:
                a, b, width2, height2 = map(int, row)
                assert left <= a < a+width2 <= left+width and top <= b < b+height2 <= top+height, name
            decisions.add(name)
    assert len(eyes) == 30 and len(decisions) == 19, (eyes, decisions)
    assert {"16-hands-short", "19-tithe-short", "09-knock"} <= decisions
    assert all(f"{n:02}-discovery" in screens for n in TRAINING)
    assert {"19-empty", "35-breath", "41-lance", "43-next"} <= screens.keys()
    for n in ("09", "33", "63"):
        assert cards[n + "-ror"] == cards[n + "-army"], n
    assert len(screens) == 116
    print(f"PASS {scale}% · {len(records)} complete tooltips, {len(eyes)} eye panels, "
          f"{len(decisions)} decisions, 12 discoveries, 4 incidents and 6 regiment panels")


if __name__ == "__main__":
    for scale in (140, 160):
        check_training_panels(scale)
        for part in ("png", "events"):
            print(scale, part)
            check(scale, part)
            check(scale, part, evidence=repo / "preview/evidence/location-review",
                  pilot=repo / "art/batch-01", sites=(2, 3, 4, 6, 7, 8))
            check(scale, part, evidence=repo / "preview/evidence/native",
                  pilot=repo, sites=TRAINING,
                  logged=True)
