"""Prepare the generated masters at WH3's native UI dimensions."""
from pathlib import Path
import subprocess
import sys
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo
from html import escape

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "preview"))
from locations import LOCATIONS


def package():
    body = []
    movies = []
    for i, item in enumerate(LOCATIONS[47:60], 48):
        key = item.art
        pair = []
        for kind, dest, size in (("paintings", "eventpics/all", "380x214!"),
                                 ("stamps", "buildings/icons", "74x74")):
            master = HERE / "masters" / kind / (key + ".png")
            target = HERE / "ui" / dest / (item.icon + ".png")
            target.parent.mkdir(parents=True, exist_ok=True)
            subprocess.run(["magick", master, "-resize", size, "-background", "none", "-gravity",
                            "center", "-extent", size.rstrip("!"), "-strip", "-define",
                            "png:exclude-chunks=date,time", "PNG32:" + str(target)], check=True)
            pair.append(target.relative_to(HERE).as_posix())
        movies.append(pair[0])
        body.append(f'<article><a href="masters/paintings/{key}.png"><img width="380" height="214" src="{pair[0]}" alt="{escape(item.name)}"></a>'
                    f'<footer><a href="masters/stamps/{key}.png"><img width="74" height="74" src="{pair[1]}" alt="Stamp"></a>'
                    f'<div><small>LOCATION {i}</small><h2>{escape(item.name)}</h2></div></footer></article>')
    cards = HERE / "ui/units/icons"
    cards.mkdir(parents=True, exist_ok=True)
    for name, scene, x in [("judy", "inn", 39), ("luna", "inn", 198), ("black_grail_knight", "blackgrail", 140)]:
        subprocess.run(["magick", HERE / f"ui/eventpics/all/ulu_{scene}.png", "-crop", f"98x212+{x}+0",
                        "+repage", "-resize", "60x130!", "-strip", "PNG32:" + str(cards / f"ulu_{name}.png")], check=True)
    head = """<!doctype html><html lang="en-GB"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Unusual Locations Uncapped · 48–60</title><style>
body{background:#181410;color:#f9e0bb;font:17px Georgia,serif;margin:4vw auto 10vw;max-width:840px;padding:0 15px}
header{text-align:center;border-block:1px solid #a68056;padding:1em 0;margin-bottom:2em}h1{font-size:clamp(24px,4vw,36px)}
small{color:#dfa05e;font:600 12px system-ui;letter-spacing:.18em}main{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(360px,100%),1fr));gap:2em}
article{background:#261e18;border:1px solid #816144}img{width:100%;height:auto;display:block}footer{display:flex;align-items:center;gap:1em;padding:1em}footer img{width:68px;background:#ecd4a5}h2{font-size:19px;margin:.35em 0}a:focus{outline:2px solid #FFC875}
</style><header><small>THE WORLD OVER &nbsp; · &nbsp; 48–60</small><h1>Unusual Locations Uncapped</h1>
Select any painting or stamp to see it at full size.</header><main>"""
    (HERE / 'index.html').write_text(head + '\n'.join(body) + '</main></html>\n')
    subprocess.run(['magick','montage', *movies,'-tile','3x','-geometry','380x214+3+3',
                    '-background','#181410','-strip','overview.png'], cwd=HERE, check=True)
    with ZipFile(ROOT / 'dist-preview/Unusual Locations Uncapped - Art 48-60.zip', 'w') as out:
        for path in sorted(HERE.rglob('*')):
            if path.suffix in ('.png','.md','.html'):
                out.writestr(ZipInfo(path.relative_to(HERE).as_posix()), path.read_bytes(), compress_type=ZIP_DEFLATED)


if __name__ == "__main__":
    package()
