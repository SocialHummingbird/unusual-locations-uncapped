# A Garden of Morr

Immortal Empires · 29 December 2026 · [Campaign measurements](measurements.tsv)

| UI scale | Reikland discovery | Reikland building | Raise Dead detail | Sylvania discovery | Sylvania building |
| --- | --- | --- | --- | --- | --- |
| 140% | [Altdorf](140/discovery.png) | [Knights of Morr](140/garden.png) | [Eye](140/detail.png) | [Castle Drakenhof](140/discovery-crypt.png) | [Grave Guard](140/crypt.png) |
| 160% | [Altdorf](160/discovery.png) | [Knights of Morr](160/garden.png) | [Eye](160/detail.png) | [Castle Drakenhof](160/discovery-crypt.png) | [Grave Guard](160/crypt.png) |

Both discoveries fit without scrolling. The building descriptions, painting, icon and garrison records are unchanged. The two versions use the game’s existing Vampiric corruption effects. Both point to the same building contribution, and the game colours each bonus green. The Counts’ three diplomacy penalties use dedicated records with the original subculture targets and settlement owner scope. Their priorities put them below the two corruption bonuses.

## Saves and demolition

The test used isolated copies of the game and campaign profile. A separate test script placed the slot and called the normal creation callback on turn 1. It also triggered the discovery for the screenshots. The owner determined the building. Automated tests cover the turn 5 start, eligible factions and regions, and single shared 5% roll. We did not wait for a random discovery.

At 160% we loaded saves made with the previous local preview, which included the Caverns and Roost changes. At 140% we placed each Garden in a campaign without an existing Garden. The saved and newly placed buildings gave the same bonuses and defenders.

* **Altdorf** had 16 defenders before placement. One unit of Knights of Morr took that to 17. The local contribution to Vampiric corruption from buildings fell from −2 to −12. [Removing the Garden](160/price-garden.png) took the treasury from 67,000 to 66,375 and restored the original garrison and corruption contribution.
* **Castle Drakenhof** already had two units of Grave Guard. The Garden took that to five and the whole garrison from 16 to 19. The local building contribution went from +2 to +6. Diplomatic modifiers went from 0 to −10 for each of the Empire, Bretonnia and Kislev. [Removal](160/price-crypt.png) took the treasury from 7,081 to 6,456, returned the garrison to 16, restored +2 and cleared all three penalties. The adjacent province line uses the unchanged +1 spread effect. Neighbouring provinces can have other sources of corruption.

The Counts’ provincial pool started at 500 Corpses. On turn 2 it reached 800, with 100 recorded under `vmp_provincial_actions` and 200 under `technology`. Removing the Garden left the 800 intact. On turn 3 the pool reached 1,000. Technology added 200 and the Garden’s contribution was zero.

## The Moot

In a separate placement in Stirland’s settlement, Vlad’s [Raise Dead button](160/blocked.png) was disabled. Pressing 5 left the panel closed. The Regiments of Renown button remained enabled. The test used a scripted teleport for positioning, then an ordinary campaign move to trigger the movement listener. Teleporting alone did not refresh the restriction on entry or exit.

We put 500 Corpses in Vlad’s provincial pool and staged [an ambush against Averland](160/battle.webp). The game’s individual casualty entries summed to 356 Corpses. The Garden reduced the amount available for distribution to zero. After the [autoresolved victory](160/victory.webp) the pool still held 500. Back in Castle Drakenhof’s region, [Raise Dead opened again](160/restored.webp).

## Other owners and visitors

In the 140% campaign the Counts’ contribution to Vampiric corruption spread in Southern Sylvania went from +1 to 0 on removal. This measures the source of the spread, before other modifiers in neighbouring provinces.

Staging the Garden in Couronne and Kislev gave each a unit of Knights of Morr and reduced the contribution to Vampiric corruption from buildings by 10. Luthor Harkon was present in Couronne when the priests arrived. His AI army gained the Raise Dead cost penalty of 1,000,000 and lost it when we removed the slot. The [AI safeguard](../batch-02/README.md#the-garden-and-raise-dead) may be bypassed by free recruitment. The live player button test used Vlad. The Lua tests cover both player buttons.

## Builds tested

* Previous local preview SHA-256 `f8b734f9acd08846cd89bd63b9d3154ebe366ae1b3f981534562bbcfe5e589e5`
* Garden preview SHA-256 `b543cad32cf0e77b6aea2cdfc4972a8653494d10d65c5585e192bc060c4cc087`

Only the building effects, their subculture links, effect records and English localisation differ between those two packs. The packaged campaign script is byte-for-byte identical.
