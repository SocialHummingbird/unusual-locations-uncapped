#!/usr/bin/env bash
# Rebuild the two native UI sizes from the full-sized paintings.
set -euo pipefail
here=$(cd -- "$(dirname -- "$0")" && pwd)
dest=${1:-"$here"}
mkdir -p "$dest/ui/units/icons" "$dest/ui/battle ui/ability_icons"
magick "$here/masters/caskguard.png" -filter Lanczos -resize '60x130^' -gravity center -extent 60x130 \
    -depth 8 -strip "PNG32:$dest/ui/units/icons/ulu_dwf_inf_caskguard.png"
magick "$here/masters/round.png" -filter Lanczos -resize 59x59 \
    -depth 8 -strip "PNG32:$dest/ui/battle ui/ability_icons/ulu_on_the_house.png"
