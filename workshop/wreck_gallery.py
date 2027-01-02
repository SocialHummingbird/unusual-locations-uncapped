"""Build the Wreck review or verify the r2.12 release against the campaign captures."""

import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile, ZipInfo

from PIL import Image

from preview import ARCHIVE, RELEASE, extras
from wardancers_gallery import build, gallery

FOLDER = gallery.HERE / RELEASE
REGIMENTS = (9, 11, 20, 21, 23, 33, 34, 63, 68)
SHOTS = "Unusual Locations Uncapped - RoR screenshots.zip"


def render(folder, edition):
    return build(folder, caskguard=True, cairn=True, bellringers=True, wreck=True, edition=edition)


def release_gallery(rebuild=False):
    archive = gallery.DEST / ARCHIVE
    with TemporaryDirectory() as temp:
        source = FOLDER if rebuild else Path(temp)
        slides = render(source, RELEASE)
        members = ["preview.html", gallery.OFFLINE, "cover.png", *slides]
        cards = [Path(name).name for name in slides if "/ulu-ror-" in name]
        assert cards == [f"ulu-ror-{n:02}.png" for n in REGIMENTS]
        if rebuild:
            extras(gallery.DEST, FOLDER, slides, REGIMENTS, None)
            with ZipFile(archive, "w") as z:
                for path in members:
                    z.writestr(ZipInfo(path), (FOLDER / path).read_bytes())
        assert set((FOLDER / "gallery").iterdir()) == {FOLDER / p for p in slides[1:]}
        with ZipFile(archive) as z, ZipFile(gallery.DEST / SHOTS) as battles:
            assert z.namelist() == members and z.testzip() is None
            assert battles.namelist() == cards and battles.testzip() is None
            for path in members:
                assert (source / path).read_bytes() == z.read(path) == (FOLDER / path).read_bytes(), path
            for card in cards:
                assert battles.read(card) == z.read("gallery/" + card)
            assert len({gallery.digest(z.read(p)) for p in slides}) == 84
            assert gallery.ICON not in z.read(gallery.OFFLINE).decode()
            assert b"[img]" not in z.read(gallery.OFFLINE)
            assert b"[i]" not in z.read("preview.html")
    release = json.loads((gallery.HERE / "uncapped_unusual_locations.json").read_text())
    assert gallery.digest((FOLDER / "cover.png").read_bytes()) == release["cover_sha256"]
    assert gallery.digest((FOLDER / gallery.ICON).read_bytes()) == release["thumbnail_sha256"]
    for path in slides:
        original = FOLDER / path
        upload = original
        if original.stat().st_size >= 1_000_000:
            upload = FOLDER / "steam" / (original.stem + ".jpg")
        assert upload.stat().st_size < 1_000_000
        with Image.open(upload) as image, Image.open(original) as source_image:
            assert image.size == source_image.size
            if original.name in cards:
                assert image.size == (2560, 1440)
            image.verify()
    if release["release"] == RELEASE:
        for path, record in zip(slides, release["screenshots"], strict=True):
            assert (FOLDER / path).read_bytes() == (gallery.HERE / record["path"]).read_bytes()
            for key in ("path", "uploaded_path"):
                image = gallery.HERE / record.get(key, record["path"])
                field = "uploaded_sha256" if key == "uploaded_path" else "sha256"
                assert gallery.digest(image.read_bytes()) == record[field]
        for key in ("description", "offline_description", "change_notes"):
            assert gallery.digest((gallery.HERE / release[key]).read_bytes()) == release[key + "_sha256"]
        # The working preview can move on while this gallery stays published.
        archive_pack = gallery.DEST / RELEASE / release["pack"]
        assert gallery.digest(archive_pack.read_bytes()) == release["sha256"]
    print("PASS  r2.12 archives, full-resolution battle cards, cover, launcher and Workshop sizes.")


if __name__ == "__main__":
    render(gallery.DEST / "location-review/71-wreck-gallery", "Local preview")
