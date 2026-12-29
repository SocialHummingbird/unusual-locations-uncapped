"""Verify pilot UI capture identities at both scales, including masks and battle cards."""

from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory

from pilot import FROZEN, PILOT, WORKS, SITES, read_json, require, digest, unpack
from pilot_review import PROOF
from check_captures import openrgb, check
import numpy as np


def normalise(values):
    a = np.array(values, dtype=float).reshape(len(values), -1)
    a -= a.mean(axis=1)[:, None]
    return a / np.maximum(np.sqrt((a * a).sum(axis=1))[:, None], 1e-8)


def find(refs, src, name, cx, cy, width, height):
    # Use interior pixels clear of chevrons, badges, rank numbers and the frame.
    # Accommodate the different crops used by the campaign and battle panels.
    y, x = np.mgrid[-0.28:0.25:16j, -0.3:0.32:12j]
    ref = normalise(
        [
            a[((y + 0.5) * len(a)).astype(int), ((x + 0.5) * a.shape[1]).astype(int)]
            for a in refs.values()
        ]
    )
    grid = np.mgrid[-4:5:2, -8:9:2, 0.88:1.11:0.04].reshape(3, -1)
    dx, dy, scale = grid[:, :, None, None]
    frame = openrgb(PROOF / src)
    samples = frame[
        (cy + dy + height * scale * y).astype(int), (cx + dx + width * scale * x).astype(int)
    ]
    scores = (normalise(samples) @ ref.T).max(axis=0)
    i = list(refs).index(name)
    print(
        src,
        name,
        round(float(scores[i]), 3),
        "runner-up",
        round(float(np.delete(scores, i).max()), 3),
        "closest",
        list(refs)[scores.argmax()],
    )
    require(scores.argmax() == i and scores[i] > 0.55, f"{src} · {name}")


def verify():
    ledger = read_json(PILOT / "exports.json")
    # Compare the releases that produced the pictures, including on a fresh checkout.
    path = FROZEN.parent.parent / "r2.8" / FROZEN.name
    require(digest(path) == ledger["pack_sha256"], "Pilot pack changed")
    require(digest(FROZEN) == ledger["baseline_sha256"], "Pre-pilot pack changed")
    payload = unpack(path)
    previous = unpack(FROZEN)
    with TemporaryDirectory() as folder:
        pilot = Path(folder)
        for row in ledger["exports"]:
            require(row["path"] in WORKS, row["attempt"])
            output = pilot / row["path"]
            output.parent.mkdir(parents=True, exist_ok=True)
            output.write_bytes(payload[row["path"]])
            require(digest(output) == row["sha256"], row["attempt"])
            for shot in row["evidence"]:
                require((PROOF / shot).is_file(), shot)
        for scale in (140, 160):
            for part in ("events", "png"):
                print(scale, part)
                check(scale, part, evidence=PROOF, pilot=pilot, sites=SITES)
    # Coordinates use each saved screenshot's frame, in pixels.
    book = read_json(PILOT / "requests.json")["attempts"]
    for dim in [60, 128]:
        targets = [r for r in book if r["selected"] and WORKS[r["output"]].width == dim]
        refs = {r["key"]: openrgb(BytesIO(payload[r["output"]])) for r in targets}
        refs.update({"old-" + r["key"]: openrgb(BytesIO(previous[r["output"]])) for r in targets})
        if dim == 128:
            find(refs, "cards/portrait-140.png", "portrait", 133, 151, 205, 205)
            find(refs, "cards/portrait-160.png", "portrait", 147, 169, 224, 224)
            find(refs, "battles/goat.png", "portrait", 155, 1276, 224, 224)
            continue
        for s, gr, ro, rw, rc in [
            (
                140,
                (16, 43, 27, 24, 52),
                (161, 161, 233, 936, 66, 143),
                (59, 160),
                (77, 212, 95, 70, 152),
            ),
            (
                160,
                (18, 48, 29, 26, 57),
                (194, 182, 271, 1047, 72, 157),
                (80, 178),
                (119, 239, 104, 78, 168),
            ),
        ]:
            for j, k in enumerate(("luna", "judy")):
                find(refs, f"{s}/garrison/60-inn.png", k, gr[0] + gr[2] * j, gr[1], *gr[3:])
            for j, k in enumerate(("witness", "tram")):
                find(refs, f"cards/recruitment-{s}.png", k, rc[0] + rc[2] * j, rc[1], *rc[3:])
            for j, k in enumerate(("goat", "witness", "tram")):
                find(refs, f"cards/roster-{s}.png", k, ro[(0, 2, 3)[j]], ro[1], *ro[4:])
            find(refs, f"cards/goat-{s}.png", "goat", *rw, *ro[4:])
        find(refs, "cards/upgrade-140.png", "goat", 59, 160, 66, 143)
        for n, k, cx in [
            ("ulu-ror-34", "tram", 1704),
            ("ulu-ror-68", "witness", 928),
            ("goat", "goat", 851),
        ]:
            find(refs, f"battles/{n}.png", k, cx, 1259, 72, 157)


if __name__ == "__main__":
    verify()
