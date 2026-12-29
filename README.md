# Unusual Locations Uncapped

<img align="right" src="workshop/r2/front.png" alt="Unusual Locations Uncapped above the harbour of Lothern" width="265">

The Counting House can only turn up in Marienburg. If a Healer’s Camp gets there first, you can pay to have it demolished and still spend the rest of the campaign waiting for the Counting House. The game remembers that Marienburg has already had its Unusual Location.

**Unusual Locations Uncapped** gives the settlement another chance once the old location has gone. You can keep the camp for as long as it’s useful. If you get rid of it, Marienburg can draw the Counting House or any other Unusual Location it qualifies for.

You can still only have one at a time. Each type keeps its usual campaign limit, and demolishing one neither guarantees a replacement nor gives you another roll. The first opportunity is the next normal placement check.

<br clear="right">

## Immortal Empires

[Steam Workshop](https://steamcommunity.com/sharedfiles/filedetails/?id=3863775991) · [Download r2.10](https://github.com/SocialHummingbird/unusual-locations-uncapped/releases/tag/r2.10) · [Offline gallery](<dist-preview/Unusual Locations Uncapped Workshop preview.zip>) · [Changelog](CHANGELOG.md) · [Release record](workshop/uncapped_unusual_locations.json)

There are **70 new Unusual Locations** to discover in Immortal Empires. Twenty-three of them can turn up in any settlement you own with a free slot, whichever race you’re playing.

From turn 5 onwards, the game sometimes has a second go if it hasn’t placed a location that turn. The original locations get the extra chances too.

Suppose you pull down the Healer’s Camp and get the False Beacon instead. You’ll earn 40% more from Marienburg’s port at the cost of 5 Control in the province. If Wulfrik sails into the adjoining sea region, his army suffers 8% attrition a turn. If you sail out to meet him, so does yours. You’re quite safe in port.

Hover over a building to see what might happen there. The Black Coach counts the blood flasks you’ve filled and the Gnoblar Scrapheap shows the chance of finishing a Scraplauncher this turn.

If you find a Steam Tank stuck in the mud, you can turn it into a blockhouse. Of course, you might have rather more use for a Steam Tank somewhere else.

Tow it out and you can hire The Last Tram to Nuln from the Regiments of Renown panel. You’ll still be able to recruit it if you lose the town.

The same can’t be said of The Locksmith. You can demolish the Clan Moulder Breeding Pits once you’ve hired it, but if it gets killed you’ll have to do without a replacement.

Then there’s the Unslain Goat. Six victories are enough to take it from regimental mascot to General. Whether you want to make a Legendary Hero of it is up to you.

The gallery shows all 70 starting tooltips and the six Regiments of Renown unique to this mod. The [campaign guide](preview/README.md) also gives away the choices you’ll face and how they turn out.

Keep a separate save and leave the mod enabled for that campaign. The mod keeps your existing locations, choices and progress when you upgrade. If you’ve already earned The Emperor’s Wrath, you keep it. If a new location needs a particular event to happen, the mod can only count what it’s recorded.

If you already have Clan Moulder Breeding Pits, you can hire The Locksmith when you load your save. Any Thing-Things you’ve recruited stay in their armies. The Pits no longer supply extra copies.

**Continuing a campaign from r2.8?** Loading your save removes the old training upgrades from Unusual Locations. Your regiments keep their ranks and faction upgrades. The [new training rules](preview/README.md#training-your-troops) apply to new recruits.

Subscribe on Steam or copy the pack and its matching PNG from the GitHub release into the game’s `data` folder and enable the mod in the launcher. Use one copy at a time.

Tested in single-player on the Windows build of Warhammer III 9.0.6 under Proton, on its own and alongside Ambush Uncapped, Corruption Uncapped, Movement Uncapped, Public Order Uncapped and Recruitment Uncapped. Multiplayer and combinations with other mods that change Unusual Locations are untested.

The [Breeding Pits and Locksmith tests](preview/evidence/locksmith/README.md) cover recruitment, battles and existing saves. The [Red Crown review](preview/evidence/red-crown/README.md) shows both tooltip triggers. Earlier reports include the [r2.9 artwork and save checks](preview/evidence/full-art/README.md), [recruitment tests](preview/evidence/native/README.md), the [r2.8 artwork checks](preview/evidence/vanilla-pilot/README.md) for the Goat’s campaign card and the [r2.6 playtest report](preview/evidence/batch-07/README.md) for the campaign checks and outstanding issues, including the army limit shown in the recruitment panel.

## Settlement fix on its own

The [original pack](dist/uncapped_unusual_locations.pack) only changes settlement reuse. Existing saves get the same check when you load them, including settlements where you demolished a location before installing the mod. The changes to the settlement records persist in subsequent saves. Both versions use the same filename. Pick one per campaign.

## How the settlement fix works

The [campaign script](src/script/campaign/mod/uncapped_unusual_locations.lua) checks the settlement records after loading and just before vanilla tries to place a location on each human turn. It registers before CA’s first-tick listeners so the check runs ahead of `MinorCults_FactionBeginTurnPhaseNormal`. Vanilla handles demolition rewards, effects and dilemmas while the original references are still present.

- A live foreign slot manager belonging to `wh3_main_rogue_minor_cults` keeps the settlement occupied. Other foreign buildings do not count.
- Once that manager has gone, the script releases the settlement in `MINOR_CULT_REGIONS` and clears the completed location’s `saved_data.region_key`. Otherwise the next ownership change could find the previous occupant. The old type remains spent.
- Purple Hand hideouts have their own settlement entries. Removing one leaves the others alone. The Peg Street Pawnbroker can have an outstanding event after leaving. Its original region stays available to the event until it finishes or ownership changes.
- In the settlement-only build, the game still controls timing, odds, race and province restrictions, campaign settings and AI eligibility. That build makes no random rolls and replaces no game files.

## Building and checking the settlement fix

The [expanded build and test instructions](preview/README.md#building-and-testing) produce the 70-location Workshop pack. The [archived twenty-location pack](dist-preview/r1/uncapped_unusual_locations.pack) matches the first Workshop release.

Run these commands from this directory with Python 3.14 and Lua 5.1.

```sh
python -B build.py
python -B tests/check.py
```

The test runner reads `data_script.pack` from the default Linux Steam library. Pass the path to that pack as the first argument to `tests/check.py` for another installation. The tests run the packaged mod alongside CA’s location scripts with simulated campaign interfaces. Only the mod’s own Lua file goes into the pack.

See the [campaign check](tests/README.md) for the Marienburg screenshots, test conditions and results.
