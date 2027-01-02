"""Verify the offline release and the native crops used on the r2.8 to r2.12 slides."""

import json
import re
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile

from PIL import Image

from preview import (
    ARCHIVE,
    CAPTURES,
    REVISED,
    panels,
    PILOT,
    HERE,
    ICON,
    LOCATIONS,
    OFFLINE,
    OVERHAUL,
    REGIMENTS,
)


def digest(data):
    return sha256(data).hexdigest()


def contains(canvas, path, x, y):
    with Image.open(path) as panel:
        area = x, y, x + panel.width, y + panel.height
        assert canvas.crop(area).tobytes() == panel.convert("RGB").tobytes(), path


def check_pilot():
    old = json.loads((HERE / OVERHAUL / "release.json").read_text())
    out = HERE / PILOT
    dist = HERE.parent / "dist-preview" / PILOT
    order = [ICON]
    for number in range(1, 71):
        order.append(f"gallery/ulu-r28-site-{number:02}.png")
        if number in REGIMENTS:
            order.append(f"gallery/ulu-r28-ror-{number}.png")
    assert len(order) == 75
    with (
        ZipFile(dist / ARCHIVE) as gallery,
        ZipFile(dist / "Unusual Locations Uncapped - RoR screenshots.zip") as battles,
    ):
        assert gallery.testzip() is None and battles.testzip() is None
        assert gallery.namelist() == ["preview.html", OFFLINE, "cover.png", *order]
        assert len(battles.namelist()) == 4
        page = gallery.read("preview.html").decode()
        assert re.findall(r'<a href="(.*?)" aria-current=', page) == order
        assert gallery.read(OFFLINE) == (out / OFFLINE).read_bytes()
        assert digest(gallery.read(OFFLINE)) == old["description_sha256"]
        assert digest(gallery.read("cover.png")) == old["cover_sha256"]
        assert digest(gallery.read(ICON)) == old["thumbnail_sha256"]
        assert len({digest(gallery.read(name)) for name in order}) == 75
        previous = old["screenshots"]
        assert len(previous) == 75
        modified = []
        for i, path in enumerate(order[1:], 1):
            data = gallery.read(path)
            assert data == (out / path).read_bytes()
            number = int(Path(path).stem.split("-")[-1])
            # Each battle HUD also shows the other regiments and embedded Hero.
            differs = digest(data) != previous[i]["sha256"]
            assert differs == (number in REVISED or "ror-" in path), path
            if differs:
                modified.append(i + 1)
            frame = Image.open(BytesIO(data)).convert("RGB")
            if "ror-" in path:
                original = f"ulu-ror-{number}.png"
                assert frame.size == (2560, 1440)
                assert (
                    battles.read(original)
                    == (CAPTURES / "battles" / original).read_bytes()
                    == data
                )
            else:
                site = LOCATIONS[number - 1]
                left, tooltip = panels(site)
                sizes = []
                for p in left:
                    with Image.open(p) as panel:
                        sizes.append(panel.size)
                width = max(w for w, h in sizes) + 12
                height = sum(h + 12 for w, h in sizes)
                with Image.open(tooltip) as panel:
                    assert frame.size == (
                        width + panel.width + 12,
                        max(panel.height, height) + 12,
                    )
                    contains(
                        frame, tooltip, 6 + width, (frame.height - panel.height) // 2
                    )
                y = (frame.height - height) // 2
                for source, (w, h) in zip(left, sizes):
                    contains(frame, source, 6 + (width - w) // 2, y + 6)
                    y += h + 12
            print("PASS", path, frame.size)
    assert modified == [2, 35, 36, 37, 63, 67, 72, 73]
    print(
        "75 slides. Launcher first, 70 discovery and tooltip pairs, three character panels and four battle captures. Eight slides updated. Cover and description preserved."
    )


def check():
    from full_gallery import run_gallery
    from github_gallery import INDEX, index
    check_pilot()
    run_gallery()
    assert INDEX.read_text() == index(), "Refresh the GitHub gallery with python -B workshop/github_gallery.py"
    print("PASS  GitHub gallery, catalogue and campaign guide match the published screenshots.")


if __name__ == "__main__":
    check()
