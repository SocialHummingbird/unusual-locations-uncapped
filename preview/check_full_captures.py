"""Read the live campaign captures, their UI bounds and the matching preview artwork."""

import re
from collections import Counter

import numpy as np
from check_art import REDRAW_PACK
from check_captures import alpha, archived_sites, logged_slot, openrgb, repo
from events import DILEMMAS, INCIDENTS
from PIL import Image

BASE = repo / "preview/evidence/full-art"
PACK = repo / REDRAW_PACK
LOCATIONS, OUTCOMES = archived_sites()
FORMS = {item.key: item for item in OUTCOMES}
# The associated event and state are checked against the actual decision and
# building logs. UI buttons are numbered starting at one.
CHOICES = {
    "door": (3, "untouched"),
    "cask": (2, "rest"),
    "ladle": (1, "hospital"),
    "caps": (2, "squigs"),
    "riddle": (2, "befuddled"),
    "giant": (1, "fed"),
    "waystone": (1, "restored"),
    "hatch": (2, "roosted"),
    "coach": (2, "remains"),
    "artillery": (2, "waaagh"),
}
NOTICES = {
    "warning": "bell170",
    "shrine": "order",
    "thawed": "thaw",
    "grave": "blackgrave",
    "flight": "airfield",
    "tracks": "tracks",
    "broken": "unchained",
}


def extract(key, text):
    found = re.search(r"^" + key + r" (\d+) (\d+) (\d+) (\d+)", text, re.MULTILINE)
    assert found, (key, text[:180])
    return tuple(map(int, found.groups()))


def capture(base, folder, name):
    path = base / folder / (name + ".png")
    txt = (base / "logs" / (name + ".txt")).read_text()
    width, height, x, y = map(int, re.search(r"^CROP (\d+)x(\d+)\+(\d+)\+(\d+)", txt, re.MULTILINE).groups())
    assert width + x <= 2560 and height + y <= 1440, name
    with Image.open(path) as im:
        assert im.size == (width, height), name
    return path, txt, (x, y, width, height)


def inside(rect, crop, ratio, label):
    left, top, width, height = rect
    x, y, w, h = crop
    assert left * ratio >= x - 1 and top * ratio >= y - 1, label
    assert (left + width) * ratio <= x + w + 1 and (top + height) * ratio <= y + h + 1, label


def event(base, name, ratio, title, folder="panels"):
    path, text, crop = capture(base, folder, name)
    assert title in text, (name, title)
    box = extract("ITEM pic_frame", text)
    inside(box, crop, ratio, name)
    left, top, width, height = box
    assert (width, height) == (382, 216)
    x, y, _, _ = crop
    l, t = round(left * ratio) - x, round(top * ratio) - y
    r, b = round((left + width) * ratio) - x, round((top + height) * ratio) - y
    frame = openrgb(path)[t:b, l:r]
    if "ITEM dilemma " in text:
        inside(extract("ITEM dilemma", text), crop, ratio, name)
        inside(extract("ITEM panel_title", text), crop, ratio, name)
        for row in text.splitlines():
            if re.match(r"^ITEM (choice_button|CcoCampaignPayloadInfoEntry\d+) ", row):
                inside(extract("ITEM " + row.split()[1], row), crop, ratio, name)
    else:
        inside(extract("ITEM button_accept", text), crop, ratio, name)
    return frame, text


def building(base, site, scale, ratio):
    key = f"{site.id % 100:02}-{site.key}"
    path, text, crop = capture(base, "png" if site in LOCATIONS else "forms", key)
    assert "ISSUES []" in text and not re.search(r"^ +vslider ", text, re.MULTILINE), key
    for label, value in (("dy_title", site.name), ("dy_secondary_title", site.group)):
        assert re.search(rf"^TEXT {label} (?:\d+ ){{4}}{re.escape(value)} 0$", text, re.MULTILINE), key
    assert re.search(rf"^REVIEW \S+ \S+ \S+ {site.key} ", text, re.MULTILINE), key
    for label in ("PANEL", "ICON", "TEXT description_window"):
        inside(extract(label, text), crop, ratio, key)
    for row in text.splitlines():
        match = re.match(r"^ +(building_info_generic_entry\d+|entry_effect\d+|unit_name|garrison_size) ", row)
        if match:
            inside(extract(match.group(1), row.lstrip()), crop, ratio, key)
    sizes = [int(n) for n in re.findall(r"^ +garrison_size (?:\d+ ){4}(\d+)$", text, re.MULTILINE)]
    assert sorted(sizes) == sorted(Counter(site.units).values()), key
    assert text.count("Provides garrison:") == int(bool(site.units)), key
    actual = Counter(re.search(r"^UNITS (.*)", text, re.MULTILINE)[1].split(","))
    assert not (Counter(site.units) - actual), key
    eyes = text.count("icon_tooltip_available")
    for n in range(1, eyes + 1):
        name = f"{key}-detail{n}"
        _, detail, area = capture(base, "panels", name)
        for label in ("PANEL", "tooltip_default"):
            inside(extract(label, detail), area, ratio, name)
        assert site.name in detail, name
    # WH3 may move the settlement slot if there are several foreign buildings.
    x, y, size = logged_slot(path, scale)
    yy, xx = np.mgrid[0.12:0.88:50j, 0.12:0.88:50j]
    ink = 255 - openrgb(path)[np.int32(y + (yy - 0.5) * size), np.int32(x + (xx - 0.5) * size), 0]
    return ink, eyes


def sample(pixels, icon):
    y, x = np.mgrid[0.12:0.88:50j, 0.12:0.88:50j] if icon else np.mgrid[0.0625:0.9375:47j, 0.0625:0.9375:91j]
    return pixels[np.int32(y * len(pixels)), np.int32(x * pixels.shape[1])]


def normalise(arrays):
    data = np.asarray(arrays, dtype=float).reshape(len(arrays), -1)
    data -= data.mean(axis=1)[:, None]
    return data / np.linalg.norm(data, axis=1, keepdims=True)


def closest(observed, icon):
    """Compare with the entire current set and the 70 archived r2.7 designs."""
    candidates = []
    for old in (False, True):
        for item in LOCATIONS:
            folder = repo / item.art_folder
            if old:
                folder = repo / "preview/evidence/art-overhaul/released" / folder.name
            sub = "ui/buildings/icons" if icon else "ui/eventpics/all"
            img = (alpha if icon else openrgb)(folder / sub / (item.icon + ".png"))
            candidates.append(sample(img, icon))
    scores = normalise(list(observed.values())) @ normalise(candidates).T
    result = {}
    for name, row in zip(observed.keys(), scores, strict=True):
        target = int(name[:2]) - 1
        second = sorted(row)[-2]
        assert row.argmax() == target and row[target] > (0.52 if icon else 0.68), (
            name,
            row.argmax(),
            row[target],
        )
        result[name] = [round(float(row[target]), 5), round(float(second), 5)]
    print(
        f"PASS  {len(result)} {'icons' if icon else 'pictures'} matched in 140 candidates. "
        f"Minimum correlation {min(v[0] for v in result.values()):.3f}."
    )
    return result


def campaign(scale, *, later=True):
    base = BASE / str(scale)
    ratio = {140: 20 / 17, 160: 40 / 31}[scale]
    scrolls = eyes = 0
    icons, images = {}, {}
    for n, item in enumerate(LOCATIONS, 1):
        stem = f"{n:02}-{item.key}"
        icons[stem], count = building(base, item, scale, ratio)
        eyes += count
        key = f"{n:02}-discovery"
        pic, text = event(base, key, ratio, item.name)
        assert np.array_equal(pic, openrgb(base / "events" / (stem + ".png"))), key
        images[key] = sample(pic, False)
        if "ITEM vslider " in text:
            end, log = event(base, key + "-end", ratio, item.name)
            assert re.search(r"^ITEM bottom (?:\d+ ){4}inactive(?: |$)", log, re.MULTILINE), key
            assert extract("ITEM description_view", log)[1] < extract("ITEM description_view", text)[1], key
            assert np.corrcoef(pic.ravel(), end.ravel())[0, 1] > 0.98, key
            scrolls += 1
    print(
        f"PASS  {scale}% · 70 discoveries, {scrolls} scroll ends, 70 complete tooltip and garrison checks, "
        f"{eyes} eye panels."
    )
    if later:
        for k in (*CHOICES, *NOTICES):
            choice, phase = CHOICES[k] if k in CHOICES else (None, NOTICES[k])
            entry = FORMS[phase]
            n = entry.id % 100
            stem = f"{n:02}-{phase}"
            key = f"{n:02}-{'choice' if choice else 'incident'}-{k}"
            icons[stem], _ = building(base, entry, scale, ratio)
            site, title, *other = (DILEMMAS if choice else INCIDENTS)[k]
            assert LOCATIONS[n - 1].key == site
            pic, text = event(base, key, ratio, title)
            images[key] = sample(pic, False)
            if choice:
                assert text.count("ITEM choice_button ") == len(other) - 1
                assert f"CHOICE {choice}\n" in text and f" {site} {phase} " in text, key
        print(f"PASS  {len(CHOICES)} choices and {len(NOTICES)} incident panels with their later buildings.")
        for item in ("stand", "butchers", "marksman", "ledger"):
            n, title = ("06", "Pay Parade") if item == "ledger" else ("03", "Those Are Our Colours")
            name = f"{n}-reward-{item}"
            pic, _ = event(base, name, ratio, title, "cards")
            images[name] = sample(pic, False)
        pic, log = event(base, "09-earned", ratio, DILEMMAS["coach"][1], "cards")
        assert "CHOICE 2\n" in log and " coach remains " in log
        images["09-earned"] = sample(pic, False)
    return {"icons": closest(icons, True), "paintings": closest(images, False)}


if __name__ == "__main__":
    for scale in (140, 160):
        campaign(scale)
