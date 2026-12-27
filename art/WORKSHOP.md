# Workshop artwork

The [Workshop cover](../workshop/r1/cover.png) pairs the Uncapped lettering with the same gold observatory that appears in the [launcher thumbnail](../workshop/uncapped_unusual_locations.png). The [cover template](cover.svg) uses the emblem from [launcher.svg](launcher.svg) and a [square companion painting](workshop-cover.png) of [the Crooked Observatory](batch-01/ui/eventpics/all/ulu_crooked_observatory.png).

The [r2 front](../workshop/r2/front.png) uses the same emblem, type and navy fade over a [campaign view of Lothern](lothern.jpg) from the Corruption Uncapped gallery. The [front template](front.svg) sets the crop and lettering.

Run `python -B art/render.py` from the repository root with `rsvg-convert` and Liberation Serif installed. Run `python -B workshop/preview.py` afterwards to refresh the offline preview.

## Painting prompt

The built-in ImageGen tool used the original campaign painting as a reference.

> Use the supplied Crooked Observatory campaign painting as a reference for the place, materials, mood and painterly style. Paint a single square 1:1 full-bleed illustration of this same location for the private Workshop cover of a dark fantasy strategy mod. The building is the hero. Tight composition, a ramshackle half-timbered astronomical tower in a town of steep roofs. Its aged copper dome opens over a huge beautifully readable segmented brass telescope. The large lens points diagonally upper right towards a pockmarked pale sickly green moon against a swirling cloudy dusk sky. Tiny amber lights shine in leaded windows, one small red robed silhouette at the eyepiece gives scale. Worn mottled tempera and dry-brush highlights on darkened vellum, atmospheric early Northern European military chronicle. Strong silhouette at thumbnail size. Keep the moon, the telescope and the building within the square. Just this one painting, absolutely no writing, numbers, UI, nameplate, type, branding, frame, border, watermark or captions. No action or hints as to what will happen.

The gallery opens with the launcher emblem, followed by all 47 paintings in catalogue order. The paintings have no captions, campaign interface or event details.
