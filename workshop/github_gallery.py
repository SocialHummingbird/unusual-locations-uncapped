"""Index the published screenshots for GitHub using the original, full-size PNGs."""

import json
import re
from pathlib import Path

from PIL import Image

from preview import HERE, LOCATIONS

INDEX = HERE / "README.md"
ROOT = HERE.parent


def index():
    release = json.loads((HERE / "uncapped_unusual_locations.json").read_text())
    slides = [s["path"] for s in release["screenshots"]]
    assert slides[0] == release["thumbnail"]
    catalogue = (ROOT / "LOCATIONS.md").read_text()
    guide = (ROOT / "preview/README.md").read_text()
    tips = re.findall(r"^\| (\d+) \| \*\*\[(.+?)\]\((preview/evidence/[^)]+\.png)\)", catalogue, re.M)
    # The catalogue can link a newer playtest next to the public tooltip.
    # Only an explicit link for this release can supply the archived panel.
    published = dict(re.findall(
        rf"^\| (\d+) \| [^|]+? · \[{re.escape(release['release'])}\]\((preview/evidence/[^)]+\.png)\)",
        catalogue, re.M,
    ))
    groups = []
    for path in slides[1:]:
        assert (HERE / path).is_file(), path
        if Path(path).stem.startswith("site-"):
            number = int(Path(path).stem.removeprefix("site-"))
            assert number == len(groups) + 1, path
            groups.append([path])
        else:
            assert groups, path
            groups[-1].append(path)

    lines = [
        f"# Unusual Locations Uncapped · {release['release']} screenshots",
        "",
        f"[Launcher thumbnail]({slides[0]}) · [Steam Workshop]({release['url']}) · [Campaign guide](../preview/README.md)",
        "",
        "Select a location to see its discovery and full building tooltip together. "
        "The last column contains spoilers. Each regiment appears in battle with its stat card open.",
    ]
    for n, (entry, site, images) in enumerate(zip(tips, LOCATIONS, groups, strict=True), 1):
        number, name, tooltip = entry
        assert int(number) == site.id % 100 == n and name == site.name, entry
        target = tooltip.removeprefix("preview/")
        assert f"]({target})" in guide, target
        if f"| [{name}](" in guide:
            assert f"| [{name}]({target})" in guide, name
        if number in published:
            assert (ROOT / tooltip).is_file(), tooltip
            tooltip = published[number]
        # The right-hand panel is the complete in-game tooltip, inset by six pixels.
        pair, *extras = images
        with Image.open(HERE / pair) as frame, Image.open(ROOT / tooltip) as tip:
            x, y = frame.width - 6 - tip.width, (frame.height - tip.height) // 2
            panel = frame.crop((x, y, x + tip.width, y + tip.height))
            assert panel.convert("RGB").tobytes() == tip.convert("RGB").tobytes(), (pair, tooltip)
        if n % 10 == 1:
            end = min(n + 9, len(groups))
            lines.extend([
                "",
                f"## Locations {n} to {end}" if end > n else f"## Location {n}",
                "",
                "| No. | Discovery and building | Tooltip only | Further images |",
                "| ---: | --- | --- | --- |",
            ])
        links = []
        for i, image in enumerate(extras, 1):
            label = "Stat card" if "/ulu-ror-" in image else f"Building {i}"
            links.append(f"[{label}]({image})")
        lines.append(f"| {n} | [{name}]({pair}) | [Tooltip](../{tooltip}) | {' · '.join(links) or '—'} |")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    INDEX.write_text(index())
