# Unusual Locations Uncapped · Campaign illustrations

[Location briefs](LOCATION-BRIEFS.md) · [Card briefs](../GOAL-ART-OVERHAUL.md#all-eight-cards) · [r2.8 campaign checks](../preview/evidence/vanilla-pilot/README.md) · [r2.7 comparisons](../preview/evidence/art-overhaul/README.md) · [Workshop gallery](../workshop/r2.8/preview.html)

Each location has a discovery painting and a small black woodcut for its building slot. Select a picture in a batch index to see its full-size master. The eight cards have their own portrait compositions. The Unslain Goat also has a separate square portrait. The Goat’s portrait and unit card each appear at two game paths, bringing the total to 151 packed PNGs from 149 originals.

The originals were made for this mod with the built-in OpenAI image generation tool. The prompts below are the final prompts used for each design. For the [14 designs updated in r2.8](pilot/README.md), each generation used two vanilla images from the installed game as direct visual references. Only the original mod artwork is packed.

| Locations | Designs | Final prompts | Master and export checksums | Source archive |
| --- | ---: | --- | --- | --- |
| [01–10](batch-01/index.html) | 20 | [Prompts](batch-01/PROMPTS.md) | [Files](batch-01/exports.json) | [ZIP](<../dist-preview/Unusual Locations Uncapped - Art 01-10.zip>) |
| [11–20](batch-02/index.html) | 20 | [Prompts](batch-02/PROMPTS.md) | [Files](batch-02/exports.json) | [ZIP](<../dist-preview/Unusual Locations Uncapped - Art 11-20.zip>) |
| [21–30](batch-03/index.html) | 20 | [Prompts](batch-03/PROMPTS.md) | [Files](batch-03/exports.json) | [ZIP](<../dist-preview/Unusual Locations Uncapped - Art 21-30.zip>) |
| [31–40](batch-04/index.html) | 20 | [Prompts](batch-04/PROMPTS.md) | [Files](batch-04/exports.json) | [ZIP](<../dist-preview/Unusual Locations Uncapped - Art 31-40.zip>) |
| [41–47](batch-05/index.html) | 14 | [Prompts](batch-05/PROMPTS.md) | [Files](batch-05/exports.json) | [ZIP](<../dist-preview/Unusual Locations Uncapped - Art 41-47.zip>) |
| [48–60](batch-06/index.html) | 29 | [Prompts](batch-06/PROMPTS.md) | [Files](batch-06/exports.json) | [ZIP](<../dist-preview/Unusual Locations Uncapped - Art 48-60.zip>) |
| [61–70](batch-07/index.html) | 26 | [Prompts](batch-07/PROMPTS.md) | [Files](batch-07/exports.json) | [ZIP](<../dist-preview/Unusual Locations Uncapped - Art 61-70.zip>) |

## Rebuilding the artwork

Run `python -B art/package.py` from the repository root with ImageMagick 7. Use `--batch 6` or `--batch 7` to refresh one of the sets with cards. Each export scales the complete composition proportionally to cover the target frame, then trims the surplus at the centre. The icons use the original alpha mask and keep a transparent margin.

The last batch includes the four regiment cards, including the ones unlocked at locations 33 and 34. The Goat’s skills and items keep their original icons. After exporting, follow the [campaign build and verification steps](../preview/README.md#building-and-testing).
