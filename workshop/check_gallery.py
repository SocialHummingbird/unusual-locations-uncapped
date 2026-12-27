"""Verify the offline release and the native crops used on all 75 slides."""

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
    CHARACTERS,
    CURRENT,
    HERE,
    ICON,
    LOCATIONS,
    OFFLINE,
    PREVIOUS,
    REGIMENTS,
)


def digest(data):
    return sha256(data).hexdigest()


def contains(canvas, path, x, y):
    with Image.open(path) as panel:
        area = x, y, x + panel.width, y + panel.height
        assert canvas.crop(area).tobytes() == panel.convert("RGB").tobytes(), path


def check():
    old = json.loads((HERE / PREVIOUS / "release.json").read_text())
    out = HERE / CURRENT
    dist = HERE.parent / "dist-preview"
    order = [ICON]
    for number in range(1, 71):
        order.append(f"gallery/ulu-r27-site-{number:02}.png")
        if number in REGIMENTS:
            order.append(f"gallery/ulu-r27-ror-{number}.png")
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
        assert gallery.read(OFFLINE) == (HERE / old["description"]).read_bytes()
        assert digest(gallery.read(OFFLINE)) == old["description_sha256"]
        assert digest(gallery.read("cover.png")) == old["cover_sha256"]
        assert digest(gallery.read(ICON)) == old["thumbnail_sha256"]
        assert len({digest(gallery.read(name)) for name in order}) == 75
        previous = {item["sha256"] for item in old["screenshots"][1:]}
        for path in order[1:]:
            data = gallery.read(path)
            assert data == (out / path).read_bytes() and digest(data) not in previous
            number = int(Path(path).stem.split("-")[-1])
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
                stem = f"{number:02}-{site.key}.png"
                tooltip = CAPTURES / "160/png" / stem
                painting = CAPTURES / "160/events" / stem
                left = [painting]
                if number in CHARACTERS:
                    left.append(CAPTURES / "cards" / stem)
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
    print(
        "75 slides. Launcher first, 70 new discovery and tooltip pairs, three character panels, four original battle captures. Cover and description preserved."
    )


if __name__ == "__main__":
    check()
