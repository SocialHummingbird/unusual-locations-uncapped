"""Build a portable Workshop preview with the local paintings and no event spoilers."""
from html import escape
from pathlib import Path
from zipfile import ZipFile, ZipInfo
import re
import shutil

HERE = Path(__file__).resolve().parent
OUT = HERE / 'r2'
ICON = 'uncapped_unusual_locations.png'
OFFLINE = 'uncapped_unusual_locations_offline_description.txt'
ARCHIVE = HERE.parent / 'dist-preview' / 'Unusual Locations Uncapped Workshop preview.zip'


def description():
    for block in (HERE / OFFLINE).read_text().strip().split('\n\n'):
        text = escape(block).replace('[b]', '<strong>').replace('[/b]', '</strong>')
        text = re.sub(r'\[url=(https://steamcommunity\.com/[^\]]+)\](.*?)\[/url\]', r'<a href="\1">\2</a>', text)
        if text.startswith('[h2]'):
            yield '<h2>' + text[4:-5] + '</h2>'
        else:
            yield '<p>' + text + '</p>'


def build():
    OUT.mkdir(exist_ok=True)
    shutil.copyfile(HERE / 'r1/cover.png', OUT / 'cover.png')
    shutil.copyfile(HERE / ICON, OUT / ICON)
    gallery = [ICON, *(p.relative_to(OUT).as_posix() for p in sorted((OUT / 'gallery').glob('*.jpg')))]
    assert gallery[1:] == [f'gallery/ulu-r{1 if i <= 20 else 2}-{i:02d}.jpg' for i in range(1, 48)]
    thumbs = []
    for i, path in enumerate(gallery):
        text = 'Launcher emblem' if i == 0 else f'Location painting {i}'
        thumbs.append(f'<a href="{path}" aria-current="{str(i == 0).lower()}" aria-label="View image {i+1} of {len(gallery)}">'
                      f'<img src="{path}" alt="{text}"></a>')
    page = (HERE / 'preview.template.html').read_text()
    for key, value in {'MAIN': ICON, 'COUNT': str(len(gallery)), 'THUMBS': '\n'.join(thumbs),
                       'CAPTION': 'Launcher emblem', 'DESCRIPTION': '\n'.join(description())}.items():
        page = page.replace(f'@{key}@', value)
    assert not re.search(r'@[A-Z]+@|\[/?(?:url|img|b|h2)\]', page)
    (OUT / 'preview.html').write_text(page)
    ARCHIVE.parent.mkdir(exist_ok=True)
    with ZipFile(ARCHIVE, 'w') as z:
        z.writestr(ZipInfo('preview.html'), page.replace('../' + OFFLINE, OFFLINE))
        z.writestr(ZipInfo(OFFLINE), (HERE / OFFLINE).read_bytes())
        for path in ['cover.png', *gallery]:
            z.writestr(ZipInfo(path), (OUT / path).read_bytes())


if __name__ == '__main__':
    build()
