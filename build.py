"""Build a standalone PFH5 script pack for Warhammer III."""

from pathlib import Path
from struct import pack

ROOT = Path(__file__).resolve().parent
SCRIPT = "script/campaign/mod/uncapped_unusual_locations.lua"
OUTPUT = ROOT / "dist" / "uncapped_unusual_locations.pack"


def script_pack(path, contents):
    contents = contents.replace(b"\r\n", b"\n")
    name = path.replace("/", "\\").encode("ascii") + b"\0"
    index = pack("<IB", len(contents), 0) + name
    return pack("<4s6I", b"PFH5", 3, 0, 0, 1, len(index), 0) + index + contents


def build():
    return script_pack(SCRIPT, (ROOT / "src" / SCRIPT).read_bytes())


if __name__ == "__main__":
    data = build()
    OUTPUT.parent.mkdir(exist_ok=True)
    OUTPUT.write_bytes(data)
    print(f"{OUTPUT} ({len(data):,} bytes)")
