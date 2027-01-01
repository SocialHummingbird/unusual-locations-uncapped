"""Build a portable Workshop preview from the in-game building tooltips."""
from argparse import ArgumentParser
from html import escape
from pathlib import Path
from zipfile import ZipFile, ZipInfo
import re
import shutil
import subprocess
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'preview'))
from locations import LOCATIONS

ICON = 'uncapped_unusual_locations.png'
OFFLINE = 'uncapped_unusual_locations_offline_description.txt'
ARCHIVE = 'Unusual Locations Uncapped Workshop preview.zip'


def description(copy):
    for block in copy.strip().split('\n\n'):
        text = escape(block).replace('[b]', '<strong>').replace('[/b]', '</strong>')
        text = re.sub(r'\[url=(https://steamcommunity\.com/[^\]]+)\](.*?)\[/url\]', r'<a href="\1">\2</a>', text)
        text = text.replace('[i]', '<em>').replace('[/i]', '</em>')
        if text.startswith('[h2]'):
            yield '<h2>' + text[4:-5] + '</h2>'
        else:
            yield '<p>' + text + '</p>'


RELEASE = "r2.11"
PILOT = "r2.8"  # Last four-regiment gallery
OVERHAUL = "r2.7"
CAPTURES = HERE.parent / "preview/evidence/vanilla-pilot"
REVISED = {1, 34, 60, 68}
EARLIER = HERE.parent / "preview/evidence/art-overhaul"
REGIMENTS = {33: "The Crag-Eater", 34: "The Last Tram to Nuln", 63: "Da Last Lap Ladz", 68: "The Witnesses"}
CHARACTERS = {58: "The Black Grail Knight", 60: "Judy and Luna", 68: "The Unslain Goat"}


def panels(site):
    n = site.id % 100
    stem = f"{n:02d}-{site.key}.png"
    folder = CAPTURES if n in REVISED else EARLIER
    capture = folder / "160"
    left = [capture / "events" / stem]
    if n in CHARACTERS:
        left.append(capture / "garrison" / stem if n == 60 else folder / "cards" / stem)
    return left, capture / "png" / stem


def location_slide(site, target):
    """Pair native crops with a visible gutter. Never paint over native UI."""
    left, right = panels(site)
    subprocess.run([
        "magick", "-background", "#0a1015", "-gravity", "center",
        "(", *left, "-bordercolor", "#0a1015", "-border", "6x6", "-append", ")",
        right, "+append", "-bordercolor", "#0a1015", "-border", "6x6", "-strip",
        "-define", "png:exclude-chunks=date,time", target,
    ], check=True)


def slides(release, out):
    """Keep the released gallery frozen. Pair each regiment with its origin."""
    current = release == PILOT
    limit = 70 if release in (PILOT, OVERHAUL, "r2.6") else 60 if release == "r2.5" else 47
    paired = release in (PILOT, OVERHAUL)
    prefix = "ulu-" + release.replace(".", "")
    yield ICON, "Launcher emblem"
    if current:
        (out / "gallery").mkdir(exist_ok=True)
    for n, site in enumerate(LOCATIONS[:limit], 1):
        assert n == site.id % 100
        path = f"gallery/{prefix}-site-{n:02d}.png" if paired else f"gallery/ulu-tooltip-{n:02d}.png"
        label = site.name + " building tooltip"
        if current:
            location_slide(site, out / path)
        if paired:
            label = site.name + " · Discovery and building tooltip"
            if n in CHARACTERS:
                label += " · " + CHARACTERS[n]
        yield path, label
        if limit == 70 and n in REGIMENTS:
            path = f"gallery/{prefix}-ror-{n}.png" if paired else f"gallery/ulu-ror-{n}.png"
            if current:
                shutil.copyfile(CAPTURES / "battles" / f"ulu-ror-{n}.png", out / path)
            yield path, f"{REGIMENTS[n]} · {site.name} (location {n})"


def extras(dist, out, images, regiments=REGIMENTS, source_folder=CAPTURES):
    """Keep the battle originals lossless and fit the Steam preview limit."""
    with ZipFile(dist / "Unusual Locations Uncapped - RoR screenshots.zip", "w") as battles:
        for number in regiments:
            name = f"ulu-ror-{number:02}.png"
            source = out / "gallery" / name if source_folder is None else source_folder / "battles" / name
            battles.writestr(ZipInfo(source.name), source.read_bytes())
    steam = out / "steam"
    steam.mkdir(exist_ok=True)
    for name in images:
        src = out / name
        if src.stat().st_size < 1_000_000:
            continue
        target = steam / (src.stem + ".jpg")
        for quality in (93, 90, 87, 84, 80, 76, 72, 68):
            subprocess.run(["magick", src, "-sampling-factor", "4:4:4", "-strip",
                            "-quality", str(quality), target], check=True)
            if target.stat().st_size < 1_000_000:
                break
        else:
            raise ValueError(f"Workshop preview too large: {name}")


def build(release=RELEASE):
    if release == RELEASE:
        from full_gallery import run_gallery
        return run_gallery(rebuild=True)
    out = HERE / release
    dist = HERE.parent / "dist-preview"
    out.mkdir(exist_ok=True)
    dist /= release
    if (dist / ARCHIVE).exists():
        with ZipFile(dist / ARCHIVE) as previous:
            copy = previous.read(OFFLINE)
    else:
        copy = (HERE / release / OFFLINE).read_bytes()
    if release != "r2":
        shutil.copyfile(HERE / "r2/cover.png", out / "cover.png")
    shutil.copyfile(HERE / ICON, out / ICON)
    entries = list(slides(release, out))
    gallery = [p for p, _ in entries]
    if release == PILOT:
        assert len(set(gallery)) == len(gallery) == 75
        for number in REGIMENTS:
            index = gallery.index(f"gallery/ulu-r28-ror-{number}.png")
            assert gallery[index-1] == f"gallery/ulu-r28-site-{number:02d}.png"
    assert set((out / 'gallery').iterdir()) == {out / p for p in gallery[1:]}
    thumbs = []
    for i, (path, label) in enumerate(entries):
        text = escape(label)
        thumbs.append(f'<a href="{path}" aria-current="{str(i == 0).lower()}" aria-label="View image {i+1} of {len(gallery)}">'
                      f'<img src="{path}" alt="{text}"></a>')
    page = (HERE / 'preview.template.html').read_text()
    for key, value in {'RELEASE': release, 'MAIN': ICON, 'COUNT': str(len(gallery)), 'THUMBS': '\n'.join(thumbs),
                       'CAPTION': 'Launcher emblem', 'DESCRIPTION': '\n'.join(description(copy.decode()))}.items():
        page = page.replace(f'@{key}@', value)
    assert not re.search(r'@[A-Z]+@|\[/?(?:url|img|b|h2)\]', page)
    if release == PILOT:
        page = page.replace('../' + OFFLINE, OFFLINE)
        (out / OFFLINE).write_bytes(copy)
    (out / 'preview.html').write_text(page)
    dist.mkdir(parents=True, exist_ok=True)
    if release == PILOT:
        extras(dist, out, gallery[1:])
    with ZipFile(dist / ARCHIVE, 'w') as z:
        z.writestr(ZipInfo('preview.html'), page.replace('../' + OFFLINE, OFFLINE))
        z.writestr(ZipInfo(OFFLINE), copy)
        for path in ['cover.png', *gallery]:
            z.writestr(ZipInfo(path), (out / path).read_bytes())


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--release", choices=("r2", "r2.1", "r2.2", "r2.3", "r2.4", "r2.5", "r2.6", OVERHAUL, PILOT, RELEASE), default=RELEASE)
    build(parser.parse_args().release)
