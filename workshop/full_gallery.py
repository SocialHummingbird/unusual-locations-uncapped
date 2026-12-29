"""Build and check the 76-slide Workshop gallery from the in-game artwork review."""

import json
import re
import shutil
import subprocess
from argparse import ArgumentParser
from html import escape
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile, ZipInfo

from check_gallery import contains, digest
from PIL import Image

from preview import ARCHIVE as ARCHIVE_NAME
from preview import CHARACTERS, HERE, ICON, LOCATIONS, OFFLINE, REGIMENTS, RELEASE, description, extras

ROOT = HERE.parent
EVIDENCE = ROOT / "preview/evidence/full-art"
LIVE = EVIDENCE / "160"
DEST = ROOT / "dist-preview"
GALLERY = HERE / RELEASE
ARCHIVE = DEST / ARCHIVE_NAME
ORIGIN = {9: "Keepers of the Pyre", **REGIMENTS}
BG = "#0a1015"
ARMY = LIVE / "cards/68-embedded.png"
# The three defenders also appeared together in the battle test army.
# Pair their cards with the actual garrison. The Goat has a separate portrait.
CROPS = {
    58: ((ARMY, 777, 1177, 78, 173), (LIVE / "garrison/58-village.png", 14, 58, 215, 137)),
    60: (
        (ARMY, 699, 1177, 78, 173),
        (LIVE / "garrison/60-village.png", 14, 58, 215, 137),
        (ARMY, 854, 1177, 78, 173),
    ),
    68: ((ARMY, 0, 1100, 296, 340), (ARMY, 621, 1177, 79, 173)),
}


def sequence():
    yield ICON, "Launcher emblem"
    for number, site in enumerate(LOCATIONS, 1):
        assert site.id % 100 == number
        label = site.name + " · Discovery and building tooltip"
        if number in CHARACTERS:
            label += " · " + CHARACTERS[number]
        yield f"gallery/site-{number:02}.png", label
        if number in ORIGIN:
            yield f"gallery/ulu-ror-{number:02}.png", ORIGIN[number] + " · " + site.name


def run(*args):
    subprocess.run(
        [
            "magick",
            "-background",
            BG,
            "-gravity",
            "center",
            *args[:-1],
            "-strip",
            "-define",
            "png:exclude-chunks=date,time",
            args[-1],
        ],
        check=True,
    )


def characters(number, path):
    parts = []
    for src, x, y, w, h in CROPS[number]:
        parts.extend(["(", src, "-gravity", "northwest", "-crop", f"{w}x{h}+{x}+{y}", "+repage", ")"])
    run(*parts, "-gravity", "center", "-bordercolor", BG, "-border", "5x0", "+append", path)
    with Image.open(path) as pair:
        left = 5
        for origin, x, y, w, h in CROPS[number]:
            with Image.open(origin) as src:
                top = (pair.height - h) // 2
                assert (
                    pair.crop((left, top, left + w, top + h)).convert("RGB").tobytes()
                    == src.crop((x, y, x + w, y + h)).convert("RGB").tobytes()
                )
            left += w + 10


def sources(number, panels=None):
    filename = f"{number:02}-{LOCATIONS[number - 1].key}.png"
    left = [LIVE / "events" / filename]
    if panels and number in panels:
        left.append(panels[number])
    return left, LIVE / "png" / filename


def compose(number, panels, out):
    left, right = sources(number, panels)
    run(
        "(",
        *left,
        "-bordercolor",
        BG,
        "-border",
        "6x6",
        "-append",
        ")",
        right,
        "+append",
        "-bordercolor",
        BG,
        "-border",
        "6x6",
        out,
    )


def check_pair(number, panels, src):
    left, right = sources(number, panels)
    sizes = []
    for path in left:
        with Image.open(path) as panel:
            sizes.append(panel.size)
    width = max(w for w, h in sizes) + 12
    height = sum(h + 12 for w, h in sizes)
    with Image.open(src) as raw, Image.open(right) as tooltip:
        frame = raw.convert("RGB")
        assert frame.size == (width + tooltip.width + 12, max(tooltip.height, height) + 12)
        contains(frame, right, 6 + width, (frame.height - tooltip.height) // 2)
        y = (frame.height - height) // 2
        for path, (w, h) in zip(left, sizes, strict=True):
            contains(frame, path, 6 + (width - w) // 2, y + 6)
            y += h + 12


def enlarged_region(path):
    """Display part of the same photograph at reading size on narrow screens."""
    with Image.open(path) as slide:
        if path.name == ICON:
            return ""
        if path.name.startswith("ulu-ror"):
            # Bounds include the stat panel and overflow row of abilities.
            x, y, width, height = 0, 293, 401, 805
        else:
            number = int(path.stem[-2:])
            with Image.open(sources(number)[1]) as tip:
                width, height = tip.size
            x, y = slide.width - width - 6, (slide.height - height) // 2
        return f"{x},{y},{width},{height},{slide.width}"


def html(approved):
    entries = list(sequence())
    thumbs = []
    for i, (path, label) in enumerate(entries):
        region = enlarged_region(GALLERY / path)
        thumbs.append(
            f'<a href="{path}" aria-current="{str(i == 0).lower()}" data-region="{region}" '
            f'aria-label="View image {i + 1} of {len(entries)}">'
            f'<img src="{path}" alt="{escape(label)}"></a>'
        )
    template = (HERE / "preview.template.html").read_text()
    for name, value in {
        "RELEASE": RELEASE,
        "MAIN": ICON,
        "COUNT": str(len(entries)),
        "CAPTION": "Launcher emblem",
        "THUMBS": "\n".join(thumbs),
        "DESCRIPTION": "\n".join(description(approved.decode())),
    }.items():
        template = template.replace(f"@{name}@", value)
    assert not re.search(r"@[A-Z]+@|\[/?(?:url|img|b|h2)\]", template)
    template = template.replace("../" + OFFLINE, OFFLINE)
    template = template.replace(
        "</style>",
        """
.controls {flex-wrap:wrap}
#detail {cursor:pointer;font-size:.88rem;padding:3px 10px}
#view {position:relative;overflow:hidden;max-width:100%;margin:0 auto 18px}
#view img {display:block;position:absolute;max-width:none}
@media (max-width:900px) {#main-photo {height:min(68vw,65vh)}}
@media (max-width:520px) {
  #detail {order:3;width:100%}
  #main-photo {height:auto;max-height:72vh}
}
</style>""",
    )
    template = template.replace(
        '<a id="original"',
        '<button id="detail" type="button" hidden aria-expanded="false" '
        'aria-controls="view">Read tooltip</button>\n    <a id="original"',
    )
    template = template.replace(
        '<div id="thumbs">',
        """<div id="view" hidden><img alt=""></div>
  <div id="thumbs">""",
    )
    template = template.replace(
        "  photo.src=active.href;",
        """  photo.src=active.href;
  updateDetail(active);""",
    )
    return template.replace(
        "</script>",
        r"""
const detail=document.getElementById('detail'),view=document.getElementById('view');
function updateDetail(active){
  const box=active.dataset.region;
  detail.hidden=!box;
  view.hidden=!box||detail.getAttribute('aria-expanded')!=='true';
  detail.textContent=view.hidden?(active.href.includes('ulu-ror')?'Read unit stats':'Read tooltip'):'Hide detail';
  if(view.hidden)return;
  const [x,y,w,h,full]=box.split(',').map(Number);
  const img=view.firstElementChild;
  view.style.width=w+'px';
  view.style.aspectRatio=w+'/'+h;
  img.style.width=100*full/w+'%';
  img.style.left=-100*x/w+'%';
  img.style.top=-100*y/h+'%';
  img.alt='Detail · '+active.firstElementChild.alt;
  img.src=active.href;
}
detail.onclick=()=>{
  detail.setAttribute('aria-expanded',String(view.hidden));
  updateDetail(thumbs[current]);
  if(!view.hidden)detail.scrollIntoView({block:'start'});
};
function direct(){
  const target=location.hash.match(/^#slide-(\d+)$/);
  if(target&&+target[1]>=1&&+target[1]<=thumbs.length)show(+target[1]-1);
}
addEventListener('hashchange',direct);
direct();
</script>""",
    )


def output_files():
    return ["preview.html", OFFLINE, "cover.png", *(p for p, _ in sequence())]


def build(release, panels):
    (GALLERY / "gallery").mkdir(exist_ok=True, parents=True)
    shutil.copyfile(HERE / release["cover"], GALLERY / "cover.png")
    shutil.copyfile(HERE / ICON, GALLERY / ICON)
    shutil.copyfile(HERE / OFFLINE, GALLERY / OFFLINE)
    for number in range(1, 71):
        compose(number, panels, GALLERY / f"gallery/site-{number:02}.png")
        if number in ORIGIN:
            filename = f"ulu-ror-{number:02}.png"
            shutil.copyfile(LIVE / "battles" / filename, GALLERY / "gallery" / filename)
    (GALLERY / "preview.html").write_text(html((HERE / OFFLINE).read_bytes()))
    extras(DEST, GALLERY, [p for p, _ in sequence()], ORIGIN, LIVE)
    with ZipFile(ARCHIVE, "w") as z:
        for path in output_files():
            z.writestr(ZipInfo(path), (GALLERY / path).read_bytes())


def check(release, panels):
    order = [p for p, _ in sequence()]
    assert len(set(order)) == len(order) == 76 and order[0] == ICON
    assert [i + 1 for i, path in enumerate(order) if "/ulu-ror" in path] == [11, 36, 38, 68, 74]
    assert set((GALLERY / "gallery").iterdir()) == {GALLERY / p for p in order[1:]}
    with ZipFile(ARCHIVE) as z:
        assert z.namelist() == output_files() and z.testzip() is None
        for path in z.namelist():
            assert z.read(path) == (GALLERY / path).read_bytes(), path
        assert len({digest(z.read(path)) for path in order}) == 76
        page = z.read("preview.html").decode()
        assert re.findall(r'<a href="(.*?)" aria-current=', page) == order
        assert page == html(z.read(OFFLINE)) and "art-plan" not in page and "baseline/" not in page
        assert z.read(OFFLINE) == (HERE / OFFLINE).read_bytes() == (HERE / release["description"]).read_bytes()
        assert "five Regiments of Renown" in page and "before loading it" in page
        assert ICON not in z.read(OFFLINE).decode() and b"[img]" not in z.read(OFFLINE)
        assert z.read(OFFLINE) == (HERE / "uncapped_unusual_locations_description.txt").read_bytes()
        for name, key in [(ICON, "thumbnail"), ("cover.png", "cover")]:
            assert digest(z.read(name)) == release[key + "_sha256"]
    index = json.loads((EVIDENCE / "evidence.json").read_text())
    assert digest((ROOT / "dist-preview" / release["pack"]).read_bytes()) == index["preview_sha256"]
    with ZipFile(DEST / "Unusual Locations Uncapped - RoR screenshots.zip") as shots:
        assert shots.namelist() == [f"ulu-ror-{n:02}.png" for n in ORIGIN]
        for member in shots.namelist():
            assert shots.read(member) == (LIVE / "battles" / member).read_bytes()
            display = GALLERY / "steam" / Path(member).with_suffix(".jpg")
            with Image.open(display) as frame:
                assert frame.size == (2560, 1440) and display.stat().st_size < 1_000_000
                frame.verify()
    if release["release"] == RELEASE:
        assert release["sha256"] == index["preview_sha256"]
        assert digest((HERE / OFFLINE).read_bytes()) == release["description_sha256"]
        assert digest((HERE / release["change_notes"]).read_bytes()) == release["change_notes_sha256"]
        for path, entry in zip(order, release["screenshots"], strict=True):
            original = GALLERY / path
            assert digest(original.read_bytes()) == entry["sha256"]
            assert digest((HERE / entry["path"]).read_bytes()) == entry["sha256"]
            uploaded = HERE / entry.get("uploaded_path", entry["path"])
            assert digest(uploaded.read_bytes()) == entry["uploaded_sha256"]
    files = index["staged"]["160"]["files"]
    for number in range(1, 71):
        left, tip = sources(number)
        for path in [*left, tip, *(v[0] for v in CROPS.get(number, ()))]:
            assert digest(path.read_bytes()) == files[str(path.relative_to(LIVE))]
        p = f"gallery/site-{number:02}.png"
        check_pair(number, panels, GALLERY / p)
        if number in ORIGIN:
            battle = order[order.index(p) + 1]
            assert battle == f"gallery/ulu-ror-{number:02}.png"
            original = LIVE / "battles" / Path(battle).name
            assert (GALLERY / battle).read_bytes() == original.read_bytes()
            assert digest(original.read_bytes()) == files[str(original.relative_to(LIVE))]
    print("PASS  76 slides. Launcher first, 70 pairs, three character panels and five full battle images.")
    print("PASS  Verified individual crops, slide order, approved prose, cover and archive.", ARCHIVE)


def run_gallery(rebuild=False):
    settings = json.loads((HERE / "uncapped_unusual_locations.json").read_text())
    with TemporaryDirectory() as temp:
        panels = {n: Path(temp) / f"characters-{n}.png" for n in CHARACTERS}
        for n, image in panels.items():
            characters(n, image)
        if rebuild:
            build(settings, panels)
        check(settings, panels)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument(
        "--build", action="store_true", help="Recreate the local slides and archive before checking"
    )
    args = parser.parse_args()
    run_gallery(args.build)
