"""Build an offline comparison of the two mod releases and the new game captures."""

import json
import os
import re
import sys
from collections import defaultdict
from hashlib import sha256
from html import escape
from pathlib import Path
from urllib.parse import quote

from check_art import RELEASE
from locations import KEEPERS, LOCATIONS

repo = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(repo / "tests"))
from check import scripts

output = repo / "preview/evidence/art-overhaul"


def link(path):
    return quote(os.path.relpath(path, output))


def build():
    frozen = repo / "dist-preview/r2.6/uncapped_unusual_locations.pack"
    assert sha256(frozen.read_bytes()).hexdigest() == RELEASE
    old = dict(scripts(frozen, 3, re.compile(".*")))
    release = dict(scripts(repo / "dist-preview/r2.7" / frozen.name, 3, re.compile(".*")))
    before = output / "before"
    before.mkdir(exist_ok=True)
    entries = defaultdict(list)
    for ledger in sorted(repo.glob("art/batch-*/exports.json")):
        for row in json.loads(ledger.read_text()):
            if row["path"] == f"ui/units/icons/{KEEPERS}.png":
                continue  # The Keepers arrived after both of these releases.
            folder = output / "released" / ledger.parent.name
            image = (folder / row["path"]).read_bytes()
            assert image == release[row["path"]] and (folder / row["source"]).is_file()
            row["sha256"] = sha256(image).hexdigest()
            if row.get("also_packed_as") not in release:
                row.pop("also_packed_as", None)
            entries[row["site"]].append((row, folder))
    page = [
        """<!doctype html>
<html lang="en-GB"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Unusual Locations Uncapped · r2.6 and r2.7</title>
<style>
body{max-width:1100px;margin:2em auto;padding:0 16px;background:#10161a;color:#efe5ce;font:16px/1.55 system-ui,sans-serif}
a{color:#edc989}header{display:flex;align-items:center;gap:16px;flex-wrap:wrap}h2{margin-right:auto;font-size:1.15rem}
section{padding:14px 0 30px;border-top:1px solid #645843}figure{display:flex;margin:0;align-items:center;gap:18px;flex-wrap:wrap}
figcaption{font-size:.95rem;color:#cebfa4;min-width:10em;flex:1}img{display:block;max-width:100%;height:auto}
.icon{background:#e4d4b6}select{padding:.5rem;max-width:100%}p{max-width:75ch}
</style><h1>Unusual Locations Uncapped</h1>
<p>Each pair shows r2.6 on the left and r2.7 on the right. Select the new drawing to see its master. The campaign links open the discovery, tooltip and card captures. Some show rewards.</p>
<label>Jump to <select onchange="location.hash=this.value"><option value="">Choose a location</option>"""
    ]
    for n, s in enumerate(LOCATIONS, 1):
        page.append(f'<option value="site-{n}">{n:02} · {escape(s.name)}</option>')
    page.append("</select></label>")
    records = []
    for n, s in enumerate(LOCATIONS, 1):
        name = f"{n:02}-{s.key}.png"
        page.append(
            f'<section id="site-{n}"><header><h2>{n:02} · {escape(s.name)}</h2>'
        )
        for label, path in [
            ("Discovery", f"160/events/{name}"),
            ("Tooltip", f"160/png/{name}"),
            ("Gallery", f"../../../workshop/r2.7/gallery/ulu-r27-site-{n:02}.png"),
        ]:
            page.append(f'<a href="{path}">{label}</a>')
        page.append("</header>")
        for row, folder in entries[n]:
            src = row["path"]
            master = folder / row["source"]
            w, h = row["pixels"]
            kind = {380: "Painting", 74: "Woodcut", 60: "Card", 128: "Portrait"}[w]
            filename = f"{n:02}-{kind.lower()}-{Path(src).name}"
            (before / filename).write_bytes(old[src])
            style = 'class="icon"' if w == 74 else ""
            title = escape(row["name"])
            capture = f"160/{'events' if w == 380 else 'png'}/{name}"
            if w == 60:
                capture = (
                    f"cards/{name}"
                    if n in (58, 60) or row["name"] == "The Unslain Goat"
                    else f"battles/ulu-ror-{n}.png"
                )
            if w == 128:
                capture = "states/portrait-140.webp"
            page.append(
                f'<figure><a href="before/{filename}"><img {style} src="before/{filename}" alt="r2.6 {title}"></a>'
                f'<a href="{link(master)}"><img {style} src="{link(folder / src)}" alt="r2.7 {title}"></a>'
                f'<figcaption>{kind} · {w} × {h}<br>{title}<br><a href="{capture}">In game</a></figcaption></figure>'
            )
            for key in [src] + (
                [row["also_packed_as"]] if "also_packed_as" in row else []
            ):
                records.append(
                    dict(
                        site=n,
                        design=row["name"],
                        type=kind,
                        packed=key,
                        master=link(master),
                        old_sha256=sha256(old[key]).hexdigest(),
                        sha256=row["sha256"],
                        screenshot=capture,
                    )
                )
        page.append("</section>")
    assert len(records) == 150 and len({x["sha256"] for x in records}) == 149
    (output / "changes.json").write_text(
        json.dumps(records, ensure_ascii=False, indent=2) + "\n"
    )
    (output / "compare.html").write_text("\n".join(page + ["</html>"]) + "\n")


if __name__ == "__main__":
    build()
