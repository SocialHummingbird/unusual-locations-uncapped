# Unusual Locations Uncapped · Redraw the campaign artwork

**[First 14 designs released in r2.8](preview/evidence/vanilla-pilot/README.md)** · [Reference choices for every design](art/VANILLA-REFERENCES.md) · [Location stories](LOCATIONS.md) · [r2.7 artwork and in-game checks](preview/evidence/art-overhaul/README.md)

Redraw every location illustration, building icon, custom unit card and static portrait so each looks at home beside the vanilla artwork in the same Warhammer III panel. **Supply appropriate vanilla images directly to the image generator on every call, including every revision.** Use the False Beacon study as the worked example. Judge the result in the game at the size a player sees it.

## What to replace

| Artwork | Original designs | Export | Where to judge it |
| --- | ---: | --- | --- |
| Discoveries, incidents and dilemmas | 70 | 380 × 214 | Campaign event window |
| Unusual Location building icons | 70 | 74 × 74, transparent | Settlement slot and full tooltip |
| Regiments of Renown | 4 | 60 × 130 | Recruitment, army and battle rows |
| Black Grail Knight, Judy, Luna and the Unslain Goat | 4 | 60 × 130 | Garrison, army or battle row as applicable |
| The Unslain Goat’s 2D portrait | 1 | 128 × 128 | Campaign agent and circular porthole |

That makes **149 designs and 151 packed PNGs**. Both the portrait and the Hero card have two paths. Keep the 302 later forms linked to their existing location art. Preserve the 22 skill and equipment icons, models, textures, live 3D portraits, text, gameplay, IDs and save data. Leave the launcher, covers, GitHub front image and collection branding alone.

## How to make each image

1. **Read the location and look at its neighbours.** Check the [in-game story and rules](preview/locations.py), [earlier scene idea](art/LOCATION-BRIEFS.md) and current screenshot. Pick the detail that makes the discovery interesting before a decision or reward is revealed. For units, check the actual model, equipment and faction.
2. **Open the vanilla originals.** Locate the [suggested files](art/VANILLA-REFERENCES.md) in the installed game. Inspect them at native size. Choose the closest match for this UI element, subject and treatment. Name the job of each reference, such as the handling of sea spray, the weight of the ink or the framing of a mounted Hero. Replace a poor match before generating.
3. **Attach the images.** Generate one design at a time. Supply the mod image or current study as the repaint target and both selected vanilla PNGs as separate visual inputs. Identify each by position and role in the prompt. The mod image supplies the subject. The vanilla originals set the style. At least one must come from the exact type of artwork being made. Reattach the originals on every alternate take, correction and final touch-up. A filename in the prompt, a previous turn, a contact sheet, a mod painting or a model screenshot alone cannot satisfy this rule. If a reference is missing or unsuitable, find and inspect a replacement before that call.
4. **Draw an original composition.** Use vanilla to guide the visual decisions. Keep the mod’s own subjects and silhouettes. Never trace, paste, recolour or ship game artwork. Draw each building icon separately from its discovery and the portrait separately from the unit card. Reserve automated processing for export work such as cropping, scaling and transparency. Keep extracted originals and mixed comparison sheets local. Record reusable game paths in the repository.
5. **Compare, correct and compare again.** View the export beside its vanilla references and r2.7 at actual size. Also mix the candidate into an unlabelled row of comparable vanilla images. Identify what gives it away, change that specific feature and recheck in context. Reject a technically sound image if the style still stands out. Keep the strongest version and record why.

### The False Beacon · 01

The harbourmaster swears the light has always stood on that headland. The pilots remember it being on the other one. Let the player notice the lie. One basket burns over the reef. The other stands cold on the distant headland. The ship is still afloat.

Attach **Sea Attrition** and **Reef Attrition** to the discovery repaint. Let the worn ground show through the sails and water. Keep the fire the brightest small accent. Check that both baskets and the intervening rocks survive at 380 × 214. For the slot, attach **Grail Knight Grave** and **Cathayan Caravan** to guide the broken ground marks and open timberwork. The braced post, iron basket and windblown flame must read at 74 × 74.

Repaint both designs from r2.7. The demonstration’s final flame adjustment used the previous study alone. Keep the study as a composition guide for this coast and repeat the correction with direct references. For example, a request to shorten the flame in the discovery must include the latest draft, `all/attrition_sea.png` and `all/wh2_reef_attrition.png` together.

## Prove each style before working through the batches

Start with **14 designs from locations 01, 34, 60 and 68**. Show the False Beacon discovery and icon first. Then add the stranded Steam Tank, Judy and Luna at the inn and the Goat at the altar. These four locations give us four paintings, four icons, two regiments, three character cards and one portrait. Show the comparisons in the actual event, settlement, garrison, recruitment and portrait views before extending a treatment to the rest. Correct failures in that family first. The pilot counts towards the 149.

- **Event art.** Follow the closest campaign incidents for medium, contrast, light and how much detail disappears into the surface. Use the colours and degree of finish those particular examples support. Give the player one telling clue. Keep the joke in the situation.
- **Building icons.** Use vanilla Unusual Location marks for line weight, open cuts, small shadows and irregular contours. Let the UI supply the backing and frame. Compare neighbouring slots, particularly the shrines, artillery and mounted knights. Check that similar locations can be distinguished without their names.
- **Unit cards.** Compare like with like. For a battle machine or monster, check the scale of its gun, jaws or wings against the frame, the depth of the shadows and the movement. For named characters, check how closely the game frames faces, armour and equipment. Use a deliberate crop for each. Keep the identifying detail clear of rank chevrons, health bars and badges.
- **Portrait.** Compose the Goat’s head separately. Match the installed 2D portholes for head angle, light and eye line. Retain the ordinary goat, horns and ill-fitting helmet. Check both the square export and circular mask. A cropped unit card or a live 3D view cannot establish this.

Review each location individually before extending the artwork changes beyond the 14 designs accepted in r2.8. Review each batch against its references and look across batches for repeated poses, interchangeable symbols, one uniform colour wash or drift back towards the r2.7 storybook treatment. For example, the cask at 21 and the powder kegs at 50 share reference material. Can you tell the brewer’s mark from the trailing fuse at a glance in the settlement panel?

## Evidence and acceptance

**Keep a record of the actual generation requests.** Give each attempt a local identifier. Before sending it, check the ordered list of attachments against the inspected originals by SHA-256. Pass that list to the image tool as `referenced_image_paths`. Save the submitted list, roles, game build, pack paths, hashes, prompt, design and parent attempt. Link the returned image to that entry by hash. Keep the decision and the specific correction for a retry. Preserve rejected attempts locally. Link each selected master to the export, packed path or paths, comparison and in-game capture.

Check the records against the installed originals and the actual input lists. Test that a text-only request, a mod-only revision, a wrong-family attachment, a changed file and an unrecorded final edit all fail. Rework any unverified design. Report reference coverage, visual review and technical tests separately. File hashes establish identity. A visual comparison establishes whether the illustration belongs.

1. **Freeze r2.7 before the pilot.** Preserve the [released pack](dist-preview/r2.7/uncapped_unusual_locations.pack), seven source sets, [gallery](workshop/r2.7/preview.html), [release record](workshop/r2.7/release.json) and evidence. The pack SHA-256 is `3cac4a2813be244ffc2969018c6b82dc151315993eeab116e9f02bcd2ddb10ce`. Keep earlier comparisons reproducible and leave the settlement-only pack in `dist/` untouched.
2. **Export and build.** Update the masters, prompts, indexes, overview sheets, export records and source ZIPs. Preserve proportions and genuine icon transparency. Rebuild with [the exporter](art/package.py) and [pack builder](preview/build_preview.py) twice. Require identical builds. Compare decoded pixels and internal paths against r2.7. For a complete redraw against r2.7, expect 150 changed PNGs and the added Hero card path. The two Goat portraits must match, as must the two Goat cards. The other 134 payloads stay byte-identical.
3. **Verify in Immortal Empires.** Use an isolated English single-player setup at 2560 × 1440, 140% and 160% UI scale. Capture every discovery and full starting tooltip at both scales. Revisit shared later forms and dilemmas. Check all eight cards in their applicable panels, all four regiments selected in manual battle with readable stat cards, and the Goat on its own and embedded with 2D portraits enabled. Load a copy of an existing r2.7 save and start, save and reload a fresh campaign using the finished pack. Separate staged evidence from clean runs. Restore the player’s settings and saves.
4. **Retain the checks.** Adapt [art verification](preview/check_art.py), [comparisons](preview/art_review.py), [capture checks](preview/check_captures.py) and [gallery tooling](workshop/preview.py) to use the frozen baseline and a new evidence directory. Run the [expanded](preview/check_preview.py), [settlement](tests/check.py) and [gallery](workshop/check_gallery.py) checks. Resolve missing, mismatched, clipped or stale artwork and repeat the affected checks.
5. **Prepare the review copy.** Refresh the offline gallery and guide with genuine captures. Keep 75 slides. Show the original launcher thumbnail once, first. Pair each of the 70 full tooltips with its discovery. Include the character panels on the slides for 58, 60 and 68. Place each of the four battle screenshots immediately after 33, 34, 63 and 68 respectively. Preserve the separate cover and approved prose. Keep public release as a separate step.

**Done when** every design has a verifiable chain of directly referenced generations, a recorded visual decision against appropriate vanilla neighbours and a working in-game appearance. Deliver the tested pack, review material and a list of any unresolved differences. Do not declare the set finished while a design is missing any of those checks.
