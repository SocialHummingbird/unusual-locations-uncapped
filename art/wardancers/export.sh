#!/usr/bin/env bash
# Reproduce the native sizes from the saved originals.
set -euo pipefail
here=$(cd -- "$(dirname -- "$0")" && pwd)
dest=${1:-"$here"}
function export_wardancer_asset() {
    local source=$1 target="$dest/ui/$2"
    shift 2
    mkdir -p -- "$(dirname -- "$target")"
    magick "$here/masters/$source.png" -filter Lanczos "$@" -depth 8 -strip "PNG32:$target.png"
}
function export_wardancer_site() {
    export_wardancer_asset "$1" "eventpics/all/ulu_$2" -resize '380x214^' -gravity center -extent 380x214
    export_wardancer_asset "${1}_icon" "buildings/icons/ulu_$2" -trim +repage -resize 67x67 \
        -background none -gravity center -extent 74x74 -channel RGB -fill '#17100a' -colorize 100 +channel
}
export_wardancer_site clearing departed_clearing
export_wardancer_site last_dance last_dance
export_wardancer_site glade glade_remembrance
export_wardancer_asset encore 'battle ui/ability_icons/ulu_loec_encore' -resize 59x59
export_wardancer_asset masque units/icons/ulu_wef_inf_last_masque -resize '60x130^' -gravity center -extent 60x130
export_wardancer_asset echoes units/icons/ulu_wef_inf_spectral_wardancers -resize '60x130^' -gravity center -extent 60x130
