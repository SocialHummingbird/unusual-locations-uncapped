"""Rebuild the local review without touching the released gallery, zip or description."""

import shutil

import full_gallery as gallery

FOLDER = gallery.DEST / "location-review/11-locksmith-gallery"
ORIGIN = gallery.ORIGIN
UPDATES = gallery.REVISIONS


def build():
    (FOLDER / "gallery").mkdir(parents=True, exist_ok=True)
    pages = list(gallery.sequence(ORIGIN))
    paths = [p for p, _ in pages]
    assert len(set(paths)) == len(paths) == 77 and paths[0] == gallery.ICON
    for i in ORIGIN:
        assert paths[paths.index(f"gallery/site-{i:02}.png") + 1] == f"gallery/ulu-ror-{i:02}.png"
    for name in [*paths, "cover.png"]:
        dest = FOLDER / name
        if name in {f"gallery/site-{i:02}.png" for i in UPDATES}:
            number = int(dest.stem[-2:])
            gallery.compose(number, {}, dest, UPDATES)
            gallery.check_pair(number, {}, dest, UPDATES)
        else:
            source = gallery.PITS / dest.name if name == "gallery/ulu-ror-11.png" else gallery.GALLERY / name
            shutil.copyfile(source, dest)
            assert source.read_bytes() == dest.read_bytes()
    copy = (gallery.GALLERY / gallery.OFFLINE).read_bytes()
    assert b"the six Regiments" in copy
    (FOLDER / gallery.OFFLINE).write_bytes(copy)
    page = gallery.html(copy, folder=FOLDER, origin=ORIGIN, revisions=UPDATES, edition="Local preview")
    assert page.count('aria-label="View image ') == len(paths)
    assert all(page.count(f'href="{path}" aria-current') == 1 for path in paths)
    assert page.index('href="gallery/site-11.png"') < page.index('href="gallery/ulu-ror-11.png"')
    (FOLDER / "preview.html").write_text(page)
    print("PASS  Launcher first, 70 locations and six battle cards in order.")
    print(FOLDER / "preview.html", "#slide-", paths.index("gallery/site-11.png") + 1, sep="")


if __name__ == "__main__":
    build()
