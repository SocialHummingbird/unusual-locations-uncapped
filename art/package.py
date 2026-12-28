"""Export the location, regiment and character artwork using ImageMagick 7."""

import argparse
import json
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from hashlib import sha256
from html import escape
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ART = Path(__file__).resolve().parent
ROOT = ART.parent
sys.path.insert(0, str(ROOT / "preview"))
from locations import GOAT, JUDY, KNIGHT, LAPS, LOCATIONS, LUNA, TRAM, WITNESSES, WYVERN

# The cards for the two established regiments live in batch seven, where the
# original regiments replaced the vanilla rewards. Origin remains the site ID.
CARDS = [
    (33, 7, WYVERN, "crag", "The Crag-Eater"),
    (34, 7, TRAM, "tram", "The Last Tram to Nuln"),
    (58, 6, KNIGHT, "knight", "The Black Grail Knight"),
    (60, 6, JUDY, "judy", "Judy"),
    (60, 6, LUNA, "luna", "Luna"),
    (63, 7, LAPS, "lap", "Da Last Lap Ladz"),
    (68, 7, GOAT, "goat", "The Unslain Goat"),
    (68, 7, WITNESSES, "witness", "The Witnesses"),
]
PORTRAIT = "ui/portraits/portholes/no_culture/" + GOAT + "_0.png"


@dataclass(frozen=True)
class Work:
    number: int
    name: str
    batch: int
    source: str
    path: str
    width: int
    height: int

    @property
    def base(self):
        return ART / f"batch-{self.batch:02}"

    @property
    def master(self):
        return self.base / self.source

    @property
    def export(self):
        return self.base / self.path


def catalogue():
    for n, site in enumerate(LOCATIONS, 1):
        assert site.id % 100 == n
        batch = int(site.art_folder.split("-")[-1])
        for kind, dest, w, h in (
            ("paintings", "eventpics/all", 380, 214),
            ("stamps", "buildings/icons", 74, 74),
        ):
            yield Work(
                n,
                site.name,
                batch,
                f"masters/{kind}/{site.art}.png",
                f"ui/{dest}/{site.icon}.png",
                w,
                h,
            )
    for n, batch, key, art, title in CARDS:
        yield Work(
            n,
            title,
            batch,
            f"masters/cards/{art}.png",
            f"ui/units/icons/{key}.png",
            60,
            130,
        )
    yield Work(
        68,
        "The Unslain Goat · Portrait",
        7,
        "masters/portraits/goat.png",
        "ui/campaign ui/agents/" + GOAT + ".png",
        128,
        128,
    )


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def export(work):
    w, h = work.width, work.height
    size = f"{w}x{h}"
    # Icons are ink masks. Preserve the engraved cut-outs and scale the whole
    # silhouette proportionally inside a four-pixel breathing space.
    if w == 74:
        args = [
            "-alpha",
            "on",
            "-channel",
            "RGB",
            "-fill",
            "#180f0a",
            "-colorize",
            "100",
            "+channel",
            "-trim",
            "+repage",
            "-background",
            "none",
            "-resize",
            "66x66",
        ]
        framing = "transparent trim, fit 66x66, centre"
    else:
        args = ["-resize", size + "^"]
        framing = "cover, centre"
    work.export.parent.mkdir(exist_ok=True, parents=True)
    subprocess.run(
        [
            "magick",
            str(work.master),
            *args,
            "-gravity",
            "center",
            "-extent",
            size,
            "-strip",
            "-define",
            "png:exclude-chunks=date,time",
            "PNG32:" + str(work.export),
        ],
        check=True,
    )
    row = dict(
        site=work.number,
        name=work.name,
        source=work.source,
        source_sha256=digest(work.master),
        path=work.path,
        sha256=digest(work.export),
        pixels=[w, h],
        crop=framing,
    )
    if w == 128:
        row["also_packed_as"] = PORTRAIT
    if work.path == f"ui/units/icons/{GOAT}.png":
        row["also_packed_as"] = f"ui/portraits/units/no_culture/{GOAT}_0.png"
    return row


def panel(work):
    name = escape(work.name)
    return (
        f'<a href="{work.source}"><img src="{work.path}" width="{work.width}" '
        f'height="{work.height}" alt="{name}"></a>'
    )


def review(batch, works, rows):
    base = works[0].base
    scenes = [w for w in works if w.width == 380]
    stamps = {w.number: w for w in works if w.width == 74}
    start, end = scenes[0].number, scenes[-1].number
    html = [
        """<!doctype html><html lang="en-GB"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Unusual Locations Uncapped · Artwork</title>
<style>
body{background:#191919;color:#f3e5cd;font:17px Georgia,serif;margin:4vw auto;max-width:1230px;padding:10px}
header{border-bottom:1px solid #967854;margin-bottom:24px}
h1{font-weight:400;font-size:clamp(28px,4vw,50px);margin:12px 0}
small{letter-spacing:.14em;font:13px system-ui;color:#dfbc83}img{display:block;max-width:100%;height:auto}
main{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(380px,100%),1fr));gap:24px}
article{width:fit-content;background:#30251e;margin:auto}a{color:inherit}
footer,section{display:flex;align-items:center;gap:14px}footer{background:#e4cfa4;color:#38221b;padding:5px 10px}
section{flex-wrap:wrap;align-items:start}figure{margin:8px 0;text-align:center;width:139px}
figure a{display:inline-block}figcaption{font-size:15px}
</style><header><small>UNUSUAL LOCATIONS UNCAPPED</small>""",
        f"<h1>Locations {start:02}–{end:02}</h1><p>In-game sizes · Select a picture to open its original. "
        '<a href="PROMPTS.md">Art direction</a></p></header><main>',
    ]
    for work in scenes:
        html.append(
            f"<article>{panel(work)}<footer>{panel(stamps[work.number])}"
            f"{work.number:02} · {escape(work.name)}</footer></article>"
        )
    html.append("</main>")
    others = [w for w in works if w.width in (60, 128)]
    if others:
        html.append("<h2>Unit cards and portraits</h2><section>")
        for work in others:
            html.append(
                f"<figure>{panel(work)}<figcaption>{work.number:02} · {escape(work.name)}</figcaption></figure>"
            )
        html.append("</section>")
    html.append("</html>")
    (base / "index.html").write_text("\n".join(html) + "\n")
    (base / "exports.json").write_text(
        json.dumps(rows, ensure_ascii=False, indent=2) + "\n"
    )
    subprocess.run(
        [
            "magick",
            "montage",
            *[w.export for w in scenes],
            "-tile",
            "3x" if len(scenes) > 10 else "2x",
            "-geometry",
            "380x214+3+3",
            "-background",
            "#1a1714",
            "-strip",
            base / "overview.png",
        ],
        check=True,
    )
    folder = ROOT / "dist-preview"
    folder.mkdir(exist_ok=True)
    archive = folder / f"Unusual Locations Uncapped - Art {start:02}-{end:02}.zip"
    with ZipFile(archive, "w") as z:
        for p in sorted(base.rglob("*")):
            if p.is_file() and p.suffix in {".html", ".md", ".json", ".png", ".svg"}:
                z.writestr(
                    ZipInfo(p.relative_to(base).as_posix()),
                    p.read_bytes(),
                    compress_type=ZIP_DEFLATED,
                )
    print(f"{start:02}–{end:02} · {len(rows)} designs · {digest(archive)}")


def package(batch=None):
    os.environ.setdefault("MAGICK_THREAD_LIMIT", "1")
    for n in [batch] if batch else range(1, 8):
        works = [w for w in catalogue() if w.batch == n]
        with ThreadPoolExecutor(max_workers=6) as pool:
            rows = list(pool.map(export, works))
        review(n, works, rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--batch", type=int, choices=range(1, 8))
    package(parser.parse_args().batch)
