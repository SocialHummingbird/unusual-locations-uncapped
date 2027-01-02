"""Build an offline review, leaving the published gallery and its archive alone."""

import shutil

import full_gallery as gallery

FOLDER = gallery.DEST / "location-review/20-wardancers-gallery"
ROOT = gallery.EVIDENCE.parent
CARDS = ROOT / "wardancers/160"
REGIMENT = "gallery/ulu-ror-20.png"
FORMS = {
    "clearing": ("The Departed Clearing", "departure", "clearing"),
    "last-dance": ("The Last Dance", "warning-chaos", "last-five"),
    "glade": ("The Glade of Remembrance", "last-step", "glade"),
}


def build(destination=FOLDER, *, caskguard=False, cairn=False, bellringers=False, wreck=False, edition="Local preview"):
    revisions = dict(gallery.REVISIONS)
    origin = dict(gallery.ORIGIN)
    regiments = {
        REGIMENT: CARDS / "ulu-ror-20.png",
        "gallery/ulu-ror-11.png": gallery.PITS / "ulu-ror-11.png",
    }
    total = 71 if wreck else 70
    if wreck:
        assert bellringers
        # Use the discovery and tooltip from the same town and UI scale.
        for n, folder, discovery, tip in (
            (24, "menagerie/160", "discovery", "zoo"),
            (25, "loft/160", "discovery", "loft"),
            (26, "kitchen/160", "discovery", "kitchen"),
            (27, "toll/160", "discovery", "arrears"),
            (28, "plaque/160", "discovery", "plaque"),
            (29, "guardians/160", "discovery", "guardians"),
            (30, "brood/140", "mine-discovery", "mine"),
            (31, "bell/160", "discovery13", "start13"),
            (32, "prophet/160", "discovery", "prophet"),
        ):
            source = ROOT / folder
            revisions[n] = source / (discovery + ".png"), source / (tip + ".png")
        ship = ROOT / "wreck/160"
        revisions[71] = ship / "discovery.png", ship / "wreck.png"
    if bellringers:
        assert cairn
        field = ROOT / "bellringers/160"
        revisions[23] = field / "discovery.png", field / "gyro.png"
        origin[23] = "The Bellringers"
        regiments["gallery/ulu-ror-23.png"] = field / "ulu-ror-23.png"
    if cairn:
        assert caskguard
        site = ROOT / "cairn/160"
        revisions[22] = site / "discovery.png", site / "cairn.png"
    if caskguard:
        assert destination != FOLDER
        inn = ROOT / "caskguard/160"
        revisions[21] = inn / "discovery.png", inn / "cask.png"
        origin[21] = "The Caskguard"
        regiments["gallery/ulu-ror-21.png"] = inn / "ulu-ror-21.png"
    for number, (folder, tip) in enumerate(
        [
            ("caverns", "caps"),
            ("roost", "zero"),
            ("garden", "garden"),
            ("sotek", "sotek"),
            ("engineers", "workshop"),
            ("akshina", "akshina"),
            ("manann", "manann"),
            ("dragon", "dragon"),
            ("wardancers", "dancers"),
        ],
        12,
    ):
        source = ROOT / folder / "160"
        revisions[number] = source / "discovery.png", source / (tip + ".png")
    pages = []
    for path, title in gallery.sequence(origin, limit=total):
        pages.append((path, title))
        if path == "gallery/site-20.png":
            for stem, (name, event, building) in FORMS.items():
                revisions[stem] = CARDS / (event + ".png"), CARDS / (building + ".png")
                pages.append((f"gallery/{stem}.png", name))
            pages.append((REGIMENT, "Loec’s Last Masque · The Glade of Remembrance"))

    paths = [p for p, _ in pages]
    assert len(set(paths)) == len(paths) == total + 11 + int(caskguard) + int(bellringers)
    assert paths[0] == gallery.ICON
    if wreck:
        assert paths[-1] == "gallery/site-71.png"
    assert paths[paths.index("gallery/glade.png") + 1] == REGIMENT
    for number in origin:
        assert paths[paths.index(f"gallery/site-{number:02}.png") + 1] == f"gallery/ulu-ror-{number:02}.png"
    (destination / "gallery").mkdir(parents=True, exist_ok=True)
    updates = {f"site-{k:02}" if isinstance(k, int) else k: k for k in revisions}
    for name in [*paths, "cover.png"]:
        dest = destination / name
        if dest.stem in updates:
            number = updates[dest.stem]
            gallery.compose(number, {}, dest, revisions)
            gallery.check_pair(number, {}, dest, revisions)
        else:
            source = regiments.get(name, gallery.GALLERY / name)
            shutil.copyfile(source, dest)
            assert source.read_bytes() == dest.read_bytes()
    count = "nine" if bellringers else "eight" if caskguard else "seven"
    if wreck:
        copy = (gallery.HERE / gallery.OFFLINE).read_bytes()
        assert b"71 new Unusual Locations" in copy and b"the nine Regiments" in copy
    else:
        copy = (gallery.GALLERY / gallery.OFFLINE).read_bytes()
        assert copy.count(b"the six Regiments") == 1
        copy = copy.replace(b"the six Regiments", f"the {count} Regiments".encode())
    (destination / gallery.OFFLINE).write_bytes(copy)
    page = gallery.html(copy, folder=destination, revisions=revisions, entries=pages, edition=edition)
    assert page.count('aria-label="View image ') == len(paths)
    assert all(page.count(f'href="{path}" aria-current') == 1 for path in paths)
    (destination / "preview.html").write_text(page)
    print(f"PASS  Launcher first, {total} locations, three further buildings and {count} battle cards.")
    site = 71 if wreck else 23 if bellringers else 22 if cairn else 21 if caskguard else 20
    print(destination / "preview.html", "#slide-", paths.index(f"gallery/site-{site}.png") + 1, sep="")
    return paths


if __name__ == "__main__":
    build()
