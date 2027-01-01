#!/usr/bin/env bash
set -euo pipefail
here=$(cd -- "$(dirname -- "$0")" && pwd)
dest=${1:-"$here"}/ui/units/icons
mkdir -p "$dest"
magick "$here/masters/bellringers.png" -filter Lanczos -resize '60x130^' -gravity center -extent 60x130 \
    -depth 8 -strip "PNG32:$dest/ulu_dwf_veh_bellringers.png"
