#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
mkdir -p ui/eventpics/all ui/buildings/icons
magick masters/paintings/wretched_wreck.png -resize '380x214^' -gravity center -extent 380x214 -strip PNG24:ui/eventpics/all/ulu_wretched_wreck.png
magick masters/stamps/wretched_wreck.png -resize 74x74 -strip PNG32:ui/buildings/icons/ulu_wretched_wreck.png
