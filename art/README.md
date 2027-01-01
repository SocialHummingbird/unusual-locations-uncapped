# Unusual Locations Uncapped · Campaign illustrations

[Location briefs](LOCATION-BRIEFS.md) · [Card briefs](../GOAL-ART-OVERHAUL.md#all-eight-cards) · [r2.8 campaign checks](../preview/evidence/vanilla-pilot/README.md) · [r2.7 comparisons](../preview/evidence/art-overhaul/README.md) · [Workshop gallery](../workshop/r2.11/preview.html)

Each location has a discovery painting and a small black woodcut for its building slot. Select a picture in a batch index to see its full-size master. The first seven batches also include nine unit cards, the Unslain Goat’s square portrait, three Magic Standard icons for The Carrion Exchange and the Ledger for The Second Muster. The Goat’s portrait and unit card each appear at two game paths, so the 154 designs below supply 156 PNGs. The pack also contains 15 skill icons and seven other ancillary icons.

[The Locksmith](locksmith/README.md) adds a tenth unit card and five ability icons. The [full-size painting](locksmith/masters/locksmith.png) shows the hand from the Breeding Pits. In the [battle comparison](../preview/evidence/locksmith/pair.webp), The Locksmith is on the left and an ordinary Hell Pit Abomination is on the right.

The [r2.9 campaign checks](../preview/evidence/full-art/README.md) show every discovery and building tooltip at 140% and 160%. Compared with r2.8, 66 locations have new paintings and woodcuts. Of those, the final review replaced 48 paintings, 48 woodcuts and the Black Grail Knight’s card. The other 57 designs passed the same review. The [r2.8 pilot](pilot/README.md) and its gallery are preserved.

The pictures were made for this mod with the built-in OpenAI image generation tool. The [request record](full-requests.json) lists the actual inputs, their roles and the decisions for the redraws. It points to the earlier records for the designs we kept. Each design used two direct visual references from the installed game. Those originals, the comparisons and the discarded studies stay local. The seven archives contain the mod’s own artwork and supporting records.

The [individual reviews](../preview/evidence/location-review/README.md) show the new artwork in game. The [Last Loaf](batch-01/last-loaf-requests.json), [Carrion Exchange](batch-01/carrion-exchange-requests.json), [Crooked Observatory](batch-01/crooked-observatory-requests.json), [Second Muster](batch-01/second-muster-requests.json), [Shrine of Stromfels](batch-01/shrine-of-stromfels-requests.json) and [Gnoblar Scrapheap](batch-01/gnoblar-scrapheap-requests.json) records identify the vanilla images supplied with each request. Run `python -B art/check_location_review.py` to check those references against the installed game and compare the exports with the working pack.

| Locations | Designs | Final prompts | Master and export checksums | Source archive |
| --- | ---: | --- | --- | --- |
| [01–10](batch-01/index.html) | 24 | [Prompts](batch-01/PROMPTS.md) | [Locations](batch-01/exports.json) · [Standards](batch-01/standards.json) · [Ledger](batch-01/ledger.json) | [ZIP](<../dist-preview/Unusual Locations Uncapped - Art 01-10.zip>) |
| [11–20](batch-02/index.html) | 20 | [Prompts](batch-02/PROMPTS.md) | [Files](batch-02/exports.json) | [ZIP](<../dist-preview/Unusual Locations Uncapped - Art 11-20.zip>) |
| [21–30](batch-03/index.html) | 20 | [Prompts](batch-03/PROMPTS.md) | [Files](batch-03/exports.json) | [ZIP](<../dist-preview/Unusual Locations Uncapped - Art 21-30.zip>) |
| [31–40](batch-04/index.html) | 20 | [Prompts](batch-04/PROMPTS.md) | [Files](batch-04/exports.json) | [ZIP](<../dist-preview/Unusual Locations Uncapped - Art 31-40.zip>) |
| [41–47](batch-05/index.html) | 14 | [Prompts](batch-05/PROMPTS.md) | [Files](batch-05/exports.json) | [ZIP](<../dist-preview/Unusual Locations Uncapped - Art 41-47.zip>) |
| [48–60](batch-06/index.html) | 29 | [Prompts](batch-06/PROMPTS.md) | [Files](batch-06/exports.json) | [ZIP](<../dist-preview/Unusual Locations Uncapped - Art 48-60.zip>) |
| [61–70](batch-07/index.html) | 27 | [Prompts](batch-07/PROMPTS.md) | [Files](batch-07/exports.json) | [ZIP](<../dist-preview/Unusual Locations Uncapped - Art 61-70.zip>) |
| [71 · The Wretched Wreck](batch-08/README.md) | 2 | [Prompts and references](batch-08/requests.json) | [Checksums](batch-08/requests.json) | [Painting](batch-08/masters/paintings/wretched_wreck.png) · [Woodcut](batch-08/masters/stamps/wretched_wreck.png) |

The [training and Black Coach review](native-requests.json) records all 34 attempts for the 27 new designs. Each request used two original game images as direct visual inputs. For the three cards, it also used a view of the regiment in battle. The [campaign checks](../preview/evidence/native/README.md) show the results.

## Rebuilding the artwork

Run `python -B art/package.py` from the repository root with ImageMagick 7. Use `--batch 6` or `--batch 7` to refresh one of the sets with cards. Paintings and cards retain their proportions and crop to the frame at the centre. Woodcuts fit inside 66 × 66 on a transparent 74 × 74 canvas. The redraws use the pale cuts in the master to open the ink mask. The existing exporter supplies the single ink colour. The earlier two-colour coin at the Second Muster keeps its own treatment.

The last batch includes the five regiment cards, including the ones unlocked at locations 9, 33 and 34. The Goat’s skills and items keep their original icons. After exporting, follow the [campaign build and verification steps](../preview/README.md#building-and-testing).

Run `python -B art/check_full.py` after building. Add `--verify-local` in the original workspace to check the private request files, original attachments and frozen preview. The [test record](../preview/evidence/full-art/README.md#repeating-the-checks) lists the remaining commands.
