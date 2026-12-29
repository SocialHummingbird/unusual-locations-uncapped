# What a real faction upgrade costs

These checks used the same Immortal Empires starting saves in one isolated profile on the same installation. The first run enabled Unusual Locations Uncapped. The second also enabled **Recruitment Uncapped 11483d90246b**, with **two local reservations**, Conditioning off and no ranks spent. The comparison uses the stock campaign panels. A diagnostic pack staged the buildings, resources, unlocks and local capacity and recorded the resulting orders and unit records. It did not supply any of the regiments compared below. The two new regiments in each row were ordered through the local recruitment panel, in the same wave, under the same Lord. The site came into effect between orders. The left unit had no location training.

| Campaign and check | Ordinary local order | Location only | Recruitment only | Both |
| --- | --- | --- | --- | --- |
| Grimgor · Orc Boyz (Spears), Leadership | 9207 · 65 | 9208 · 75 | 9195 · 65 | 9196 · 75 |
| Padded Shields, then Betta Blades | 20, 60 Scrap | 20, 60 | 20, 60 | 20, 60 |
| Durthu · Dryads, armour before, Birch, Oak | 9242 · 60, 60, 80 | 9243 · 84, 84, 104 | 9187 · 60, 60, 80 | 9188 · 84, 84, 104 |
| Throt · Clanrats (Shields), Leadership | 9223 · 45 | 9224 · 55 | 9243 · 45 | 9244 · 55 |
| Actual first and second instability calls while stable | 5%, 10% | 5%, 10% | **10%, 30%** | **10%, 30%** |
| Bhashiva · Jade Warriors, armour before, Tigress, Emperor | 10153 · 70, 70, 90 | 10154 · 94, 94, 114 | 10134 · 70, 70, 90 | 10135 · 94, 94, 114 |
| Extra purchase records before the first upgrade | 0 | 0 | 1 equipment record | 1 equipment record |

“Recruitment only” in the table means the first order in a campaign with both mods but without a training site. An additional Clan Moulder campaign disabled Unusual Locations altogether. The elevated instability roll persisted there.

## Greenskin Scrap

Place two orders for shielded Orc spears at the Eagle Eyries, thawing the Mammoth between them. Give the faction 250 Scrap and buy Padded Shields separately. The balance went **250 → 230 → 210** in both runs. Unlock Spoilz of War and buy Betta Blades for both. The panel charged **120** and left **90**. Untouched units 663 and 664 still offered 20 and 30. With two reserved slots WH3’s underlying purchase query returned 50 and then 90, because it counted the equipment record. Recruitment Uncapped’s button displayed and charged 20 and 60. No cost adjustment runs in Unusual Locations.

[Ordinary log](logs/grn-alone.log) · [Combined log](logs/grn-ru.log) · [First offer](races/grn-base-shields.webp) · [Trained offer](races/grn-thaw-shields.webp) · [Combined price](races/grn-ru-thaw-offer.webp) · [Second purchase](races/grn-ru-both-blades.webp) · [Badges](races/grn-ru-badges.webp)

## Wood Elf Aspects

At the Waterfall Palace, uncover the Shaggoth between the two Dryad orders. Select both in Durthu’s Aspects panel. Buy Birch and replace it with Oak. The two purchases each cost 300 gold for the pair. The balances went 51,427 → 51,127 → 50,827 and 51,339 → 51,039 → 50,739. The units kept their 24-point difference after the building was removed. In each run the check also walked eight AI garrisons in the Wood Elf factions that use the vanilla random Aspect selection. Of 73 units in the first run and 75 in the second, none had an Unusual Locations purchase available. The combined raw list still contains Recruitment Uncapped’s own records.

[Ordinary log](logs/wef-alone.log) · [Combined log](logs/wef-ru.log) · [Before](races/wef-none.webp) · [Birch](races/wef-birch.webp) · [Oak](races/wef-oak.webp) · [Oak with both mods](races/wef-ru-oak.webp) · [104 armour after removal](races/wef-ru-retained.webp)

## Flesh Laboratory

Recruit at Hell Pit. Thaw the Mammoth between orders. Buy the carapace for 25 Mutagen each, then Stalker Senses for another 25 each. Both pairs went from 25 to 45 armour and **100 → 75 → 50 → 25 → 0 Mutagen**. Neither pair became unstable. In both runs the UI showed 10%, 20% and 30% at zero, one and two real augments. The result above comes from the actual argument WH3 passed to its random number generator.

The diagnostic callback recorded the argument and passed it to the original random function exactly once. In the installed game's `script/campaign/wh2_dlc16_flesh_lab.lua`, the loop starting at line 344 tests the purchased augment’s type on each iteration and counts the entire purchased list. The first two counts are halved before line 406. With one Recruitment equipment record, a first mutation therefore uses two and a second uses three. Both original untrained Clanrats, 468 and 470, still requested 5% in the combined run.

With **Recruitment Uncapped alone**, fresh local units 9202 and 9203 each requested 10%. The first became unstable and its next purchase took the separate 50% branch at line 363. Untreated 468 requested 5%. No changes were made to Recruitment Uncapped, the laboratory listener or its random outcomes. The native Mammoth bonus no longer contributes a purchase in any configuration.

[Ordinary log](logs/skv-alone.log) · [Combined log](logs/skv-ru.log) · [Recruitment alone](logs/skv-only.log) · [Enabled packs](logs/skv-only-list.txt) · [Badge](races/skv-thaw-badge.webp) · [With both mods](races/skv-ru-thaw-badge.webp) · [Instability in the independent control](races/skv-only-army.webp)

## Shang-Yang insignias

At the Vale of Titans, use a tier two armoury and unlock Jade Warriors and the three Jade infantry insignias. Give the faction three of each, and enough Iron Favour to use the panel. Uncover the Shaggoth between orders. Equip Desert Tigress separately on each, then exchange it for Celestial Emperor. The three balances went **3/3/3 → 1/3/3 → 3/1/3**. Replacing a badge returned its original. Iron Favour completed a mission worth 500 gold. Equipping the badges cost insignias only.

Attack went 24 → 30 → 24. Defence went 34 → 30 → 40, or 35 → 31 → 41 with two slots reserved. Each regiment had one genuine insignia at the end and the previously trained unit kept all 24 points of armour.

[Ordinary log](logs/cth-alone.log) · [Ordinary reload](logs/cth-solo-reload.log) · [Combined log](logs/cth-ru.log) · [Combined reload](logs/cth-ru-reload.log) · [Tigress](races/cth-ribs-tiger-bought.webp) · [Emperor](races/cth-ribs-emperor-bought.webp) · [Reload](races/cth-reload.webp) · [Combined reload](races/cth-ru-reload.webp)
