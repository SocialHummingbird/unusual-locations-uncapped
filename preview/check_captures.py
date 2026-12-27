"""Check in-game frame crops against every candidate at each scale.

Run after capture at 2560 by 1440. Requires Pillow and NumPy.
The campaign UI scales the 74px icon to a different size at each setting.
Use the middle of the picture, excluding its frame and the parchment edge.
"""

from pathlib import Path

import numpy as np
from locations import LOCATIONS
from PIL import Image

repo = Path(__file__).resolve().parents[1]
root = repo / "preview/evidence/art-overhaul"


def openrgb(path):
    with Image.open(path) as im:
        return np.asarray(im.convert("RGB"))


def alpha(site):
    with Image.open(
        repo / site.art_folder / "ui/buildings/icons" / (site.icon + ".png")
    ) as im:
        return np.asarray(im)[:, :, 3]


def check(scale, part):
    y, x = (
        np.mgrid[0.0625:0.9375:47j, 0.0625:0.9375:91j]
        if part == "events"
        else np.mgrid[0.12:0.88:50j, 0.12:0.88:50j]
    )

    def sample(a):
        return a[np.int32(y * len(a)), np.int32(x * a.shape[1])]

    def norms(a):
        a = np.array(a).astype(float).reshape(len(a), -1)
        a -= a.mean(axis=1)[:, None]
        return a / np.sqrt((a * a).sum(axis=1))[:, None]

    reference = []
    observed = []
    stems = []
    for i, s in enumerate(LOCATIONS, 1):
        stem = f"{i:02}-{s.key}"
        p = root / str(scale) / part / (stem + ".png")
        assert p.is_file(), p
        stems.append(stem)
        b = openrgb(p)
        if part == "events":
            reference.append(
                sample(
                    openrgb(
                        repo / s.art_folder / "ui/eventpics/all" / (s.icon + ".png")
                    )
                )
            )
            observed.append(sample(b))
        else:
            reference.append(sample(alpha(s)))
            x0, y0, dim = (
                (52, len(b) - 92, 83) if scale == 160 else (52.5, len(b) - 80, 75)
            )
            observed.append(
                255
                - b[np.int32(y0 + (y - 0.5) * dim), np.int32(x0 + (x - 0.5) * dim), 0]
            )
    correlations = norms(observed) @ norms(reference).T
    for i, row in enumerate(correlations):
        print(
            "PASS"
            if np.argmax(row) == i and row[i] > (0.68 if part == "events" else 0.52)
            else "CHECK",
            stems[i],
            f"{row[i]:.4f}",
            "closest",
            stems[np.argmax(row)],
            "second",
            f"{sorted(row)[-2]:.4f}",
        )
    print("Total", len(stems), "minimum", f"{min(correlations.diagonal()):.4f}")

    assert len(stems) == 70
    assert (correlations.argmax(axis=1) == np.arange(len(stems))).all()
    assert min(correlations.diagonal()) > (0.68 if part == "events" else 0.52)


if __name__ == "__main__":
    for scale in (140, 160):
        for part in ("png", "events"):
            print(scale, part)
            check(scale, part)
