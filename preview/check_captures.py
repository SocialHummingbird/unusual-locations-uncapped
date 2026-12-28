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


def alpha(path):
    with Image.open(path) as im:
        return np.asarray(im)[:, :, 3]


def slot(frame, scale):
    # The tooltip crop can move a few pixels. Locate the cyan selection border
    # independently of the artwork, so the same check works on both captures.
    corner = frame[-155:, :108]
    border = (corner[:, :, 0] < 110) & (corner[:, :, 1] > 205) & (corner[:, :, 2] > 205)
    x = np.flatnonzero(border.sum(axis=0) > 60)
    y = np.flatnonzero(border.sum(axis=1) > 60)
    edge = {140: 91, 160: 99}[scale]
    assert len(x) == len(y) == 2
    assert all(abs(axis[1] - axis[0] - edge) <= 1 for axis in (x, y))
    return x.mean(), len(frame) - len(corner) + y.mean(), {140: 75, 160: 83}[scale]


def check(scale, part, *, evidence=root, pilot=None, sites=()):
    """With a pilot, compare its captures against both the review and release artwork."""
    assert bool(pilot) == bool(sites)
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
    targets = []
    directory = "ui/eventpics/all" if part == "events" else "ui/buildings/icons"
    for i, s in enumerate(LOCATIONS, 1):
        stem = f"{i:02}-{s.key}"
        stems.append(stem)
        path = Path(directory) / (s.icon + ".png")
        # Only replaced r2.7 images have a separate archive copy.
        archived = root / "released" / Path(s.art_folder).name / path
        baseline = archived if archived.is_file() else repo / s.art_folder / path
        reference.append(sample((openrgb if part == "events" else alpha)(baseline)))
        if pilot:
            if i not in sites:
                continue
            stems.append(stem + "-pilot")
            reference.append(sample((openrgb if part == "events" else alpha)(pilot / path)))
        targets.append(len(reference) - 1)
        p = evidence / str(scale) / part / (stem + ".png")
        assert p.is_file(), p
        b = openrgb(p)
        if part == "events":
            observed.append(sample(b))
        else:
            x0, y0, dim = slot(b, scale)
            observed.append(
                255
                - b[np.int32(y0 + (y - 0.5) * dim), np.int32(x0 + (x - 0.5) * dim), 0]
            )
    correlations = norms(observed) @ norms(reference).T
    for i, row in zip(targets, correlations, strict=True):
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
    minimum = min(correlations[np.arange(len(targets)), targets])
    print("Total", len(targets), "candidates", len(stems), "minimum", f"{minimum:.4f}")

    assert len(stems) == 70 + len(sites)
    assert (correlations.argmax(axis=1) == targets).all()
    assert minimum > (0.68 if part == "events" else 0.52)


if __name__ == "__main__":
    for scale in (140, 160):
        for part in ("png", "events"):
            print(scale, part)
            check(scale, part)
