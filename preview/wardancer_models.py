"""Wardancer costume and spectral shaders. Geometry, animation and swords
for the elves themselves are resolved from the player's installation.
"""
from functools import lru_cache
from math import cos, hypot, pi, sin
from struct import pack

from goat_mesh import Mesh, ROOT
from locations import ECHOES, MASQUE

BASE = "variantmeshes/wh_variantmodels/hu1b/wef/wef_wardancers/"
FOLDER = ROOT + "loec/"
DEFS = "variantmeshes/variantmeshdefinitions/"
SWORDS = DEFS + "wef_glade_guard_swords_set1.variantmeshdefinition"
PARTS = (("head", 5), ("torso", 5), ("legs", 3))


def strip(mesh, edges, colour, joint):
    """A two-sided strip with changing width, curved in bind space."""
    for i, (a, b) in enumerate(edges):
        k = len(mesh.verts) // 36
        for j, p in enumerate((a, b)):
            mesh.v(p, (0, .18, 1), colour, joint, j, i / (len(edges)-1))
        if i:
            mesh.indices.extend((k-2,k-1,k, k,k-1,k+1, k,k-1,k-2, k+1,k-1,k))


def costume():
    m = Mesh(False)
    # Crossed folds over a leather belt, two gold pipings and a clasp. Bind
    # the trailing cloth to the hip so that it moves with the dancer's turns.
    def band(h, width, slope, r, dye):
        edges = []
        for i in range(29):
            a = i*pi/14
            x, z = r*sin(a), r*.89*cos(a) + .017
            y = h + slope*sin(a+.25)
            edges.append(((x, y, z), (x*.95, y+width, z*.95)))
        strip(m, edges, dye, 1)
    band(1.002,.106,.011,.157,2)
    band(1.014,.063,.034,.163,14)
    band(.986,.062,-.03,.169,5)
    band(.981,.007,-.03,.17,4)
    band(1.067,.006,.034,.158,4)
    m.oval(0,1.036,.173,.032,.043,.013,4,1)
    m.oval(0,1.036,.184,.018,.030,.009,14,1)
    for sign, hand, wrist in ((-1,29,31),(1,30,32)):
        # Two swept oak leaves meet at the garnet.
        for h in (0,.019):
            edge = []
            for i in range(11):
                t = i/10
                x, z = sign*(.017+t*(.085-1.2*h)), .188-.033*t*t
                y, d = 1.019+h+t*(.023+2*h), .013*sin(t*pi)
                edge.append(((x,y-d,z),(x,y+d,z)))
            strip(m, edge, 4, 1)
        for layer in range(2):
            edges = []
            for i in range(15):
                t = i/14
                y = 1.035 - (.47-.105*layer)*t + .05*sin(t*5.6)
                z = -.04 - (.37+.16*layer)*t
                x = sign*(.145+.072*sin(t*5+layer)*t+.13*t)
                dx = sign*(.042-.018*t)*cos(4*t)
                dz = .039*sin(t*4)
                edges.append(((x-dx,y,z-dz),(x+dx,y+.043*t,z+dz)))
            strip(m, edges, 5 if layer == 0 else 14, 1)
            strip(m, [((x,y,z-.001),(u,v,w-.001)) for (x,y,z),(u,v,w) in edges[12:14]], 4, 1)
        # Leather gauntlet, pair of chased cuffs and golden hilt furniture.
        m.rings([(sign*.49,1.174,.071,.054,wrist),
                 (sign*.545,1.142,.087,.052,wrist),
                 (sign*.588,1.123,.102,.042,wrist)],2)
        for x,y,z,r in ((.505,1.164,.077,.056),(.575,1.13,.098,.047)):
            m.rings([(sign*x,y,z,r,wrist),(sign*(x+.012),y-.007,z+.004,r,wrist)],4)
        m.oval(sign*.672,1.067,.156,.052,.023,.024,4,hand)
        m.oval(sign*.679,1.068,.175,.014,.018,.012,14,hand,8)
    return m.export(b"humanoid01b")


def hair(x, y):
    return x > 315 or x > 192 and (190 < y < 263 or y > 332)


def paint_channels(x, y):
    """Use the secondary dye on the hair and the tertiary on the mask."""
    if hair(x, y):
        return 0, 240, 0
    if x > 170:
        return 0, 0, 0
    u = abs(x - 95.5)
    v = (y + 18) % 170.5 - 85.5
    if u > 69 or abs(v) > 37:
        return 0, 0, 0
    # A wing above each temple, a shorter second flick and two almond
    # openings. Keep the lower point of the mask clear of the mouth.
    brow = -10 - .19*u - .006*max(0, u-20)**2
    cheek = 13 + .13*u - .032*max(0, u-28)**2
    eye = ((u-29.5)/18)**2 + ((v+1+.18*(u-30))/8.3)**2
    wing = 32 < u < 66 and abs(v + .65*(u-50)) < (66-u)*.30
    if (brow < v < cheek or wing) and eye > 1:
        return 0, 0, 255
    return 0, 0, 0


def face(x, y):
    """Original pigments for the three face layouts on the five Asrai heads.

    The game multiplies unit dyes by the skin colour. Ivory on top of dark
    tattoos reads as grey. Put the chalk directly on the opaque face layer
    and keep the game's normals, lighting and separate hair cutouts.
    """
    grain = 2*sin(11*x + 3*y)*sin(4*y + x)
    iris = hypot(x - 177, y - 172)
    if iris < 21:
        if iris < 3:
            return 19, 14, 12
        if iris < 7:
            return 94, 69, 31
        return 185, 164, 148
    if hair(x, y):
        # Leave room for the dark dye, including at the hairline.
        value = int(142 + 22*cos(2.7*x+y*.18) + grain)
        return value, value-6, value-9
    if paint_channels(x, y)[2]:
        value = int(246 + 3*sin(.28*x+.41*y) + grain)
        return value, value-3, value-9
    u, v = abs(x - 95.5), (y + 18) % 170.5 - 85.5
    if x < 183:
        # Soot around the eye openings. Vary the lip line and cheek tint
        # within each face rather than using one flat shade of skin.
        eye = (u-29.5)**2/18**2 + (v+1+.18*(u-30))**2/8.3**2
        shadow = max(0, 1 - eye*.78)
        lip = max(0, 1 - (u/21)**2 - ((v-54)/8)**2)
        cheek = max(0, 1 - ((u-45)/28)**2 - ((v-27)/15)**2)
        grain -= 25*(u/96)**2 + 11*max(0, (v-45)/40)
        return (int(188+grain-124*shadow-27*lip+9*cheek),
                int(142+grain-103*shadow-76*lip-11*cheek),
                int(118+grain-86*shadow-56*lip-5*cheek))
    return 169, 123, 105


def textile(x, y):
    # Linear colour swatches for the regiment’s sash, streamers and edging.
    # Neither the ordinary nor the spectral dancers use this material.
    cell = (y//32)*4 + x//32
    base = {2:(6,4,5), 4:(151,80,12), 5:(72,2,8), 14:(37,1,4)}[cell]
    light = .92 + .07*sin(x*2.15 + y) + .20*sin(y*.78+x*.13)
    return tuple(int(v*light) for v in base)


# The game's head textures are sRGB. Our uncompressed RGBA materials are
# linear. Convert the opaque pigments once, leaving the dye weights linear.
LINEAR = tuple(round(255 * (x/3294.6 if x < 11 else ((x/255 + .055)/1.055)**2.4)) for x in range(256))


@lru_cache
def surface(kind):
    # Coordinates on the shared head layout are given on a 518-unit grid.
    dim = 128 if kind == "velvet" else 512
    raw = bytearray()
    pigment = face if kind == "skin" else paint_channels
    for y in range(dim):
        for x in range(dim):
            if kind != "velvet":
                rgb = pigment((x+.5)*518/dim, (y+.5)*518/dim)
                if kind == "skin":
                    rgb = tuple(LINEAR[value] for value in rgb)
            else:
                cell = (y//32)*4 + x//32
                rgb = textile(x, y) if cell in (2,4,5,14) else (0,0,0)
            raw.extend((*rgb,255))
    return b'DDS ' + pack('<31I',124,0x100f,dim,dim,4*dim,0,1,*([0]*11),
                          32,65,0,32,255,65280,16711680,4278190080,4096,0,0,0,0) + raw


def livery(weights=4, alpha=False, head=True):
    if head:
        stem = BASE + "tex/wef_wardancers_head_01_"
        maps = {k:stem+k for k in ("base_colour", "material_map", "normal")}
        if not alpha:
            maps["base_colour"] = FOLDER + "skin"
        maps["mask"] = FOLDER + "paint"
    else:
        maps = {"base_colour":FOLDER+"velvet", "material_map":ROOT+"roughness",
                "normal":ROOT+"normal", "mask":ROOT+"mask", "specular":ROOT+"metal"}
    maps.update(blood_map="commontextures/bloodmap", dither="commontextures/dither")
    slots = "".join(f'<texture><slot version="2">t_xml_{k}</slot><source>{v}.dds</source></texture>'
                    for k,v in maps.items())
    shader = f'weighted{weights}_character' + ('_alpha' if alpha else '')
    name = ("paint" if head else "velvet") + "_" + shader
    return (f'<material><name>ulu_loec_{name}.xml</name><shader>shaders/{shader}.xml.shader</shader>'
            f'<sort_override>255</sort_override><textures>{slots}</textures><params>'
            '<param><name>faction3_mask_channel</name><type>float4</type><value>0,0,1,0</value></param>'
            '<param><name>receives_blood</name><type>float</type><value>1</value></param>'
            '</params></material>').encode()


def ghost(part, weights, alpha):
    stem = BASE + f"tex/wef_wardancers_{part}_01_"
    maps = {s: stem + s for s in ("base_colour", "normal", "material_map")}
    maps["mask1"] = stem + "mask"
    common = {"blood_map": "bloodmap", "dither": "dither", "emissive_texture": "test_black",
              "emissive_distortion": "noise_greyscale_highcontrast",
              "8aeb5403_9fef_4d70_a8dd_694b5c6ea7ba": "winds_of_magic_noise",
              "19954158_191b_4ab8_81cc_2e6807db014a": "winds_of_magic_specular"}
    maps.update({k: "commontextures/" + v for k,v in common.items()})
    textures = "".join(f'<texture><slot version="2">t_xml_{k}</slot><source>{v}.dds</source></texture>'
                       for k,v in maps.items())
    # Bright hair cutouts overexpose much sooner than cloth under daylight.
    strength = "1.15" if part == "head" and alpha else "2.1"
    params = {"emissive_tint": ".025,.28,.23", "emissive_strength": strength,
              "emissive_fresnel_strength": "3", "emissive_tiling": "1.5,1.5",
              "emissive_direction": "1,1", "emissive_speed": ".68", "receives_blood": "0"}
    for n,v in enumerate(("0", ".33", ".67", "1"),1):
        params[f"emissive_gradient_stop_{n}"] = v
        params[f"emissive_gradient_colour_stop_{n}"] = ",".join((v,v,v))
    values = "".join(f'<param><name>{k}</name><type>float{v.count(",")+1 if "," in v else ""}</type>'
                     f'<value>{v}</value></param>' for k,v in params.items())
    shader = f'weighted{weights}_character_emissive_ghost' + ('_alpha' if alpha else '')
    return (f'<material><name>ulu_loec_{part}_{shader}.xml</name><shader>shaders/{shader}.xml.shader</shader>'
            f'<sort_override>255</sort_override><textures>{textures}</textures><params>{values}</params></material>').encode()


def layers(part, variant, lod):
    # Woven cloth and feathers use cutouts. Hair and body swap indices
    # on the first head. Detail parts drop away at distance.
    h, hair, trim, leather, skin, cloth = ("head",4,0), ("head",4,1), ("legs",4,1), ("legs",4,0), ("torso",4,0), ("torso",4,1)
    if lod >= 2:
        h, hair, leather, trim = ("head",2,0), ("head",2,1), ("legs",2,0), ("legs",2,1)
        if part == "torso": return [("torso",2,0)]
        if part == "legs": return [leather]
        if variant == 1: return [h,leather]
        if variant == 3: return [h,hair,leather,trim if lod == 2 else leather]
        if variant == 5 and lod == 3: return [h,hair,leather,trim]
    if part == "legs": return [leather]
    if part == "torso":
        if lod == 1 and variant == 1: return [skin,cloth,trim]
        if lod == 1 and variant == 5: return [skin,trim,cloth]
        return [trim,skin,cloth]
    if variant == 1: return [hair,h,("legs",2,1)]
    return [h,hair,("legs",2,1) if variant == 2 else trim]


def wsmodel(geometry, materials):
    body = "".join(f'<material part_index="{i}" lod_index="{lod}">{path}</material>'
                   for lod,group in enumerate(materials) for i,path in enumerate(group))
    return f'<model version="1"><geometry>{geometry}</geometry><materials>{body}</materials></model>'.encode()


def models():
    mats, paint, spectral, colour = {}, {}, "", ""
    for part, count in PARTS:
        spectral += f'<SLOT name="{part}">'
        colour += f'<SLOT name="{part}">'
        for i in range(1,count+1):
            path = FOLDER + f"{part}_{i}.wsmodel"
            source = BASE + f"{part}/wef_wardancers_{part}_{i:02}.rigid_model_v2"
            by_lod = []
            for lod in range(4):
                group = []
                for key in layers(part, i, lod):
                    group.append(mats.setdefault(key, FOLDER + "%s_%d_%d.xml.material" % key))
                by_lod.append(group)
            yield path, wsmodel(source, by_lod)
            spectral += f'<VARIANT_MESH model="{path}"/>'
            living = source.replace(".rigid_model_v2", ".wsmodel")
            if part == "head":
                living = FOLDER + f"masque_{i}.wsmodel"
                faces = []
                for lod in range(4):
                    group = []
                    for layer, weight, alpha in layers(part, i, lod):
                        if layer == "head":
                            material = paint.setdefault((weight, alpha), FOLDER + f"paint_{weight}_{alpha}.xml.material")
                        else:
                            material = BASE + f"materials/wef_wardancers_{layer}_01_weighted{weight}_alpha_" + (
                                "on" if alpha else "off") + ".xml.material"
                        group.append(material)
                    faces.append(group)
                yield living, wsmodel(source, faces)
            colour += f'<VARIANT_MESH model="{living}"/>'
        spectral += '</SLOT>'
        colour += '</SLOT>'
    for key, path in mats.items():
        yield path, ghost(*key)
    for key, path in paint.items():
        yield path, livery(*key)
    for material in ("paint", "skin", "velvet"):
        yield FOLDER + material + ".dds", surface(material)
    yield FOLDER + "velvet.xml.material", livery(head=False)
    sash = FOLDER + "masque"
    yield sash + ".rigid_model_v2", costume()
    yield sash + ".wsmodel", wsmodel(sash + ".rigid_model_v2", [[FOLDER + "velvet.xml.material"]])
    colour += f'<SLOT name="ornament"><VARIANT_MESH model="{sash}.wsmodel"/></SLOT>'
    weapons = "".join(f'<SLOT name="weapon_{n}" attach_point="be_prop_{prop}">'
                      f'<VARIANT_MESH_REFERENCE definition="{SWORDS}"/></SLOT>' for n,prop in ((2,1),(5,5)))
    for unit, body in ((MASQUE, colour), (ECHOES, spectral)):
        yield DEFS + unit + ".variantmeshdefinition", f'<VARIANT_MESH>{body}{weapons}</VARIANT_MESH>'.encode()
