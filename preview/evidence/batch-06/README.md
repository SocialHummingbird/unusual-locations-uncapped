# Locations 48–60 and the garrison lists

[Open the screenshot index](index.html) · [Campaign guide](../../README.md#locations-4860) · [Discovery comparison](odds.md) · [Test goal](../../../GOAL-BATCH-06.md)

## Campaign setup

Warhammer III 9.0.6, English single-player Immortal Empires, 2560 × 1440. The first campaign was the Host of Nagash at the Black Pyramid of Nagash. The extra Reikland regions and the starting sites were staged in disposable test saves. The tests ran with separate game files, user directory, Proton prefix and display. No public files were uploaded.

The staged pack exposed the packaged campaign functions to a separate temporary test listener. The listener could select sites, set counters, ask for a dilemma and read the live game interfaces. The [decision screenshots](choices/) and [nineteen recorded clicks](clicks.txt) show actual campaign responses. The [first pass](branches-initial.txt) includes the original level-one Horror issue. The tests that began at the decision bypassed the wait or the preceding battle.

The [r2.4 state](r24.txt) and [expanded build](upgrade.txt) agree on the six surviving sites, the Plaque decision at three, Kitchen at two and Black Coach at two. The copied r2.4 save has SHA-256 `976cc3952a760a863504462b0d817f24af0d2f0a31e55ff51995980b58bc02f8`. The [Plaque returned on turn two](states/t2-plaque.webp). The [thirteen searches](search.txt) used the real campaign map, temporarily opening each type on turn one and repeating its ordinary validation until the roll succeeded. The last column is the number of calls. This is a test of eligible settlements, not a natural turn-start discovery.

## Provides garrison

The [vanilla reference](states/reference.webp) shows the ordinary panel. The [140% register](rosters-140.tsv) has 95 full tooltips. The [160% register](rosters-160.tsv) has 96, including a comparison with the Guardians asleep. All 79 levels with defenders across 38 locations passed both checks at both scales. Each register line records the displayed names and numbers and the expected unit keys. The final two checks compare the quantities and check that the settlement’s armed citizenry contains at least the required units. The settlement also has ordinary defenders. A [second check](check_rosters.py) reads the English names from the installed localisation, joins the main and land unit records, and compares every name and count to the pack. [Both registers passed](roster-checks.txt).

Warhammer III filters these building entries using the hidden minor cults faction. The pack supplies missing entries in its military grouping. The game renders the rows, counts, unit names and icons. There is no second list, scripted unit row or change to player recruitment permissions for this fix. The 65 older levels keep their garrison records. Fourteen new levels have defenders. In particular the Encampment displays three Battle Pilgrims and a Grail Reliquae, and the Chapel also lists its Grail Knights.

## Campaign observations

The rows below distinguish what was seen in Warhammer III from the [controlled Lua checks](../../../tests/stories.lua). The [nineteen decisions](index.html#decisions) were taken at the Black Pyramid on turn one, with their prerequisites staged. Each answer used a fresh copy of the relevant building in the same disposable campaign. Bonuses from earlier decisions can therefore appear alongside a later reward.

| Site | Observed in the campaign | Further checks |
| --- | --- | --- |
| 48 · Giant | Feeding kept one Giant. Buying a drink took the treasury from 6,000 to 5,500 and applied +20 research. | The Lua tests check the 499 and 500 boundary, expiry setting and movement cleanup. Natural expiry and movement distance remain unverified. |
| 49 · Renderers | The sale took 5,500 to 15,500. Refusal took 15,500 to 13,500 and left the permanent kettles. | The offer was staged. A natural breakout, a complete hunt and regeneration in battle on each side of a province boundary remain unverified. |
| 50 · Cellars | Two Great Cannons were listed and present. The sack and raze [replays](#the-black-tower-of-arkhan) consumed the site and affected the attacking force. | Normal occupation and a subsequent raze are covered by scripts. In battle the exact ammunition totals and a second army reinforcing the attacker remain unverified. |
| 51 · Waystone | Both replacements appeared. A second Waystone in Carroburg reached its [decision on turn two](states/t2-waystone.webp). Shattering it gave +10 Vampiric corruption. | The first build’s one-turn source vanished as the next owner turn started. It now replaces a persistent single source each turn. In the [retest](knight-next.txt), Carroburg had a single +10 Tzeentch source on turn three and a single +10 Khorne source on turn four. Tests cover another draw of the same type and removal. |
| 52 · Market | The lease doubled Dyes, Salt and Wine from three each to six. Sending them away cleared the building. In Marienburg a staged due date gave an item on turn two and kept the next due turn at seven. | The 5, 10, 15 and 25 turn schedule, rates and number of awards are covered by the Lua tests. Trade proceeds and long-term upkeep remain unverified in play. |
| 53 · Gallows | One answer cleared the building. The other added three Cairn Wraiths and two Hexwraiths. | Tests check Control at 49, 50 and 51. Live army movement across the boundary remains unverified. |
| 54 · Hellcannon | Chaining retained the gun. Releasing removed it and created hostile force 956 with a Chaos Lord, three Hellcannons and six Marauders. The force remained tracked on reload. | The defence count and roll cap are scripted checks. Winning the complete recruitment, recovery and rehiring cycle remains unverified. |
| 55 · Anvil | The charter replaced the Anvil and breaking it cleared the slot. | Tests simulate local and global recruitments, eleven local completions, duplicate notifications, permanent upgrades and the upkeep decision. Live transfer and post-demolition unit statistics remain unverified. |
| 56 · Harpies | The roster rose from three to four, five and six Harpies on the staged forms. | The [siege measurements](siege.txt) below show the loss with immunity. The rise after actual successive victories remains unverified. |
| 57 · Door | All three answers worked, including the [third button](choices/door2.webp). Hero 2 went from rank 1 to 6 and gained Beyond the Door. Sealing showed −30 enemy agent action success. Leaving it alone retained the location. | Moving the reward between armies and the near-maximum rank case remain unverified. |
| 58 · Knight | At ten peaceful turns the Knight waited while Nagash stood outside. Garrisoning Nagash and running the same check [raised the challenge](states/challenge.webp). Force 957 had one Bretonnian Lord and one Black Grail Knight. The Knight left the garrison. | The Knight uses a Hero combat profile and a separate Lord leads the army. The [second challenge](knight-next.txt) awarded the Grave after pursuit. Its [two garrison entries](140/58-blackgrave.webp) were checked separately. The blessing and the normal Green Knight summon remain unverified. |
| 59 · Horrors | Teasing left Blue, Pink and Exalted Pink Horrors. Helping gave −100 research and a Hero with Nearly There. The initial wizard-class Hero stayed at rank 1. The installed subtype uses the runesmith class. A [corrected Hero](states/hero-trait.webp) reached 15 and [embedded in Nagash’s army](states/hero-embedded.webp). On turn three [replaying the actual choice](horror-retest.txt) granted a [new rank 15 Hero](states/granted.webp), ID 1492. | The two Heroes in the turn-two record are the original trial and its separately created replacement, IDs 1121 and 1149. The embedded Horror was wounded when the Cellars exploded. Full research expiry, a saturated Hero pool and recovery remain unverified. |
| 60 · Inn | Nightly Control went from −4 to [+5 on turn two](t2.txt) to [+9 on turn three](t3.txt). A [reload](suite-reload.txt) retained +9. Judy and Luna entered the battle on foot. | The recorded region GDP did not change immediately when either the Knight or inn was placed. The database targets provincial building income. Their net contributions to the treasury remain unverified. |

## Battle of the Black Pyramid

The Knight’s force besieged the settlement. For the caster test the Knight’s location was deliberately replaced with the inn after spawning his force. Nagash sallied out on turn three with the [garrison reinforcing](battle.txt). This let us test all three custom units in one fight. It also cancelled the Knight’s hunt, so the [manual victory](states/result.webp) was not a test of awarding the Grave.

[Judy and Luna](states/pair.webp) were separate from the [Black Grail Knight](states/black-knight.webp). The Knight showed Unbreakable and his own unit name. The army treated Luna as the acting commander, displaying “Infernal Legions” in the battle panel. Her building row still reads Luna. The models use custom combinations of installed parts. The exact requested colours and book prop have not been confirmed.

The original spell records required skill unlocks. The two defenders now have their own four-spell groups, retaining the installed casting costs, targets and phases. The campaign was reloaded with Ambush Uncapped, Corruption Uncapped and Public Order Uncapped as well as the test listener. In the second fight [Harmonic Convergence](states/cast-result.webp) increased Judy’s attack from 34 to 58 and defence from 22 to 46. The first correction listed the spells twice on the unit card. A further replay verified one set of four on each [Heavens](states/judy-final.webp) and [Slaanesh](states/luna-final.webp) card. Individual casts of the other seven spells remain unverified.

In another replay the [autoresolved defence](states/auto-victory.webp) also succeeded. For the [second challenge](states/knight-active.webp) the turn counter was set to nine and the usual turn check created force 1173. Its Lord escaped the [first win](states/knight-victory.webp) with one unit remaining. The location correctly stayed at the challenge stage. With movement refreshed for the test, Nagash [pursued the survivor](states/knight-pursuit.webp), [destroyed the force](states/knight-final.webp) and received [The Last Crossing](states/last-crossing.webp). The game changed the site to the Black Grail Knight’s Grave and retired that hunt only. The other Hellcannon force remained tracked.

On turn four, force 957 from the earlier challenge besieged the Black Pyramid again. To isolate Harpy damage I restored the besieger to full strength and called the packaged start-of-turn function against the live faction. Without a Roost he remained at 100%. With three Harpies he fell to 92.01%. Replenishing him and applying a bundle with `wh3_main_effect_force_army_campaign_attrition_all_immunity_hidden` gave the same 92.01%. The nearby Chaos army was not besieging the settlement. All ten of its unit strengths were unchanged. These [comparisons](siege.txt) use a staged call and the actual armies. The test did not wait for three separate end turns.

## The Black Tower of Arkhan

On turn four I put the Cellars in an enemy settlement so I could make the occupation decision. The Rakaph Dynasty’s garrison went from eleven units to thirteen. Its [ammunition bundle](siege.txt) was present. The [initial prediction](states/powder-initial.webp) was a defeat. I added eight Morghast Harbingers to Nagash’s army and set the two groups of defenders to 40% strength. Both tests then used the same [siege](states/powder-before.webp), turn and autoresolve. The disposable siege save has SHA-256 `f9a6dbf610fcb877ade7122d20e55939323f9d0d2fef90ea6eb3a37781498996`. Ambush, Corruption and Public Order Uncapped were enabled throughout.

* [Sack](states/powder-sack.webp). The [first run](powder.txt) exposed a problem. The game downgraded the cavalry building after the explosion and it emerged at 100% health. The mod now damages the surviving building levels after the downgrade. In the [retest](powder-retest.txt) the lower cavalry building had 50% health, the main settlement building was at zero and the Cellars were gone. All 20 units lost about 25 percentage points of strength, including Nagash at 81.8% before the blast and 56.8% afterwards.
* [Raze](states/powder-raze.webp). The [campaign report](raze.txt) shows the town in ruins, force 1 gone, no replacement field army and no second charge. The game wounded both [Nagash](states/powder-ruins.webp) and the [rank 15 Horror](states/powder-wounded.webp). The [reload](states/ruins-after-reload.webp) confirmed that the settlement was still abandoned, force 1 was absent, the Lord was wounded, the other hunt was still tracked and the rift kept its Khorne draw.

## Ordinary play with the final pack

The [launch and file checks](solo.txt) list one mod. The loaded file compared byte for byte with the delivered pack. The separate test listener and the three companion packs were removed. Although the startup argument requested the Empire, the game opened a [fresh Host of Nagash campaign](states/clean-fresh.webp). I used the faction the game actually loaded. The [quickload](states/clean-reload.webp) retained turn one, the treasury of 6,000 and the Black Pyramid. This run had no test controls, modified chances or campaign commands.

The game advanced through [turn two](states/clean-turn-2.webp), [turn five](states/clean-turn-5.webp) and [turn ten](states/clean-turn-10.webp). The four earliest worldwide discoveries can first appear on turn five. The settlement had [no location on turn twelve](states/clean-turn-12.webp). Nagash lost to [the Bloody Handz](states/clean-bloody-handz.webp) but [retained the settlement](states/clean-turn-13.webp). The [siege](states/clean-siege.webp) ended with the [loss of the capital](states/clean-conclusion.webp) after [turn eighteen](states/clean-turn-18.webp).

**Unverified in ordinary play** — no unforced discovery appeared during those 14 eligible turn starts. One campaign with a single settlement gives too small a sample to estimate frequency. The positive placement checks and all 19 dilemma outcomes above came from staged tests.

## What the tests covered

The 13 staged searches used the normal valid-region and roll checks, with the start-turn restrictions lifted for that pass. The [comparison](odds.md) uses fixed conditions, independent rolls and the recorded [inputs](rolls.tsv). At turn 40 a search in Zanbaijin has 21 eligible types instead of eight. The estimated mean wait is 12.86 turns, down from 24.96. The chance of finding one of those original eight falls from 4.006% to 2.964% per turn.

The r2.4 upgrade covered live sites, counters and a pending choice. Reload tests on the expanded build covered an active hunt, rewards, a changing story, the rift and the aftermath of the explosion. I did not verify every combination on a single r2.4 save. The [companion builds](companions.txt) were active during the second scale pass, spell, battle and siege retests. Both scales were tested as the Host of Nagash. The comparisons do not establish that every native owner uses the same unit details. Testing every unit’s hover panel, every spell, all reward expiries or the full range of faction-specific recruitment restrictions remains outstanding. The campaign guide records the game rules. The observations above mark which have been measured in play.

## Local build

The [preview pack](../../../dist-preview/uncapped_unusual_locations.pack) is 11,853,075 bytes. Its SHA-256 is `7d0383d2e0db7997141d81c791c06a5510fedc875371d8b160e331a993f8887b`. Two independent builds compared equal byte for byte. The [check output](build.txt) includes 310 preview checks and 17 checks of the standalone settlement fix. The packed tables include 60 discoveries, 293 later forms and 31 locations with dilemmas. The checker compares artwork with its source and looks for test code in the delivery script.

The [file hashes](sha256.txt) cover the pack, [art archive](<../../../dist-preview/Unusual Locations Uncapped - Art 48-60.zip>), [r2.4 pack](../../../dist-preview/r2.4/uncapped_unusual_locations.pack) and the preserved r2.4 Workshop archive. [Release metadata](../../../workshop/r2.4/release.json) is also preserved. The [original campaign paintings and icons](../../../art/batch-06/index.html) are separate from the in-game captures.

Re-run the [standard build checks](../../README.md#building-and-testing) from the repository root. The following commands check the recorded garrisons against the pack and installed English text, regenerate the offline index and verify the four delivery and archive files.

```sh
python -B preview/evidence/batch-06/check_rosters.py
python -B preview/evidence/batch-06/gallery.py
sha256sum -c preview/evidence/batch-06/sha256.txt
```

## Workshop gallery for r2.5

The [Workshop gallery](../../../workshop/r2.5/preview.html) opens with the launcher PNG. The next 60 images show the starting buildings in catalogue order. I staged the sites on a disposable campaign save and moved the camera for each shot. The scenery illustrates the location and does not establish where it can appear. Only the building icon and full in-game tooltip are shown against the map.

The [captured text](workshop-tooltips.txt) includes the starting counters, event warnings and all 23 starting garrisons. Later forms appear in the [test gallery](index.html). The [offline checks](workshop-gallery.txt) cover both the repository page and the extracted ZIP.
