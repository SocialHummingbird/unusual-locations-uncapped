"""Equipment for the Keepers. Rigged metalwork, hardwood stakes and a live flame.

Only the motion lookup (names of game clips and their playback settings) is
resolved at build time. No CA animation, skeleton, FX or geometry is packed.
The new lookup has its own key so that the normal Free Company are untouched.
"""
from compression import zstd
from functools import lru_cache
from mmap import ACCESS_READ, mmap
from struct import pack, unpack_from

from goat_mesh import Mesh, ROOT

ANIMATION = "ulu_hu1_pyre"
SOURCE = "hu1_empire_sword_and_pistol"
BINS = "animations/database/battle/bin/"
PERSIST = "animations/battle/persistent/"
EVENTS = PERSIST + ANIMATION + "_alive.anm.meta"
BADGES = ROOT + "pyre_kit"


def word(path):
    return pack("<H", len(path)) + path.encode("ascii")


def bindings(folder):
    """Find the installed Empire sword/pistol lookup without reading 1GB of clips."""
    want = (BINS + SOURCE + ".bin").replace("/", "\\").encode()
    for archive in sorted(folder.glob("anim*.pack")):
        with archive.open("rb") as src, mmap(src.fileno(), 0, access=ACCESS_READ) as data:
            magic, _, _, deps, count, size, _ = unpack_from("<4s6I", data)
            assert magic == b"PFH5"
            pos = 28 + deps
            offset = pos + size
            if data.find(want, pos, offset) == -1:
                continue
            for _ in range(count):
                length, compressed = unpack_from("<IB", data, pos)
                end = data.find(b"\0", pos + 5)
                if data[pos + 5:end] == want:
                    table = data[offset:offset + length]
                    if compressed:
                        table = zstd.decompress(table[4:])
                    assert unpack_from("<I", table)[0] == 4
                    original = PERSIST + SOURCE + "_persistent_metadata_alive_0.anm.meta"
                    assert table.count(word(SOURCE)) == table.count(word(original)) == 1
                    return table.replace(word(SOURCE), word(ANIMATION)).replace(word(original), word(EVENTS))
                pos = end + 1
                offset += length
    raise FileNotFoundError(want)


def flame():
    """WH3 living-entity events. Prop 1 is the right hand on humanoid01."""
    def event(name, version=10):
        return word(name) + pack("<I14x", version)
    pose = (event("RHAND_POSE") + pack("<If", 3, 1.) +
            event("LHAND_POSE") + pack("<If", 6, 1.) +
            event("DOCK_EQPT_RHAND") + pack("<I8x", 2) +
            event("DOCK_EQPT_LHAND") + pack("<I8x", 6))
    fx = (event("EFFECT", 11) + word("wh3_dlc23_entity_drazhoath_persistent_torch") +
          pack("<i3B7fIf", 0, 1, 0, 0, .61, 0., 0., 0., 0., 0., 1., 2, 1.65))
    return pack("<II", 2, 5) + pose + fx


def kit():
    """Back sling, two ash stakes, silver hammer, chain and a red wax seal."""
    m = Mesh(False)
    chest = 16

    def rod(p, q, r, material, end=None):
        m.rings([(*p, r, chest), (*q, r if end is None else end, chest)], material, 7)

    for s in (-.036, .036):
        def point(t):
            return (s - .12 + .34*t, 1.015 + .59*t, -.197 - .022*t)
        rod(point(0), point(.83), .029, 1)
        rod(point(.83), point(1), .029, 0, .001)
        for y in (.025, .6, .745):
            rod(point(y), point(y+.03), .032, 7 if y == .025 else 2)
    rod((.02, 1.28, -.211), (.066, 1.36, -.211), .073, 10)
    rod((.058, 1.35, -.211), (.069, 1.37, -.211), .074, 4)
    for sign in (-1, 1):
        rod((sign*.117, 1.412, .102), (sign*.065, 1.358, .16), .009, 13)
        rod((sign*.065, 1.358, .16), (0, 1.32, .178), .009, 13)
    m.oval(0, 1.32, .18, .024, .026, .012, 4, chest, 8)
    rod((0, 1.319, .18), (0, 1.192, .18), .014, 13)
    rod((-.057, 1.28, .18), (.057, 1.28, .18), .026, 13)
    for side in (-1, 1):
        m.oval(.055*side, 1.28, .18, .014, .032, .029, 4, chest, 8)
    m.oval(.147, 1.363, .131, .041, .041, .02, 5, chest, 8)
    m.oval(.147, 1.363, .146, .022, .022, .01, 4, chest, 8)
    return m.export(b"humanoid01")


@lru_cache
def equipment(folder):
    if folder is None:
        from recruitment import DEFAULT_DATA
        folder = DEFAULT_DATA
    table = bindings(folder)
    registration = (pack("<I", 1) + word(BINS + ANIMATION + ".bin") + pack("<I", len(table)) + table)
    model = (f'<model version="1"><geometry>{BADGES}.rigid_model_v2</geometry><materials>'
             f'<material part_index="0" lod_index="0">{ROOT}officer.xml.material</material></materials></model>')
    return ((BINS+ANIMATION+".animpack", registration), (EVENTS, flame()),
            (BADGES+".wsmodel", model.encode()), (BADGES+".rigid_model_v2", kit()))
