"""Build the offline Bell Tower review with The Bellringers after location 23."""

from wardancers_gallery import build, gallery

if __name__ == "__main__":
    build(gallery.DEST / "location-review/23-bellringers-gallery",
          caskguard=True, cairn=True, bellringers=True)
