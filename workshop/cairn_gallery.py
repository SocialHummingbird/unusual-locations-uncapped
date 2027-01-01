"""Offline gallery for the cairn review, including the Caskguard and Wardancers."""

from wardancers_gallery import build, gallery

if __name__ == "__main__":
    build(gallery.DEST / "location-review/22-cairn-gallery", caskguard=True, cairn=True)
