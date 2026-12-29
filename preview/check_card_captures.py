"""Verify the UI identity and interior pixels of the 14 card, portrait and item designs."""

import re
from functools import lru_cache

import numpy as np
from check_captures import openrgb, repo
from check_full_captures import BASE, capture, extract, normalise
from locations import GOAT, JUDY, KEEPERS, KNIGHT, LAPS, LUNA, TRAM, WITNESSES, WYVERN

REGIMENTS = {
    "09": (KEEPERS, "Keepers of the Pyre"),
    "33": (WYVERN, "The Crag-Eater (Feral Wyvern)"),
    "34": (TRAM, "The Last Tram to Nuln"),
    "63": (LAPS, "Da Last Lap Ladz"),
    "68": (WITNESSES, "The Witnesses"),
}
CHARACTERS = {
    "58-knight": (KNIGHT, "The Black Grail Knight"),
    "60-judy": (JUDY, "Judy"),
    "60-luna": (LUNA, "Luna"),
    "68-goat": (GOAT, "The Unslain Goat"),
}
BATTLES = {**{"ulu-ror-" + n: entry for n, entry in REGIMENTS.items()}, **CHARACTERS}
ITEMS = {
    "03-stand": ("ulu_last_stand", "The Standard of the Last Stand"),
    "03-butchers": ("ulu_butchers_colours", "The Butcher’s Colours"),
    "03-marksman": ("ulu_marksman", "The Marksman’s Pennant"),
    "06-ledger": ("ulu_quartermasters_ledger", "The Quartermaster’s Ledger"),
}
SUB = {"unit": "ui/units/icons", "item": "ui/campaign ui/ancillaries", "face": "ui/campaign ui/agents"}
SCALES = {140: 20 / 17, 160: 40 / 31}


@lru_cache(maxsize=3)
def library(kind):
    """Current art plus the archived alternatives where they exist."""
    keys = [GOAT] if kind == "face" else [u for u, _ in (ITEMS if kind == "item" else BATTLES).values()]
    ref = {}
    for k in keys:
        (path,) = (repo / "art").glob(f"batch-*/{SUB[kind]}/{k}.png")
        ref[k] = openrgb(path)
        old = repo / "preview/evidence/art-overhaul/released" / path.relative_to(repo / "art")
        if old.exists() and old.read_bytes() != path.read_bytes():
            ref["earlier-" + k] = openrgb(old)
    return ref


def compare(frame, kind, centres):
    """Sample within the frame, away from badges and bars. Search a small
    region for UI offsets and differences between scaled and nominal sizes.
    """
    refs = library("unit" if kind == "inactive" else kind)
    if kind == "inactive":
        # The engine desaturates the regiment already serving in this army.
        refs = {k: v @ [0.299, 0.587, 0.114] for k, v in refs.items()}
        frame = frame @ [0.299, 0.587, 0.114]
    y, x = np.mgrid[-0.28:0.24:16j, -0.30:0.30:12j]
    expected = normalise(
        [a[np.int32((y + 0.5) * len(a)), np.int32((x + 0.5) * a.shape[1])] for a in refs.values()]
    )
    dx, dy, size = np.mgrid[-4:5:2, -8:9:2, 0.86:1.13:0.04].reshape(3, -1, 1, 1)
    nearest = []
    for cx, cy, w, h in centres:
        samples = frame[np.int32(cy + dy + h * size * y), np.int32(cx + dx + w * size * x)]
        nearest.append((normalise(samples) @ expected.T).max(axis=0))
    return dict(zip(refs, np.max(nearest, axis=0), strict=True))


def match(results, name, frame, kind, key, *centres):
    scores = compare(frame, kind, centres)
    result = scores.pop(key)
    other = max(scores, key=scores.get)
    assert result > 0.54 and result > scores[other], (name, key, result, other, scores[other])
    results[name] = [round(float(result), 5), round(float(scores[other]), 5)]


def centre(rect, ratio, crop=(0, 0), factor=1):
    x, y, w, h = rect
    return (
        (x + w / 2) * ratio - crop[0],
        (y + h / 2) * ratio - crop[1],
        w * ratio * factor,
        h * ratio * factor,
    )


def battles(base, ratio, results):
    expected = dict(BATTLES)
    if base.name == "160":
        expected.update({key + "-3d": value for key, value in CHARACTERS.items()})
    for name, (unit, title) in expected.items():
        text = (base / "logs" / (name + ".txt")).read_text()
        selected = re.search(r"^selected (\d+) (\w+) ", text, re.MULTILINE)
        assert selected and selected[2] == unit, name
        rect = extract("ui " + selected[1], text)
        assert rect[2:] == (60, 130) and f" {selected[1]} " + " ".join(map(str, rect)) + " selected\n" in text
        assert re.search(r"^ui tx_unit-type .* default " + re.escape(title) + "$", text, re.MULTILINE), name
        assert " Stats\n" in text and " Abilities\n" in text and "ui dy_men " in text, name
        stats = re.findall(r"^ui stat_name (?:\d+ ){4}\w+ +(.+)$", text, re.MULTILINE)
        required = [
            "Armour",
            "Leadership",
            "Speed",
            "Melee Attack",
            "Melee Defence",
            "Weapon Strength",
            "Charge Bonus",
        ]
        if unit in (KEEPERS, TRAM, LAPS):
            required.extend(["Ammunition", "Range", "Missile Strength"])
        assert stats == required and text.count("ui dy_value ") == len(stats), (name, stats)
        for label in ("ui info_panel_parent", "ui ability_list"):
            x, y, w, h = extract(label, text)
            assert 0 <= x and 0 <= y and (x + w) * ratio < 2560 and (y + h) * ratio < 1440
        if unit in {k for k, _ in REGIMENTS.values()}:
            assert f"ui unit_cat_frame {rect[0] + 12} {rect[1] + 94} 36 36 renown" in text
        frame = openrgb(base / "battles" / (name + ".png"))
        assert frame.shape == (1440, 2560, 3)
        match(results, name, frame, "unit", unit, centre(rect, ratio))
        if unit == GOAT and not name.endswith("-3d"):
            match(
                results,
                name + "-portrait",
                frame,
                "face",
                GOAT,
                (125 * ratio, 1440 - 139 * ratio, 180 * ratio, 180 * ratio),
            )


def heroes(base, ratio, results):
    for tag, (unit, name) in CHARACTERS.items():
        if unit == GOAT:
            continue
        group = tag[:2] + "-garrison"
        path, _, crop = capture(base, "garrison", group)
        hover, text, _ = capture(base, "cards", group + "-" + unit[4:])
        slot, cqi = re.search(rf"^UNIT (\d+) (\d+) {unit}$", text, re.MULTILINE).groups()
        cells = re.findall(r"^TROOP ((?:\d+ ){4})CcoCampaignUnit(\d+)", text, re.MULTILINE)
        rect, found = cells[int(slot)]
        assert cqi == found and "HOVER " in text, tag
        title = re.search(r"^tx_unit-type .* default (.+)$", text, re.MULTILINE)[1]
        if title != name:
            assert slot == "0" and "COMMANDER NAME IN FIRST CARD" in text, title
            print(f"NOTE  {unit} is the first defender. Commander hover title is {title}.")
        box = tuple(map(int, rect.split()))
        match(results, tag + "-garrison", openrgb(path), "unit", unit, centre(box, ratio, crop))
        match(results, tag + "-hover", openrgb(hover), "unit", unit, centre(box, ratio))
        if base.name == "160":
            village, log, area = capture(base, "garrison", tag[:2] + "-village")
            prefix = [KNIGHT] if unit == KNIGHT else [LUNA, JUDY]
            assert "\nUNITS " + ",".join(prefix) + "," in log
            rects = re.findall(r"^garrison_list (\d+) (\d+) 161 110 ", log, re.MULTILINE)
            x, y = map(int, rects[0 if unit == KNIGHT else 1])
            box = x + prefix.index(unit) * 23, y + 10, 23, 50
            match(results, tag + "-village", openrgb(village), "unit", unit, centre(box, ratio, area))
    for state in ("roaming", "embedded"):
        name = "68-" + state
        path, text, _ = capture(base, "cards", name)
        assert re.search(rf"^GOAT \d+ {GOAT} " + ("true" if state == "embedded" else "false"), text)
        frame = openrgb(path)
        match(results, name + "-face", frame, "face", GOAT, centre(extract("subpanel_character", text), ratio))
        if state == "embedded":
            assert re.search(rf"^SLOT \d+ \d+ {GOAT} ", text, re.MULTILINE)
            x, y = map(int, re.search(r"^LandUnit 0 (\d+) (\d+) ", text, re.MULTILINE).groups())
            match(results, name, frame, "unit", GOAT, centre((x + 60, y, 60, 130), ratio))
            if base.name == "160":
                # A full-size view of each defender for the offline gallery.
                # The deck is staged. Their real home is the garrison above.
                for pos, unit in enumerate((LUNA, KNIGHT, JUDY), 1):
                    left, top = map(
                        int, re.search(rf"^LandUnit {pos} (\d+) (\d+) {unit} ", text, re.MULTILINE).groups()
                    )
                    match(results, "deck-" + unit, frame, "unit", unit, centre((left, top, 60, 130), ratio))
    _, text, _ = capture(base, "cards", "68-commission")
    assert " " + GOAT + " false" in text


def regiments(base, ratio, results):
    # The existing save has one regiment already raised. Four more are hired
    # together, before the three guest defenders and the Goat join the army.
    for n, (unit, title) in REGIMENTS.items():
        for view in ("ror", "army"):
            name = n + "-" + view
            path, text, _ = capture(base, "cards", name)
            assert re.search(r"^tx_unit-type .* default " + re.escape(title) + "$", text, re.MULTILINE), name
            assert "HOVER " in text and " " + unit + "\n" in text
            if view == "ror":
                key = unit + "_mercenary"
                r = extract(key, text)
                status = "inactive" if unit == KEEPERS else "hover"
                assert re.search(rf"^{key} (?:\d+ ){{4}}{status}(?: |$)", text, re.MULTILINE)
                kind = "inactive" if status == "inactive" else "unit"
                # The component includes the price at the foot and the right gutter.
                art = (r[0] + 5, r[1] + 12, 60, 130)
                match(results, name, openrgb(path), kind, unit, centre(art, ratio))
            else:
                assert re.search(rf"^UNIT \d+ \d+ {unit} ", text, re.MULTILINE)
                # Pre-embedding row. Centres are spaced at the width of one card.
                slot = {"09": 6, "33": 11, "34": 12, "63": 13, "68": 1}[n]
                coords = (1280 + (slot - 7) * 60 * ratio, 1440 - 137 * ratio, 60 * ratio, 130 * ratio)
                match(results, name, openrgb(path), "unit", unit, coords)
    # A second run earns and hires the Keepers with the original pool still empty.
    for name in ("09-active", "09-hired"):
        path, text, _ = capture(base, "cards", name)
        assert " coach remains " in text and "POOL coach " + KEEPERS in text
        assert re.search(r"^tx_unit-type .* default Keepers of the Pyre$", text, re.MULTILINE)
        if name == "09-active":
            key = KEEPERS + "_mercenary"
            assert re.search(rf"^{key} (?:\d+ ){{4}}hover(?: |$)", text, re.MULTILINE)
            x, y, _, _ = extract(key, text)
            x, y = x + 5, y + 12
        else:
            assert re.search(rf"^UNIT 122 \d+ {KEEPERS} ", text, re.MULTILINE)
            x, y = map(int, re.search(rf"^LandUnit 5 (\d+) (\d+) {KEEPERS} ", text, re.MULTILINE).groups())
        match(results, name, openrgb(path), "unit", KEEPERS, centre((x, y, 60, 130), ratio))


def ancillaries(base, ratio, results):
    badges = set()
    for slug, (item, title) in ITEMS.items():
        n, tag = slug.split("-")
        reward = n + "-reward-" + tag
        _, text, _ = capture(base, "cards", reward)
        assert title in text and "ITEM pic_frame" in text and "ITEM dilemma " in text
        assert "CHOICE " + ("2" if tag == "ledger" else "1") in text
        for place in ("pool", "assigned"):
            label = slug + "-" + place
            path, text, crop = capture(base, "cards", label)
            assert "HELD " + item + " true " + ("false" if place == "pool" else "true") in text
            assert re.search(
                r"^dy_heading_textbox_copy_0 .* " + re.escape(title) + r" \(Uncommon\)", text, re.MULTILINE
            )
            x, y = map(
                int,
                re.search(
                    r"^dy_name (\d+) (\d+) \d+ 50 " + re.escape(title) + "$", text, re.MULTILINE
                ).groups(),
            )
            rect = (x, y, 50, 50)
            match(results, label, openrgb(path), "item", item, centre(rect, ratio, crop))
        if tag == "ledger":
            continue
        for place in ("prebattle", "on-unit"):
            label = slug + "-" + place
            path, text, _ = capture(base, "cards", label)
            if place == "prebattle":
                rect = extract(item, text)
                assert re.search(rf"^{item} (?:\d+ ){{4}}hover(?: |$)", text, re.MULTILINE), label
            else:
                assert re.search(rf"^{item} (?:\d+ ){{4}}inactive(?: |$)", text, re.MULTILINE), label
                seen = {
                    tuple(map(int, line.split()))
                    for line in re.findall(r"^ancillary_banner_item ((?:\d+ ){4})active", text, re.MULTILINE)
                }
                assert badges < seen
                (rect,) = seen - badges
                badges = seen
            match(results, label, openrgb(path), "item", item, centre(rect, ratio))
    assert len(badges) == 3


def check_cards(scale):
    base, ratio, scores = BASE / str(scale), SCALES[scale], {}
    for verify in (regiments, heroes, battles, ancillaries):
        verify(base, ratio, scores)
    print(
        f"PASS  {scale}% · nine cards, one portrait and four items. "
        f"{len(scores)} image matches, minimum correlation {min(v[0] for v in scores.values()):.3f}."
    )
    return scores


if __name__ == "__main__":
    for scale in SCALES:
        check_cards(scale)
