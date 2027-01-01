# Workshop artwork

The [launcher thumbnail](../workshop/uncapped_unusual_locations.png) uses a simplified [gold observatory on dark green](launcher.svg). It also opens the Steam gallery.

The [r1 Workshop cover](../workshop/r1/cover.png) pairs the Uncapped lettering with the original observatory. The [cover template](cover.svg) uses the emblem from [the r1 launcher](r1-launcher.svg) and a [square companion painting](workshop-cover.png) of [the Crooked Observatory](batch-01/ui/eventpics/all/ulu_crooked_observatory.png).

The [Steam cover](../workshop/r2/cover.png) uses [Marienburg on the campaign map](../preview/evidence/batch-04/discovery/31.webp). The [GitHub front](../workshop/r2/front.png) uses the same emblem, type and navy fade over a [campaign view of Lothern](lothern.jpg) from the Corruption Uncapped gallery. The [front template](front.svg) sets the crop and lettering.

Run `python -B art/render.py` from the repository root with ImageMagick, `rsvg-convert` and Liberation Serif installed. Run `python -B workshop/preview.py` afterwards to refresh the offline preview.

## Painting prompt

The built-in ImageGen tool used the original campaign painting as a reference.

> Use the supplied Crooked Observatory campaign painting as a reference for the place, materials, mood and painterly style. Paint a single square 1:1 full-bleed illustration of this same location for the private Workshop cover of a dark fantasy strategy mod. The building is the hero. Tight composition, a ramshackle half-timbered astronomical tower in a town of steep roofs. Its aged copper dome opens over a huge beautifully readable segmented brass telescope. The large lens points diagonally upper right towards a pockmarked pale sickly green moon against a swirling cloudy dusk sky. Tiny amber lights shine in leaded windows, one small red robed silhouette at the eyepiece gives scale. Worn mottled tempera and dry-brush highlights on darkened vellum, atmospheric early Northern European military chronicle. Strong silhouette at thumbnail size. Keep the moon, the telescope and the building within the square. Just this one painting, absolutely no writing, numbers, UI, nameplate, type, branding, frame, border, watermark or captions. No action or hints as to what will happen.

## Steam gallery

The [current gallery](../workshop/README.md) opens with the launcher thumbnail. Select a location to see its discovery alongside the full building tooltip. Each Regiment of Renown follows its location, with its stat card open in battle.

After updating the release record, run `python -B workshop/github_gallery.py` to refresh the GitHub links. Run `python -B workshop/check_gallery.py` to check the gallery and compare the catalogue and campaign guide tooltips with the published images.

### Galleries from r2 to r2.4

After the launcher emblem, each PNG shows one location’s building icon and full starting tooltip in catalogue order. The discovery paintings stay in the campaign.

These are screenshots from the English r2 pack at 2560 × 1440. A separate test script placed the starting buildings in a disposable campaign, moved the camera and hid unrelated controls for the capture. The scenery illustrates the locations. It does not establish where a location can spawn. The game supplied the icons, wording and effect rows. Each frame includes the full height of the native tooltip.

The [r2.4 gallery](../workshop/r2.4/preview.html) opens with the launcher, followed by 47 fresh captures in catalogue order. The [campaign record](../preview/evidence/trait-tooltips-r2.4/README.md) lists the 13 buildings that can grant a trait and shows the later forms. The Marienburg cover and the description are unchanged. Run `python -B workshop/preview.py` to rebuild the local page and archive.

The [r2.3 gallery](../workshop/r2.3/preview.html) uses 47 fresh building captures in catalogue order, following the launcher. The Marienburg cover and the description are unchanged. See the [campaign record](../preview/evidence/event-tooltips-r2.3/README.md) for the later forms. Run `python -B workshop/preview.py --release r2.3` to rebuild the previous page and archive.

The [r2.2 gallery](../workshop/r2.2/preview.html) replaces the Pilgrims’ Encampment tooltip at position 41 after the launcher. The green −2 shows the reduction in local corruption. The [campaign checks](../preview/evidence/untainted-r2.2/README.md) include the Grail Chapel and Lizardmen Quarter separately. Run `python -B workshop/preview.py --release r2.2` to rebuild the previous page and archive.

The [r2.1 gallery](../workshop/r2.1/preview.html) uses fresh in-game captures at 2560 × 1440. The launcher and Marienburg cover are unchanged. The [campaign record](../preview/evidence/tooltips-r2.1/README.md) describes the staged conditions and links to the later forms separately. Run `python -B workshop/preview.py --release r2.1` to rebuild the local page and portable archive.
