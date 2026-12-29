# The Locksmith

The original [Pits discovery](../../preview/evidence/locksmith/160/discovery.png) and [building icon](../../preview/evidence/locksmith/160/pits.png) stay in the mod. The new illustrations cover The Locksmith, Still in Irons, Rejected Grafts, Out of the Pens!, Hold Still-Still! and Twisted Iron.

[The request ledger](requests.json) records the attached inputs in order, generation instructions and checksums of each master and game export. The unit card used the Pits painting for the grasping hand and two Abomination unit cards for the composition. Each ability used two battle icons. The reference files remain in the installed game. The ledger lists their internal paths. Run `python art/check_full.py --verify-local` from the repository root to compare them with the game files.

[The unit builder](../../preview/locksmith.py) generates the curved bars, manacles, chain links and three claws on the existing Hell Pit rig. It references the body from the game. The pack takes the six finished images from `ui/`. Keep the full-size paintings in `masters/`. See [the regiment in battle](../../preview/evidence/locksmith/160/ulu-ror-11.png) and [the ability tooltip](../../preview/evidence/locksmith/clean-battle.webp).
