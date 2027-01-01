# A Troupe of Wardancers

The opening illustration and building icon stay as they were. The blue and cream strip on the oak ties the other three scenes to the original discovery.

[The reference and prompt ledger](requests.json) records the images supplied directly to each of the nine ImageGen requests, in order. It also records hashes of the inputs, saved originals and game exports. The original troupe image comes from this mod. The other reference paths refer to the locally installed game.

| Building | Event illustration | Building icon |
| --- | --- | --- |
| The Departed Clearing | [Old oak](masters/clearing.png) | [Ribbon](masters/clearing_icon.png) |
| The Last Dance | [The defence](masters/last_dance.png) | [Dancer](masters/last_dance_icon.png) |
| The Glade of Remembrance | [The Glade](masters/glade.png) | [Memorial](masters/glade_icon.png) |

[Loec’s Encore](masters/encore.png) has a separate ability icon. [The spectral dancers](masters/echoes.png) and [Loec’s Last Masque](masters/masque.png) have their own unit cards. The ivory half-mask, wine-red cloth and gold trim identify the living regiment. See [the battle models](../../preview/wardancer_models.py) for the costume geometry, hair and face dye channels and spectral materials. The game supplies the Wardancer bodies, animations and swords at run time.

Run `bash art/wardancers/export.sh` from the repository root with ImageMagick installed. Pass an output directory to check the conversions separately. The preview checks verify the saved masters and exports against the ledger and the packed files. Run `python art/check_full.py` to check the reference hashes against the installed game.
