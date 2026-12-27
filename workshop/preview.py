"""Build a portable Workshop preview from the in-game building tooltips."""
from argparse import ArgumentParser
from html import escape
from pathlib import Path
from zipfile import ZipFile, ZipInfo
import re
import shutil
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
        if text.startswith('[h2]'):
            yield '<h2>' + text[4:-5] + '</h2>'
        else:
            yield '<p>' + text + '</p>'


CURRENT = "r2.6"
PREVIOUS = "r2.5"
REGIMENTS = {33: "The Crag-Eater", 34: "The Last Tram to Nuln", 63: "Da Last Lap Ladz", 68: "The Witnesses"}


def slides(release, out):
    """Keep the released gallery frozen. Pair each regiment with its origin."""
    current = release == CURRENT
    limit = 70 if current else 60 if release == PREVIOUS else 47
    captures = HERE.parent / "preview/evidence/batch-07"
    yield ICON, "Launcher emblem"
    if current:
        (out / "gallery").mkdir(exist_ok=True)
    for n, site in enumerate(LOCATIONS[:limit], 1):
        assert n == site.id % 100
        path = f"gallery/ulu-tooltip-{n:02d}.png"
        if current:
            src = HERE / PREVIOUS / path
            if n in (33,34) or n >= 61:
                src = captures / "140/png" / f"{n:02d}-{site.key}.png"
            shutil.copyfile(src, out / path)
        yield path, site.name + " building tooltip"
        if current and n in REGIMENTS:
            path = f"gallery/ulu-ror-{n}.png"
            shutil.copyfile(captures / "battles" / Path(path).name, out / path)
            yield path, f"{REGIMENTS[n]} · {site.name} (location {n})"


def build(release=CURRENT):
    out = HERE / release
    dist = HERE.parent / "dist-preview"
    out.mkdir(exist_ok=True)
    copy = (HERE / OFFLINE).read_bytes()
    if release != CURRENT:
        dist /= release
        if (dist / ARCHIVE).exists():
            with ZipFile(dist / ARCHIVE) as previous:
                copy = previous.read(OFFLINE)
    if release != "r2":
        shutil.copyfile(HERE / "r2/cover.png", out / "cover.png")
    shutil.copyfile(HERE / ICON, out / ICON)
    entries = list(slides(release, out))
    gallery = [p for p, _ in entries]
    if release == CURRENT:
        assert len(set(gallery)) == len(gallery) == 75
        for number in REGIMENTS:
            index = gallery.index(f"gallery/ulu-ror-{number}.png")
            assert gallery[index-1] == f"gallery/ulu-tooltip-{number}.png"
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
    (out / 'preview.html').write_text(page)
    dist.mkdir(parents=True, exist_ok=True)
    with ZipFile(dist / ARCHIVE, 'w') as z:
        z.writestr(ZipInfo('preview.html'), page.replace('../' + OFFLINE, OFFLINE))
        z.writestr(ZipInfo(OFFLINE), copy)
        for path in ['cover.png', *gallery]:
            z.writestr(ZipInfo(path), (out / path).read_bytes())


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--release", choices=("r2", "r2.1", "r2.2", "r2.3", "r2.4", PREVIOUS, CURRENT), default=CURRENT)
    build(parser.parse_args().release)
