"""Original cask, tankard and cooper's shield for the humanoid03 Ranger rig.

Geometry for the hooded Rangers, their moving capes, axes and crossbows is
resolved by the game. Neither their meshes nor their art go into this pack.
"""

from functools import lru_cache
from math import cos, pi, sin
from struct import pack, pack_into

from goat_mesh import ROOT, Mesh
from locations import CASKGUARD
from wardancer_models import DEFS, wsmodel

FOLDER = ROOT + "caskguard/"
BASE = "variantmeshes/wh_variantmodels/hu3/dwf/dwf_rangers/"
HIP = 7
OAK, LEATHER, IRON, BRASS, WINE, HONEY, TIN = 1, 2, 3, 4, 5, 6, 7
BLACK, WALNUT, COPPER, CREAM, DARK_RED = 9, 10, 11, 13, 14

# Linear swatches. Bronze and pewter use the metal cells of the shared
# equipment material. Distinct stave colours show through between hoops.
SWATCHES = (
    (116, 91, 56),
    (64, 31, 12),
    (12, 6, 4),
    (11, 13, 14),
    (171, 98, 22),
    (61, 4, 10),
    (236, 160, 42),
    (83, 83, 76),
    (178, 150, 104),
    (3, 2, 2),
    (39, 16, 6),
    (99, 43, 13),
    (5, 21, 11),
    (198, 174, 114),
    (32, 2, 6),
    (95, 52, 14),
)


def fabric(u, v):
    # A separate dye channel lets the cape keep its folds and normal map
    # while the hood and tunic use the regiment's primary green.
    edge = v + 0.045 * (u - 0.39) ** 2
    if 0.918 < edge < 0.93 or 0.88 < edge < 0.885:
        return 0, 0, 228
    if 0.89 < edge < 0.91 and abs((u * 28) % 1 - 0.5) + abs(edge - 0.9) * 32 < 0.35:
        return 0, 0, 220
    return 0, 239, 0


def surface(cloth):
    dim = 256 if cloth else 128
    raw = bytearray()
    for y in range(dim):
        for x in range(dim):
            if cloth:
                colour = fabric((x + 0.5) / dim, (y + 0.5) / dim)
            else:
                cell = (y // 32) * 4 + x // 32
                patina = 0.90 + 0.09 * sin(3 * x + 5 * y) + 0.12 * sin(x * 2.1 + 0.5 * sin(0.6 * y))
                if cell in (BRASS, TIN, CREAM):
                    patina += 0.07 * sin(3 * y)
                colour = tuple(min(255, int(v * patina)) for v in SWATCHES[cell])
            raw.extend((*colour, 255))
    return (
        b"DDS "
        + pack(
            "<31I",
            124,
            0x100F,
            dim,
            dim,
            4 * dim,
            0,
            1,
            *([0] * 11),
            32,
            65,
            0,
            32,
            255,
            65280,
            16711680,
            4278190080,
            4096,
            0,
            0,
            0,
            0,
        )
        + raw
    )


def material(shader, cloth=False):
    if cloth:
        source = BASE + "tex/dwf_rangers_cape_01_"
        maps = {k: source + k for k in ("base_colour", "normal", "material_map")}
        maps["mask"] = FOLDER + "hem"
    else:
        maps = {
            "base_colour": FOLDER + "cooper",
            "normal": ROOT + "normal",
            "material_map": ROOT + "roughness",
            "mask": ROOT + "mask",
            "specular": ROOT + "metal",
        }
    maps.update(blood_map="commontextures/bloodmap", dither="commontextures/dither")
    textures = "".join(
        f'<texture><slot version="2">t_xml_{key}</slot><source>{path}.dds</source></texture>'
        for key, path in maps.items()
    )
    return (
        f"<material><name>ulu_caskguard_{shader}_{int(cloth)}.xml</name>"
        f"<shader>shaders/{shader}_character.xml.shader</shader><sort_override>255</sort_override>"
        f"<textures>{textures}</textures><params>"
        "<param><name>faction3_mask_channel</name><type>float4</type><value>0,0,1,0</value></param>"
        "<param><name>receives_blood</name><type>float</type><value>1</value></param>"
        "</params></material>"
    ).encode()


def belt():
    """Two separate suspension straps follow the hip in all weapon states."""
    m = Mesh(False)
    x, y = 0.289, 0.497

    # Hooped keg slung horizontally, with closed ends and a wooden bung.
    def keg(profile, metal):
        m.rings([(x, y, z, r, HIP) for z, r in profile], metal, 14)

    keg([(-0.060, 0.001), (-0.059, 0.090), (0.070, 0.106), (0.203, 0.090), (0.204, 0.001)], OAK)
    for z, r in ((-0.048, 0.095), (0.014, 0.104), (0.126, 0.104), (0.189, 0.095)):
        keg([(z - 0.010, r - 0.004), (z - 0.008, r), (z + 0.008, r), (z + 0.010, r - 0.004)], BRASS)
    keg([(0.203, 0.084), (0.209, 0.084), (0.210, 0.078), (0.211, 0.078)], WALNUT)
    for i in range(12):
        dx, dy = 0.080 * cos(i * pi / 6), 0.080 * sin(i * pi / 6)
        m.rings(
            [
                (x + dx, y + dy, -0.059, 0.002, HIP),
                (x + dx * 1.32, y + dy * 1.32, 0.070, 0.0023, HIP),
                (x + dx, y + dy, 0.201, 0.002, HIP),
            ],
            WALNUT,
            3,
        )
    m.oval(x, y + 0.018, 0.208, 0.021, 0.021, 0.011, COPPER, HIP, 8)
    for z in (0.012, 0.124):
        m.rings(
            [(0.204, 0.687, z, 0.018, HIP), (0.301, 0.633, z, 0.015, HIP), (0.370, 0.550, z, 0.016, HIP)],
            LEATHER,
            6,
        )
        m.oval(0.322, 0.610, z, 0.016, 0.016, 0.019, BRASS, HIP, 6)

    # Opposite hip. The tankard has a dark hollow, heavy lip, foot and handle.
    def cup(profile, metal):
        m.rings([(-0.288, h, 0.113, r, HIP) for h, r in profile], metal, 10)

    cup([(0.410, 0.001), (0.411, 0.068), (0.571, 0.060), (0.572, 0.054)], TIN)
    cup([(0.410, 0.072), (0.434, 0.072)], BRASS)
    cup([(0.553, 0.064), (0.579, 0.065), (0.579, 0.052)], BRASS)
    cup([(0.579, 0.052), (0.536, 0.050), (0.532, 0.001)], BLACK)
    m.rings(
        [
            (-0.339, 0.546, 0.113, 0.009, HIP),
            (-0.392, 0.546, 0.113, 0.012, HIP),
            (-0.405, 0.493, 0.113, 0.011, HIP),
            (-0.390, 0.452, 0.113, 0.010, HIP),
            (-0.348, 0.452, 0.113, 0.010, HIP),
        ],
        BRASS,
        6,
    )
    m.rings(
        [
            (-0.203, 0.677, 0.064, 0.017, HIP),
            (-0.307, 0.632, 0.090, 0.013, HIP),
            (-0.349, 0.540, 0.107, 0.014, HIP),
        ],
        LEATHER,
        6,
    )
    m.oval(-0.313, 0.616, 0.097, 0.017, 0.016, 0.018, BRASS, HIP, 6)
    return m.export(b"humanoid03")


def prop(m):
    """Convert the generated vertices to the unskinned rigid prop layout.

    Each prop vertex has a second UV pair and no bone indices or weights.
    Attach the whole buckler to be_prop_2 so it changes hands with the game.
    """
    geometry = m.export(b"")
    header = bytearray(geometry[: 168 + 2248])
    vertices = bytearray()
    for i in range(0, len(m.verts), 36):
        v = m.verts[i : i + 36]
        vertices += v[:8] + v[20:24] + bytes(4) + v[16:20] + v[24:36]
    indices = pack(f"<{len(m.indices)}H", *m.indices)
    end = len(header) - 168 + len(vertices)
    pack_into("<II", header, 144, len(vertices), len(indices))
    pack_into(
        "<6I6f",
        header,
        168,
        68,
        end + len(indices),
        2248,
        len(vertices) // 32,
        end,
        len(m.indices),
        -0.45,
        -0.10,
        -0.45,
        0.45,
        0.11,
        0.45,
    )
    pack_into("<H32s", header, 168 + 80, 0, b"ulu_caskguard_shield")
    return bytes(header + vertices + indices)


def shield():
    """A circular oak lid, brass cooper's hoops and a bearded brewer in relief."""
    m = Mesh(False)

    def spin(profile, colour, sides=28):
        m.rings([(0, y, 0, r, 0) for y, r in profile], colour, sides)

    spin([(-0.052, 0.001), (-0.049, 0.34), (-0.040, 0.385), (0.005, 0.390), (0.030, 0.346), (0.032, 0.001)], WALNUT)
    spin([(-0.049, 0.360), (-0.044, 0.391), (-0.027, 0.405), (0.016, 0.401), (0.024, 0.385), (0.027, 0.358)], BRASS)
    spin([(0.026, 0.354), (0.036, 0.350), (0.037, 0.302)], DARK_RED)
    spin([(0.033, 0.307), (0.041, 0.299), (0.042, 0.287)], BRASS)
    spin([(0.032, 0.288), (0.036, 0.281), (0.038, 0.001)], LEATHER)
    for i in range(12):
        x, z = 0.371 * cos(i * pi / 6), 0.371 * sin(i * pi / 6)
        m.oval(x, 0.027, z, 0.018, 0.009, 0.018, CREAM, 0, 6)

    # The inn's stamp is recognisable by the heavy split moustache and
    # the two pointed locks. Keep each face faceted at unit-card distance.
    def plate(points, colour, h=0.062):
        first = len(m.verts) // 36
        cx, cz = (sum(p[k] for p in points) / len(points) for k in (0, 1))
        m.v((cx, h, cz), (0, 1, 0), colour, 0, 0.5, 0.5)
        for x, z in points:
            m.v((x, 0.043, z), (x - cx, 0.23, z - cz), colour, 0, x + 0.5, z + 0.5)
        for i in range(len(points)):
            a, b = first + i + 1, first + (i + 1) % len(points) + 1
            m.indices.extend((first, a, b, first, b, a))

    for s in (-1, 1):

        def half(points, colour, h=0.065, sign=s):
            plate([(sign * x, z) for x, z in points], colour, h)

        half([(0, 0.242), (0.122, 0.189), (0.182, 0.093), (0.104, 0.114), (0, 0.153)], BRASS)
        half([(0.182, 0.104), (0.160, 0.163), (0.238, 0.115), (0.234, 0.015), (0.185, 0.049)], COPPER)
        half([(0.009, 0.102), (0.082, 0.134), (0.171, 0.082), (0.089, 0.073), (0.018, 0.036)], CREAM)
        half([(0.047, 0.026), (0.124, 0.054), (0.106, 0.019), (0.067, 0.004)], HONEY)
        half(
            [(0.014, -0.037), (0.114, 0.004), (0.177, -0.057), (0.235, -0.037), (0.181, -0.110), (0.086, -0.097)],
            BRASS,
            0.085,
        )
        half([(0.102, -0.119), (0.175, -0.122), (0.109, -0.216), (0.073, -0.161)], COPPER)
        half([(0.009, -0.076), (0.088, -0.113), (0.049, -0.230), (0.009, -0.272)], BRASS)
    plate([(0, 0.072), (0.043, -0.020), (0, -0.050), (-0.043, -0.020)], CREAM, 0.09)
    plate([(0, 0.267), (0.033, 0.208), (0, 0.161), (-0.033, 0.208)], HONEY, 0.081)
    # Wooden grip and brass end fittings, visible when braced.
    m.rings(
        [
            (-0.13, -0.047, 0, 0.016, 0),
            (-0.10, -0.088, 0, 0.017, 0),
            (0.10, -0.088, 0, 0.017, 0),
            (0.13, -0.047, 0, 0.016, 0),
        ],
        LEATHER,
        8,
    )
    return prop(m)


@lru_cache
def models():
    files = {}
    for key in ("hem", "cooper"):
        files[key + ".dds"] = surface(key == "hem")
    for weight in (2, 4):
        files[f"wool{weight}.xml.material"] = material("weighted" + str(weight), True)
    for i in (1, 2):
        geom = BASE + f"cape/dwf_rangers_cape_{i:02}.rigid_model_v2"
        files[f"cloak{i}.wsmodel"] = wsmodel(geom, [[FOLDER + f"wool{n}.xml.material"] for n in (4, 4, 2, 2)])
    for name, mesh, shader in (("ale", belt(), "weighted4"), ("shield", shield(), "rigid")):
        files[name + ".xml.material"] = material(shader)
        files[name + ".rigid_model_v2"] = mesh
        files[name + ".wsmodel"] = wsmodel(FOLDER + name + ".rigid_model_v2", [[FOLDER + name + ".xml.material"]])

    def model(path, meta=""):
        return f'<VARIANT_MESH model="{path}.wsmodel">{meta}</VARIANT_MESH>'

    def slot(key, body, point=""):
        attach = f' attach_point="{point}"' if point else ""
        return f'<SLOT name="{key}"{attach}>{body}</SLOT>'

    slots = ""
    for slot_name, part, variants in (
        ("head", "head", (1, 3)),
        ("body", "torso", range(1, 5)),
        ("legs", "legs", range(1, 5)),
    ):
        sound = (
            (
                "<META_DATA>audio_entity_type:wh_dwarf_default</META_DATA>"
                "<META_DATA>audio_armour_type:chainmail</META_DATA>"
            )
            if part == "torso"
            else ""
        )
        slots += slot(slot_name, "".join(model(BASE + f"{part}/dwf_rangers_{part}_{n:02}", sound) for n in variants))
    slots += slot("cape", model(FOLDER + "cloak1") + model(FOLDER + "cloak2"))
    slots += slot("ornament", model(FOLDER + "ale"))
    slots += slot(
        "weapon_2",
        f'<VARIANT_MESH_REFERENCE definition="{DEFS}dwf_slayers_axe_set1.variantmeshdefinition"/>',
        "be_prop_1",
    )
    slots += slot("shield", model(FOLDER + "shield", "<META_DATA>audio_shield_type:metal</META_DATA>"), "be_prop_2")
    bow = "variantmeshes/wh_variantmodels/hu3/dwf/dwf_props/dwf_lord_crossbow_"
    slots += slot("weapon_3", model(bow + "2h_01"), "be_prop_3")
    slots += slot("weapon_4", model(bow + "bolt_01"), "be_prop_4")
    definition = DEFS + CASKGUARD + ".variantmeshdefinition"
    return [(FOLDER + k, v) for k, v in files.items()] + [
        (definition, ("<VARIANT_MESH>" + slots + "</VARIANT_MESH>").encode())
    ]
