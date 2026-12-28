"""Build local reference comparisons. Never include the extracted originals in the pack."""

from html import escape
import re
from urllib.parse import quote

from pilot import (
    BASE,
    FROZEN,
    LOCAL,
    PILOT,
    ROOT,
    WORKS,
    DEFAULT_DATA,
    build_preview,
    digest,
    read_json,
    require,
    scripts,
    unpack,
)

# Names describe the installed references. The request record supplies the paths.
LABELS = {
    "e01": ("Sea Attrition", "The False Beacon", "Reef Attrition"),
    "i01": ("Grail Knight Grave", "The False Beacon", "Cathayan Caravan"),
    "e34": ("Imperial Supplies", "A Stranded Steam Tank", "Economy Down · Chaos Dwarfs"),
    "i34": ("Cathayan Caravan", "A Stranded Steam Tank", "War Machine Graveyard"),
    "e60": ("Elector Politics", "The Storyteller and the Daemon", "Celebration · Vampire Counts"),
    "i60": ("Peg Street Pawnbroker", "The Storyteller and the Daemon", "Red Moon Inn"),
    "e68": ("Celebration · Beastmen", "The Altar of the Unslain Goat", "Full Moon · Beastmen"),
    "i68": ("Sacred Scythe", "The Altar of the Unslain Goat", "Norscan Binding · Nurgle"),
    "tram": ("Steam Tank", "The Last Tram to Nuln", "Steam Tank RoR"),
    "judy": ("Damsel", "Judy", "Celestial Wizard"),
    "luna": ("Alluress", "Luna", "Exalted Daemonette"),
    "goat": ("Karanak", "The Unslain Goat", "White Wolfdog RoR"),
    "witness": ("Bestigor Herd", "The Witnesses", "Bestigor Herd RoR"),
    "portrait": ("Beastlord", "The Unslain Goat", "Bray-Shaman"),
}
PROOF = ROOT / "preview/evidence/vanilla-pilot"
MATERIAL = "../../art/pilot/"
PROOF_URL = "../../preview/evidence/vanilla-pilot/"
SITES = ("01-beacon", "34-tank", "60-inn", "68-altar")


def load():
    book = read_json(PILOT / "requests.json")
    attempts = {r["id"]: r for r in book["attempts"]}
    register = read_json(PILOT / "exports.json")
    require(digest(FROZEN) == register["baseline_sha256"] == BASE, "Wrong release")
    baseline = unpack(FROZEN)
    pack = LOCAL / "build" / build_preview.OUTPUT.name
    require(digest(pack) == register["pack_sha256"], "Rebuild the pilot first")
    packed = unpack(pack)
    chosen = {}
    for row in register["exports"]:
        r = attempts[row["attempt"]]
        key, internal = r["key"], r["output"]
        require(row["path"] == internal and row["source_sha256"] == r["sha256"], key)
        path = LOCAL / "r27" / internal
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(baseline[internal])
        require((LOCAL / "build" / internal).read_bytes() == packed[internal], key)
        chosen[key] = r
    require(chosen.keys() == LABELS.keys(), "Incomplete review")
    sources = {(a["pack"], a["internal"]): a for r in chosen.values() for a in r["inputs"][1:3]}
    for pack in {k[0] for k in sources}:
        missing = [p for f, p in sources if f == pack and not (LOCAL / "vanilla" / p).is_file()]
        if missing:
            for path, blob in scripts(
                DEFAULT_DATA / pack, 1, re.compile("|".join(map(re.escape, missing)))
            ):
                out = LOCAL / "vanilla" / path
                out.parent.mkdir(parents=True, exist_ok=True)
                out.write_bytes(blob)
    for a in sources.values():
        require(digest(LOCAL / a["file"]) == a["sha256"], a["internal"])
    return chosen


def cell(r, i):
    key = r["key"]
    label = LABELS[key][i]
    if i == 1:
        path = "build/" + r["output"]
        extra = f'data-original="{quote("r27/" + r["output"])}" data-new="{quote(path)}"'
        title = f"{r['id']} · {r['decision']}"
        link = f"{MATERIAL}masters/{key}.png"
    else:
        ref = r["inputs"][1 if i == 0 else 2]
        path, extra, link = ref["file"], "", ref["file"]
        title = f"{ref['pack']} · {ref['internal']}"
    return (
        f'<a class="sample {"new" if i == 1 else "source"}" href="{quote(link)}" '
        f'title="{escape(title)}"><span class="pane"><img {extra} src="{quote(path)}" '
        f'alt="{escape(label)}"></span><span class="name">{escape(label)}</span></a>'
    )


def row(book, key, kind):
    return (
        f'<div class="trio {kind}" id="{key}">'
        + "".join(cell(book[key], i) for i in range(3))
        + "</div>"
    )


def headings():
    return (
        '<div class="trio heads"><span>Vanilla</span><span class="label">Pilot</span>'
        "<span>Vanilla</span></div>"
    )


def title(page, name, info):
    return (
        f"<header><div><small>Unusual Locations Uncapped　/　Art review　·　{page} of 2</small>"
        f'<h1>{name}</h1></div><div class="info">{info}</div></header>'
    )


def spreads(book):
    art = title(
        1,
        "Discoveries &amp; building icons",
        "Four locations　·　Eight designs<br>380 × 214　 /　 74 × 74",
    )
    art += headings()
    for stem in SITES:
        n = stem[:2]
        art += (
            '<div class="location">'
            + row(book, "e" + n, "scene")
            + row(book, "i" + n, "stamp")
            + "</div>"
        )
    units = title(
        2,
        "Unit cards &amp; portrait",
        "Two regiments　·　Three characters　·　One portrait<br>60 × 130 cards　 /　 128 × 128 campaign portrait",
    )
    units += '<div class="grid">'
    for key, name in [
        ("tram", "34　/　Steam Tank"),
        ("witness", "68　/　Bestigors"),
        ("judy", "60　/　Judy"),
        ("luna", "60　/　Luna"),
        ("goat", "68　/　The Unslain Goat"),
    ]:
        units += f"<section><h2>{name}</h2>{headings()}{row(book, key, 'card')}</section>"
    units += (
        f'<section class="mask"><h2>68　/　In the campaign</h2><div>'
        f'<a href="{PROOF_URL}cards/portrait-140.png"><img src="{PROOF_URL}cards/portrait-140.png" '
        'alt="The Goat in the circular campaign porthole"></a><p><b>140% interface scale</b>'
        "The horns and plume fit inside the circular frame. The brim sits just above the eye."
        "</p></div></section></div>"
    )
    units += (
        '<section class="wide"><h2>68　/　The Unslain Goat　·　2D portrait</h2>'
        + headings()
        + row(book, "portrait", "face")
        + "</section>"
    )
    return f'<article id="locations">{art}</article><article id="units">{units}</article>'


def shot(path, caption):
    require((PROOF / path).is_file(), path)
    src = PROOF_URL + quote(path)
    return (
        f'<a href="{src}"><img src="{src}" alt="{escape(caption)}"><span>{escape(caption)}</span></a>'
    )


def captured():
    html = [
        '<article id="campaign"><h1>In the game</h1><p>Immortal Empires　·　2560 × 1440　·　'
        "Staged on a private campaign copy. Open a frame for the full image.</p>"
    ]
    for s in (140, 160):
        html.append(
            f'<details id="scale{s}" {"open" if s == 140 else ""}><summary>{s}% interface scale</summary>'
        )
        for stem in SITES:
            name = LABELS["e" + stem[:2]][1]
            html.append(f'<h2>{name}</h2><div class="proof">')
            html.append(shot(f"{s}/events/{stem}-screen.webp", "Discovery window"))
            html.append(shot(f"{s}/png/{stem}.png", "Full building tooltip"))
            html.append("</div>")
        html.append('<h2>Garrison and recruitment</h2><div class="proof">')
        html.append(shot(f"{s}/garrison/60-inn.png", "Judy and Luna in the garrison"))
        html.append(shot(f"cards/recruitment-{s}.png", "Regiments of Renown"))
        html.append('</div><h2>The Unslain Goat</h2><div class="proof">')
        html.append(shot(f"cards/portrait-{s}.png", "2D portrait"))
        html.append(shot(f"cards/goat-{s}.png", "Independent Hero"))
        html.append('</div><div class="proof single">')
        html.append(shot(f"cards/roster-{s}.png", "Embedded Hero and both regiments"))
        html.append("</div></details>")
    html.append(
        '<details><summary>Dilemmas &amp; later buildings　·　140%</summary><div class="proof">'
    )
    for f, title in (
        ("choices/horses1.webp", "More Horses"),
        ("140/png/34-blockhouse.png", "The Iron Blockhouse"),
        ("choices/altar0.webp", "An Unfortunate Matter of Seniority"),
        ("140/png/68-goatshrine.png", "Shrine of the Unslain Goat"),
    ):
        html.append(shot(f, title))
    html.append(
        '</div></details><details><summary>Manual battle deployment　·　160%</summary><div class="proof single">'
    )
    for f, title in (
        ("ulu-ror-34", "The Last Tram to Nuln"),
        ("ulu-ror-68", "The Witnesses"),
        ("goat", "The Unslain Goat"),
    ):
        html.append(shot(f"battles/{f}.png", title))
    html.append(
        "</div></details><details><summary>Campaign Hero card fix　·　140%</summary>"
        "<p>The Hero row needs its own file path. Both card paths now point to the same drawing.</p>"
        '<div class="proof">'
    )
    html.append(shot("cards/r27-140.png", "r2.7 · Goblin fallback"))
    html.append(shot("cards/upgrade-140.png", "Same save · Pilot Hero card"))
    html.append("</div></details></article>")
    return "".join(html)


def notes(book):
    out = [
        '<article id="notes"><h1>References &amp; decisions</h1><p>Each final request used both game originals. '
        "The file links open the exact inputs. The full history includes the earlier drafts and corrections.</p>"
    ]
    for key, r in book.items():
        w = WORKS[r["output"]]
        name = f"{w.number:02}　/　{w.name}　·　{w.width} × {w.height}"
        out.append(f"<details><summary>{escape(name)}</summary><p>{escape(r['decision'])}</p>")
        for ref, role in zip(r["inputs"][1:3], r["roles"][1:3]):
            out.append(
                f'<p><a href="{quote(ref["file"])}">{ref["pack"]}　/　{ref["internal"]}</a><br>{escape(role)}</p>'
            )
        out.append(
            f'<p><a href="{MATERIAL}masters/{key}.png">Selected master</a>　·　'
            f'<a href="build/{quote(r["output"])}">Game export</a>　·　'
            f'<a href="r27/{quote(r["output"])}">r2.7 export</a></p>'
        )
        out.append(f"<pre>{escape(r['args']['prompt'])}</pre></details>")
    out.append(
        f'<p><a href="{MATERIAL}requests.json">All 30 generation requests</a>　·　'
        f'<a href="{MATERIAL}exports.json">Export ledger</a></p></article>'
    )
    return "".join(out)


STYLE = """
*{box-sizing:border-box}
:root{--gold:#f1c77e;--ink:#f0e8d6;--quiet:#bfb6a6;--rule:#544939;
--panel:#1c1b1b;--serif:"Noto Serif",Georgia,serif;scroll-padding-top:78px}
body{background:#101010;color:var(--ink);font:15px/1.55 "Noto Sans",sans-serif;margin:0}
article,nav{width:min(100% - 28px,1216px);margin:22px auto;padding:24px 26px;background:var(--panel)}
nav{display:flex;gap:20px;align-items:center;position:sticky;top:0;z-index:4;margin:0 auto;
border-bottom:1px solid var(--rule);background:#111111f5;padding:13px 17px;flex-wrap:wrap}
a,summary,button{color:var(--gold);text-underline-offset:4px;cursor:pointer}
nav a{text-decoration:none}
button{border:1px solid #90774d;padding:8px 15px;background:transparent;font:inherit}
button:first-of-type{margin-left:auto}
a:hover,button:hover,summary:hover{color:white}
a:focus-visible,button:focus-visible,summary:focus-visible{outline:2px solid #eab460;outline-offset:2px}
h1,h2,p,pre{margin:0}h1,h2{font:normal 31px/1.3 var(--serif)}h2{font-size:20px}
header{display:flex;justify-content:space-between;align-items:end;border-bottom:1px solid var(--rule);padding-bottom:15px}
small,.heads,.label{font-size:12px;letter-spacing:.15em;text-transform:uppercase;font-weight:600}
small{color:var(--gold)}.info{text-align:right;color:var(--quiet);font-size:14px}
.trio,.grid,.proof{display:grid;gap:12px;grid-template-columns:repeat(3,minmax(0,1fr))}
.trio{text-align:center}.trio.heads{padding:11px 0;color:var(--quiet)}
.label,.new .name{color:var(--gold)}
.sample{text-decoration:none;display:flex;flex-direction:column;align-items:center;justify-content:end;color:#e0dace}
.scene .sample{flex-direction:column-reverse}
.pane{display:grid;place-items:center;align-self:stretch;background:#141414}
.pane img,.proof img,.mask img{display:block;max-width:100%;height:auto}
.sample:hover .pane{outline:1px solid #dcbd87}
.name{font-size:15px;padding:7px 0}
.scene .name{font:normal 18px/1.5 var(--serif);padding:0 0 8px}
.new .pane{background:#241f1a}
.stamp .sample{display:flex;flex-direction:row;align-items:center;justify-content:start;gap:14px;
border-bottom:1px solid #443c32;padding:9px 0 11px;text-align:left}
.stamp .pane{background:#e0cfaf;width:74px;flex:none;align-self:center}
.location+.location{margin-top:15px}
.location:last-child .stamp .sample{padding-bottom:0;border:0}
.grid,.proof{grid-template-columns:repeat(2,minmax(0,1fr));gap:16px 26px}
.grid section,.wide{padding-top:18px}
.grid section:nth-child(n+3),.wide{border-top:1px solid var(--rule)}
.card .pane{padding:0;background:transparent}
.card .sample{justify-content:start}.card .name{font-size:15px}
.mask>div{display:flex;gap:26px;align-items:center;padding-top:12px}
.mask img{width:198px}.mask p{width:49%;color:var(--quiet);font-size:15px}
.mask b{display:block;color:var(--gold);margin-bottom:8px}
.wide{margin-top:14px}.face .pane{min-height:164px}
p{margin:15px 0;color:var(--quiet)}
details{border-top:1px solid var(--rule);padding:10px 0}
summary{padding:6px;font-size:17px}
pre{font:14px/1.6 "Noto Sans Mono",monospace;overflow-wrap:anywhere;white-space:pre-wrap;padding:14px;background:#131313}
.proof{margin:15px 0 30px}
.proof a{display:flex;flex-direction:column;gap:12px;align-items:center;justify-content:center;
padding:12px;background:#141414;text-decoration:none;max-width:100%}
.proof.single{grid-template-columns:100%}
#campaign h2{padding-top:15px}
#notes{overflow-wrap:anywhere}
.zoom .card img{width:120px}.zoom .stamp .pane{width:min(148px,48%)}
.zoom .stamp img{width:100%}.zoom .face img{width:100%}.zoom .face .new img{width:68%}
.zoom .face .pane{min-height:255px}.old .new .name,.old .label{color:#afcedc}
@media(max-width:960px){
article{padding:17px}.grid,.proof{grid-template-columns:100%}.grid section+section{border-top:1px solid var(--rule)}
.legend{display:none}.info{font-size:12px}nav{gap:10px;font-size:13px}
.scene .name{font-size:15px}.stamp .sample{gap:7px}.stamp .name{font-size:13px}}
@media(max-width:700px){
article,nav{width:100%}article{padding:12px 8px}.info{display:none}nav{position:static;padding:10px}h1{font-size:25px}
.trio{gap:7px}.trio.heads span{font-size:10px}.scene .name,.name,.card .name{font:12px/1.4 "Noto Sans",sans-serif}
.scene .sample{justify-content:end}.stamp .sample{flex-direction:column;text-align:center;justify-content:start}
.stamp .name{padding:0}.frame{padding:4px}.mask>div{gap:10px}.mask a{width:48%}
.stamp .pane{max-width:100%}.face .pane,.zoom .face .pane{min-height:135px}
button:first-of-type{margin-left:0}.zoom .stamp .pane{width:100%}}
@media print{nav{display:none}article{width:100%;page-break-after:always}body{print-color-adjust:exact}}
"""

SCRIPT = """
const old = document.getElementById('old'), magnify = document.getElementById('magnify')
old.onclick = () => {
 const show = document.body.classList.toggle('old')
 old.setAttribute('aria-pressed', String(show))
 old.textContent = show ? 'Restore pilot' : 'Compare r2.7'
 document.querySelectorAll('.label').forEach(el => el.textContent=show?'r2.7':'Pilot')
 document.querySelectorAll('img[data-new]').forEach(img => {
   const link = img.closest('a')
   if(!link.dataset.master){ link.dataset.master=link.getAttribute('href');link.dataset.note=link.title }
   img.src = show ? img.dataset.original : img.dataset.new
   link.href = show ? img.dataset.original : link.dataset.master
   link.title = show ? 'r2.7 export' : link.dataset.note
 })
}
magnify.onclick = () => {
 const large = document.body.classList.toggle('zoom')
 magnify.setAttribute('aria-pressed',String(large))
 magnify.textContent = large?'Actual size':'Enlarge small art'
}
"""


def main():
    book = load()
    html = (
        f'<!doctype html><html lang="en-GB"><meta charset="utf-8"><meta name="viewport" '
        f'content="width=device-width, initial-scale=1"><title>Unusual Locations Uncapped · Art pilot</title>'
        f'<style>{STYLE}</style><body><nav><a href="#locations">Locations</a>'
        '<a href="#units">Cards &amp; portrait</a><a href="#campaign">In game</a>'
        '<a href="#notes">Reference files</a><button id="old" aria-pressed="false">Compare r2.7</button>'
        '<button id="magnify" aria-pressed="false">Enlarge small art</button></nav>'
        f"{spreads(book)}{captured()}{notes(book)}<script>{SCRIPT}</script></body></html>"
    )
    (LOCAL / "review.html").write_text(html)
    print("Wrote local comparisons for", len(book), "designs")


if __name__ == "__main__":
    main()
