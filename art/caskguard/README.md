# The Caskguard

The [unit card](masters/caskguard.png) shows the Ranger with his crossbow, green hood and red cloak. The [ability icon](masters/round.png) shows two tankards meeting over a splash of ale.

The [ImageGen record](requests.json) lists the three game images supplied directly with each request, their hashes, the full prompt and the hashes of both the painting and the final PNG. The original game images stay in the installed game. The card uses the same 60 × 130 frame as Bugman’s Rangers. The ability uses a transparent 59 × 59 icon.

The [battle models](../../preview/caskguard_models.py) use the game’s Ranger bodies, axes, crossbows and animations. The mod supplies the shield with its bearded brewer, the small keg, the tankard, the trim on the cloak and the regiment’s colours.

From the repository root, run `bash art/caskguard/export.sh` to regenerate the two game images using ImageMagick. An optional directory argument sends the exports to a separate folder. Run `python -B art/check_full.py` after rebuilding the pack to check the references and the two exports against the original hashes.
