"""Offline gallery for the Caskguard review. Leaves both earlier galleries intact."""

from wardancers_gallery import build, gallery

FOLDER = gallery.DEST / "location-review/21-caskguard-gallery"


if __name__ == "__main__":
    build(FOLDER, caskguard=True)
