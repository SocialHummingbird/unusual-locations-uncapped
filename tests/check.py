"""Run the packed mod with the installation's original campaign scripts in Lua 5.1."""

import json
from pathlib import Path
import re
from struct import unpack_from
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from build import OUTPUT, SCRIPT, build


def scripts(pack, kind, wanted):
    data = pack.read_bytes()
    magic, flags, _, deps, count, size, _ = unpack_from("<4s6I", data)
    assert magic == b"PFH5" and flags & 15 == kind, (magic, flags)
    pos = 28 + deps
    offset = pos + size
    end = offset
    for _ in range(count):
        length, compressed = unpack_from("<IB", data, pos)
        name_end = data.index(b"\0", pos + 5)
        path = data[pos + 5:name_end].decode().replace("\\", "/")
        pos = name_end + 1
        if wanted.fullmatch(path):
            body = data[offset:offset + length]
            if compressed:
                from compression import zstd
                raw = zstd.decompress(body[4:])
                assert len(raw) == int.from_bytes(body[:4], "little")
                body = raw
            yield path, body
        offset += length
    assert pos == end and offset == len(data)


def check(game):
    assert OUTPUT.read_bytes() == build(), "Rebuild with python -B build.py first"
    [(path, mod)] = list(scripts(OUTPUT, 3, re.compile(r".*")))
    assert path == SCRIPT
    run_campaign(game, mod)


def run_campaign(game, mod, *options, texts=None):
    files = re.compile(r"script/(?:_lib/lib_weighted_list|campaign/wh3_campaign_minor_cults|"
                       r"campaign/main_warhammer/minor_cults/mc_[a-z_]+)\.lua")
    with TemporaryDirectory() as folder:
        dest = Path(folder)
        (dest / 'mod.lua').write_bytes(mod)
        for name, content in scripts(game, 1, files):
            (dest / Path(name).name).write_bytes(content)
        subprocess.run(["lua5.1", str(ROOT / "tests" / "campaign.lua"), *options], cwd=dest, check=True)
        if "expanded" in options:
            slots = re.findall(r'slots\.(\w+) = "(wh3_main_slot_set_minor_cult_\d+)"', mod.decode())
            (dest / "slots.lua").write_text("return {" + ",".join(f'{slot}="{key}"' for key, slot in slots) + "}")
            modes = []
            if b"ulu_building_tooltips" in mod:
                assert texts is not None, "The tooltip tests need the pack's English text"
                labels = [f'{k}={json.dumps(v, ensure_ascii=False)}' for k, v in texts.items()
                          if k.startswith(("effects_description_ulu_tip_", "ulu_order_", "ulu_training_title",
                                           "building_chains_encyclopedia_name_ulu_", "ulu_feather_", "ulu_cairn_volunteers"))]
                (dest / "labels.lua").write_text("return {\n" + ",\n".join(labels) + "\n}")
                modes.append("tooltips")
            subprocess.run(["lua5.1", str(ROOT / "tests" / "stories.lua"), *modes], cwd=dest, check=True)


if __name__ == "__main__":
    default = Path.home() / ".local/share/Steam/steamapps/common/Total War WARHAMMER III/data/data_script.pack"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else default)
