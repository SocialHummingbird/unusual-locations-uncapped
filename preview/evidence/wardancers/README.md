# A Troupe of Wardancers

These are single-player Immortal Empires tests of location 20. The saves, diagnostic pack, simulated warnings and battle controls stayed in a separate test profile. The player pack contains the campaign rules, battle listener, data and artwork. It contains no test controls.

**Can the garrison win?** On Normal difficulty, the final preview gave two Valiant Defeats and a [Pyrrhic Victory](140/third-win.webp) in three attempts at the same staged siege. [694 of the 1,552 defenders survived](140/third-tally.webp). Both attacking armies fought together and lost all 3,448 soldiers. The full siege record below includes the [original timing issue](#can-the-garrison-win-on-its-own), the [fix](#ending-the-dance) and [the winning deployment](#spending-all-the-starting-supplies).

## Local gallery

The screenshots below contain the outcomes. The [offline gallery builder](../../../workshop/wardancers_gallery.py) puts the launcher emblem first. The four buildings appear together, with the regiment immediately after the Glade. Run `python -B workshop/wardancers_gallery.py` from the repository root to rebuild the review in `dist-preview/location-review/20-wardancers-gallery`.

| Immortal Empires at 2560 × 1440 | 140% | 160% |
| --- | --- | --- |
| Discovery | [Incident](140/discovery.png) | [Incident](160/discovery.png) |
| A Troupe of Wardancers | [Building](140/dancers.png) | [Building](160/dancers.png) |
| An Empty Clearing | [Incident](140/departure.png) | [Incident](160/departure.png) |
| The Departed Clearing | [Building](140/clearing.png) | [Building](160/clearing.png) |
| The warning at Altdorf | [Incident](140/warning-chaos.png) | [Incident](160/warning-chaos.png) |
| The Last Dance | [Five turns](140/last-five.png) · [Defend](140/last-zero.png) | [Five turns](160/last-five.png) · [Defend](160/last-zero.png) |
| The Last Step | [Incident](140/last-step.png) | [Incident](160/last-step.png) |
| The Glade of Remembrance | [Building](140/glade.png) · [Details](140/glade-detail1.png) | [Building](160/glade.png) · [Details](160/glade-detail1.png) |
| Loec’s Last Masque | [Battle card](140/ulu-ror-20.png) | [Battle card](160/ulu-ror-20.png) |
| Recruitment | [Panel](140/recruitment.webp) | [Panel](160/recruitment.webp) |
| Altdorf under attack | [Undead](140/assault-nagash.webp) | [Warriors of Chaos and Daemons](160/assault-chaos.webp) |
| Loec’s Encore | [Summon](140/summon.webp) | [Summon](160/summon.webp) |
| The Captivating Dance | [Aura](140/aura.webp) | [Aura](160/aura.webp) |
| Ordinary, regimental and spectral Wardancers | [Battlefield](140/three.webp) | [Battlefield](160/three.webp) |

## Finding the troupe and bringing it back

The [discovery test](tests/eligibility.txt) ran the game's search against real campaign regions. The test gave Reikland two eligible settlements, Laurelorn Forest and Mordheim. Altdorf itself failed the geography test. The probe placed the troupe there separately for the siege tests. The search rejected turn 9 and occupied slots. On turn 10 the probe sampled the search repeatedly. Each attempt made one 8% roll, with a choice between vacant regions only after success. With one slot occupied, only the remaining region was selected. The log includes the six eligible subcultures.

The [campaign record](tests/cycle.txt) follows a troupe saved on turn 1 with the earlier pack. It was still present on turn 8. For these tests a separate script staged small attacks, suppressed most unrelated AI turns and controlled the result of the 1% roll.

* After [the first battle](140/first-defence.webp) the [troupe departed](140/departure.png), leaving a [clearing](140/clearing.png) with one unit of Dryads. The garrison went from 18 to 17 units. Karl Franz lost his +40% regional ambush defence bonus. A forced miss on turn 9 kept the clearing. A repeated turn callback made no further roll.
* Replaying that turn with a successful roll [brought back the troupe](140/return.png). A [second defence](140/second-defence.webp) left the clearing again. A second successful roll restored all 18 defenders and the bonus on turn 10.

## When the warning arrives

The [incident log](tests/incidents.txt) records [The Council of Thirteen](140/warning-skaven.png), [Chaos Stirs](140/warning-chaos.png) and [Deathly Silent](140/warning-nagash.png) triggered with the game's incident keys. The [warning tests](tests/warnings.txt) also dispatched the opening callbacks directly to exercise each scenario from the opposite starting building. Between independent cases the test script reset the site and recorded warning history. It shortened the countdown for the Skaven and Undead tests.

* A guaranteed 1% success and Chaos Stirs arrived together on turn 10. The Last Dance replaced the clearing. There was no extra return incident.
* A later or repeated warning left the original target and deadline intact. A prior warning, a follow-up and an ordinary crisis warning did not start the event. The [hint disappeared](140/disabled.png) when the test set the allowed scenario count to zero. The same eligibility check returned false when the sole episode had finished.
* Removing the lead army before it could attack also removed the second army, the defences and the location. The 16 ordinary units remained. The faction got neither reward.
* A separate [deployment check](tests/siege-blocked.txt) ran the mobilisation function against Altdorf while an unrelated Chaos Lord was besieging it. The site waited without creating another pair. The scripted test covers resuming after the siege ends and cancelling after three blocked spawn attempts.

The two details on the building explain [how the summon works](140/last-five-detail1.png) and [what demolition means](140/last-five-detail2.png). The player learns about the permanent rewards after winning.

## The defence of Altdorf

The [first experiment](prototype/forces.txt) put two test armies of 20 units into [one assault](prototype/initial-assault.webp). Declaring war at spawn also let them reinforce an unrelated field battle first. The mod now waits until the attackers’ own turn to declare war and order the assault. The campaign test used the full Warriors of Chaos and Daemon rosters.

* Reikland loaded a [waiting troupe](tests/countdown.txt) saved with the preceding preview. The opening Chaos incident was triggered on turn 1. Five normal turn changes brought the countdown to zero on turn 6. The [five-turn](160/last-five.png), [four-turn](160/last-four.png), [one-turn](160/last-one.png) and [defence](160/last-zero.png) cards all refer to the original deadline.
* [Both attackers](160/assault-chaos.webp) joined the same settlement battle. The [campaign record](tests/chaos-result.txt) identifies the two Lords and both 20-unit forces before and after combat. [Deployment](160/deployment.webp) began with 3,000 supplies, up from 1,000. The Wardancers had 48 melee defence and 85 leadership instead of 38 and 70. Waywatchers carried 36 ammunition instead of 24.
* The settlement had 16 ordinary defenders before the event. The game fitted ten of these and all ten Last Dance defenders into the 20-unit garrison. Even a direct test grant to the garrison commander left it at 20. Five Halberdiers and one Swordsmen unit sat out. All 16 original units appeared again alongside two Wardancers and two Dryads in the Glade.
* The test used [ground targeting](160/target.webp), spent a charge of [all six abilities](160/spells-complete.webp) and let [both reinforcing armies](160/reinforcements.webp) arrive. The deployed totals reached 40 attackers and 29 defenders. The six counters stayed at 2, 2, 0, 0, 0 and 1 for Shield of Thorns, Earth Blood, Storm of Renewal, Loec’s Encore, Dance of Despair and The Dwellers Below respectively.
* This [manual victory](160/chaos-won.webp) was assisted. The test moved units to known distances and removed the remaining attackers after measurements. It checks battle resolution, rewards and cleanup. [The Last Step](160/last-step.png) fired once, the defence effects ended and the permanent faction effect appeared. The player then spent 1,200 gold on the rank 9 regiment.

## The Captivating Dance

The engine showed the melee condition on the card but could still apply the penalties out of combat. The [battle listener](../../encore.lua) switches the ability on and off when contact changes. The engine calculates range, allegiance and the three stat effects.

The [contact test](tests/chaos-contact.txt) ran the listener in a live siege using the diagnostic script before it was included in the pack. The cast began at 18.6 seconds with 12 Winds available and 68 in reserve. After all six casts the combined amount was still 80. A one-second cast was followed by 60 seconds on the battlefield. The last 98 spirits disappeared between 79.6 and 79.8 seconds.

| Sample | Melee defence | Leadership | Speed |
| --- | --- | --- | --- |
| Enemy 26.91 m away, in combat | −12 | −10 | 35 to 24.5 |
| Enemy 28.57 m away, in combat | −12 | −10 | 35 to 24.5 |
| Enemy 37.41 m away | Unchanged | Unchanged | Unchanged |
| Friendly unit 24.09 m away | Unchanged | Unchanged | Unchanged |

The same targets lost the penalties on disengagement and regained them on contact. Distances use the centres of moving formations. The tooltip rounds the speed change to −11. The stat itself reads 24.5, a 30% reduction.

### A second siege after victory

Reikland reloaded with the regiment already hired. The [normal exchange panel](140/exchange-masque.webp) moved unit 13644 from Karl Franz to Rupert Braun. Its rank stayed at 9. The [recruitment panel](140/owned.webp) refused another copy. Rupert entered Altdorf with his three units, alongside the 20-unit garrison and Karl Franz’s nine reinforcements. See the [campaign record](tests/masque-transfer.txt) and [deployment panel](140/glade-defence.webp).

In this siege the pack itself ran the contact check. The [battle record](tests/glade-battle.txt) tracks the test from deployment to the arrival of [all 32 defending units](140/glade-all.webp). The UI offered one [Loec’s Encore](140/encore-info.webp) and one Storm of Renewal. The other spells and stat bonuses had gone. The reinforcing Mortar had 22 ammunition again. Both abilities were used once.

The [aura](140/aura.webp) changed a Marauder unit’s melee defence from 28 to 16 and speed from 35 to 24.5. Ordinary Wardancers 23.6 metres away had no penalty. A Chaos Lord 24.7 metres away had no penalty while the spirits stood idle. After contact at 25.1 metres he lost 12 melee defence, 10 leadership and 30% speed. The effect was present at 29.8 metres and absent at 31.8 metres on approach. It could persist at a reported centre distance of 33.6 metres on withdrawal. In this run the test killed the summon early. All three penalties disappeared and no second charge became available.

## What cancels the defence

Reikland reloaded on turn 3 with [three turns to prepare](160/last-three.png). Two small test forces [attacked Grunburg](160/other-town.webp) in the same province. Its seven defenders had no Last Dance spells. [Losing Grunburg](160/other-town-result.webp) left Altdorf’s defence intact. On turn 4 there were [two turns left](160/last-two.png).

The player then [paid 375 gold](160/cancel-dance.png) to demolish The Last Dance. The [campaign log](tests/mid-countdown.txt) shows the return of all 16 ordinary defenders and the loss of the local bonuses. When turn 6 arrived, there was no invasion, Glade, regiment pool or faction reward.

In a separate case the test placed a fresh clearing, reset warning history and started the game’s Chaos Invasion episode manually on turn 6. The game issued [Chaos Stirs](160/native-chaos.webp) and the mod issued [one warning](160/warning-chaos.png). The [episode log](tests/opening.txt) shows a turn 11 deadline. Transferring Altdorf to Middenland during preparation removed the building, restored the original garrison and cancelled the defence for both sides.

## Siege attrition

To control the duration of [the siege](160/watch-held.webp), the test put The Last Dance in AI-held Altdorf, extended its deadline and placed Karl Franz outside. The test restored all 20 defenders to full strength before encirclement and reinforced Karl’s army to discourage a sally. The same garrison stayed under siege throughout.

| Turn | Siege immunity | Mean unit strength |
| --- | --- | ---: |
| 6, at encirclement | On | 100% |
| 7 | On | 100% |
| 8 | On | 100% |
| 9 | Removed by the test script | 90.12% |
| 10 | Restored by the normal defence function | 90.12% |

The [measurements](tests/attrition.txt) give each unit equal weight. Each BODIES20 line records the unit count and the sum of the game’s strength percentages. The same +2,000 supplies effect stayed active throughout. Restoring immunity prevented further losses without healing the garrison.

## Autoresolve at Altdorf

Before the [Undead assault](140/assault-nagash.webp), the garrison reinforced Karl Franz in a [field battle](140/field-before.webp) in the same region. Neither army received the defence bundle. The [battle log](tests/nagash.txt) shows the two event armies remained intact. Both attacked together when their turn came. The garrison and Karl Franz each had 20 units after adding 11 Steam Tanks to his army for the test. Both defending armies received the stat bonuses and the panel showed one set of six abilities.

The [autoresolve victory](140/assault-nagash-result.webp) gave the same rewards as the manual Chaos defence without any spells being cast. Both attackers disappeared. The settlement lost its event defences. The Glade, the regiment pool and the permanent faction effect were all present on turn 12.

### Can the garrison win on its own?

The test reloaded the same turn 11 save and moved Karl Franz to Marienburg. The [attack panel](140/undead-alone.webp) shows 3,000 supplies and one defending force. On Normal difficulty, autoresolve predicted a Heroic Victory with medium casualties. With Karl present it had predicted a Decisive Victory with low casualties.

This time the garrison fought the battle manually. The test used the game’s [deployment screen](140/unreinforced.webp), campaign garrison, player orders, pauses and changes of speed. A separate script issued movement, targeting and casting orders. The attackers were under AI control. Neither side received extra troops, damage, healing or changes of position from the test script during combat.

* The garrison used all 11 charges. [Storm of Renewal](140/storm.webp) and [Dance of Despair](140/despair.webp) covered the western gate. The [spectral dancers](140/intercept.webp) caught the second Master Necromancer outside the wall. The [battle record](tests/garrison.txt) shows 12 Winds available and 68 in reserve at the start, then 44 and 36 after the last charge.
* [Wardancers and Greatswords](140/line.webp) held the approach to the central gate. The [Treeman](140/treeman.webp) fought at the western gate. The battle ended in a [Pyrrhic Victory](140/garrison-win.webp). Of the [1,552 defenders](140/garrison-tally.webp), 934 died and 618 survived. The two enemy armies lost all 3,448 troops.
* [Back in the campaign](140/garrison-result.webp), The Last Step fired once. The [turn 12 log](tests/stand.txt) shows both attackers gone, the Glade and all four new defenders in place and Loec’s Encore granted to Reikland. Rupert had [one unused offer](140/unused-before.webp). [Removing the Glade](140/unused-remove.png) cost 375 gold and [withdrew the offer](140/withdrawn-offer.webp). No regiment had been hired in this run.

**Timing issue found in this battle.** Eleven spirits survived the unbinding damage in sustained melee. The last one was still present at 559.4 seconds on the battle clock, more than 100 seconds after the cast. This result shows the difficulty of the fight before the expiry fix.

### Ending the dance

The battle script now ends the aura and removes the whole summoned unit after 60 seconds. An earlier attempt to remove individual models left 37 fighting. For the [controlled test at Lothern](tests/expiry.txt), the test pack set the final damage of the unbinding phase to zero. That single database value was the only change to the preview.

There were [70 dancers in melee at 59.5 seconds](160/timeout-bef.webp) and 69 at 59.9 seconds. The observer sampled every 100 milliseconds. By 60.2 seconds they were all gone. Melee defence on the three Marauder units returned from 16 to 28. The player had [the original nine units and no charges left](160/timeout-after.webp).

### Repeating the defence with the fix

The [second assault](140/second-stand.webp) used the same turn 11 save and the regular preview pack, with the separate test driver issuing player orders and recording the battle. The [battle log](tests/replay.txt) includes the hash of the loaded preview. All 40 attackers took part. Altdorf had the garrison alone. The defenders spent all 11 charges.

The [summoned dancers](140/replay-spirits.webp) engaged the second Master Necromancer outside the western gate. His melee defence dropped from 48 to 36. The [96 remaining dancers](140/replay-before.webp) were still fighting 59.9 seconds after they arrived. At 60 seconds, unbinding damage left one model alive. By 60.2 seconds [the entire unit had gone](140/replay-after.webp). The charge stayed spent.

This defence ended in a [Valiant Defeat](140/replay-defeat.webp). Vargheists drove the mortar crew from its guns. The crew rallied and recovered three mortars. At the last count they had 49 kills. In the earlier win they had 248. The test chose Rematch at the results screen, so this attempt never returned to the campaign map.

### Rematch

The [campaign record](tests/replay-campaign.txt) places Karl Franz in Marienburg. The same two 20-unit armies attacked the same 20 defenders. On [redeployment](140/rematch-open.webp) the player had all 11 charges again, including a single Loec’s Encore. This time the Tree Kin guarded the central gate and the western Waywatchers left the wall before the infantry arrived.

The [spectral dancers](140/rematch-contact.webp) engaged the second Master Necromancer again. At 59.9 seconds, 99 were still present. By 60.2 seconds the last model had gone. The [rematch log](tests/rematch.txt) records the cast and expiry. The garrison used its last charge of [The Dwellers Below](140/rematch-gate.webp) against the cavalry and Crypt Horrors at the central gate. All six counters then read zero. The defenders had 63 Winds available and 17 in reserve, the same total of 80 as at deployment.

Grave Guard reached the mortar crew after the guns had killed 163 attackers. By the time the crew broke it had 169 kills. The [Treeman](140/rematch-tree.webp) held off Blood Knights and Skeleton Warriors at the central gate. The last count before the [Valiant Defeat](140/rematch-loss.webp) was 165 defenders and 608 Undead. That count includes routing soldiers.

### Spending all the starting supplies

In the [last defence](140/third-open.webp) the same garrison spent 2,000 supplies on the explosive tower and 500 on each of two barricades. The eastern Waywatchers stayed on the wall and the Tree Kin started behind them. This was the second rematch of the same assault. The [orders and measurements](tests/third.txt) start with the hash of the preview.

The [summoned Wardancers](140/third-spell.webp) caught the second Master Necromancer and received Shield of Thorns. At 59.9 seconds, 96 spirits were fighting. Four survived the unbinding damage at 60 seconds. All were gone by 60.2 seconds. At the next count, all 20 of the original defending units still had survivors. Neither Master Necromancer was left.

[Wardancers and Greatswords](140/third-wall.webp) fought one unit of Grave Guard and four units of Zombies on the southern wall. The Treeman held the western gate while the Tree Kin fought Crypt Horrors at the central gate. In the last sample before the [Pyrrhic Victory](140/third-win.webp), the two infantry units on the wall had 173 and 128 kills respectively. The Treeman had 72% of its health left.

The [battle results](140/third-tally.webp) show 858 casualties and 694 survivors in the garrison. The attacking armies lost all 1,343 and 2,105 soldiers respectively. The [campaign results](140/third-results.webp) account for all 3,448 attackers in one battle. The test driver issued player orders throughout and made no changes to either side’s troops or statistics during the battle.

Reikland received [The Last Step](140/third-step.png) once. The [turn 12 record](tests/return-map.txt) shows both attackers gone, the Glade in Altdorf, the original 16 units alongside two Wardancers and two Dryads, and the permanent faction effect. Rupert Braun had [one regiment available](140/third-offer.webp) at Eilhart for 1,200 gold.

## The fall of Grunburg

The [Skaven test](tests/skaven.txt) started from a clearing in an unwalled settlement. The test saved after both armies appeared, then reloaded. The same Lords, 1097 and 1098, brought the same two 20-unit armies into [one assault](140/skaven-replay.webp). No army reinforced the defenders. The seven ordinary units and all ten event defenders were present. The panel showed all six abilities.

In the first test the AI left Grunburg in Reikland’s hands after winning the battle. The fix checks for either the invaders or the defeated owner before razing. The same save produced a [Valiant Defeat](140/skaven-replay-result.webp) and [ruins on turn 11](140/grunburg.webp). Both armies disappeared and Reikland received neither reward. The scripted regression also tests a third party gaining the settlement before cleanup.

## Replacing the regiment

Rupert Braun [hired the regiment](140/recruitment.webp) on turn 12. His treasury fell from 83,022 to 81,822. The [campaign record](tests/replacement.txt) shows unit 8402 at rank 9 and its removal when disbanded. Its [cooldown](140/cooldown.webp) began immediately. The test then advanced the campaign, reloaded the turn 20 autosave with only the player pack and checked the normal panel on the following two turns. The regiment was [unavailable on turn 21](140/cooldown-nine.webp) and [available again on turn 22](140/replace.webp). Paying 1,200 again [put a new regiment in Rupert’s army](140/replaced.webp).

## Removing the Glade

On turn 8 the test paid [375 gold](160/glade-demolition.png) to demolish the Glade through the settlement panel. The [army record](tests/demolition.txt) shows the treasury falling from 80,573 to 80,198. The garrison returned to 16 units, both armies lost their ambush defence bonus and the regiment disappeared from the [recruitment panel](160/no-glade.webp). Unit 13644 remained with Rupert at rank 9 and full strength. The faction kept Loec’s Encore.

In another campaign the test [transferred Altdorf to Middenland](140/ceded.webp) after Rupert hired the replacement on turn 22. The [army records before and after reloading](tests/cession.txt) show the same unit, 8422, at rank 9 and full strength. Reikland kept Loec’s Encore. Middenland received neither the ability nor a claim on the regiment. Altdorf lost the four Glade defenders. Disbanding the regiment after the reload left it absent from the [Regiments of Renown panel](140/no-second-replacement.webp).

## A new army on Ulthuan

After reloading the [turn 8 save](tests/overseas.txt), Reikland still had the same regiment and faction effect, 16 defenders in Altdorf and no right to replace the Masque. The test created a new army under Lucas Huldorf at Lothern and ordered an ambush of four Chaos units. The [attack panel](160/attack-after.webp) showed Loec’s Encore alone. Neither participating army had a local defence effect.

The game then saved at the battle panel. The [replay](160/lothern.webp) loaded with only the preview pack enabled. The test script and its battle controls were absent. The army had [one use](160/lothern-charge.webp). Huldorf [targeted the ground](160/lothern-target.webp) under the Marauders. The [active aura](160/lothern-aura.webp) and [speed tooltip](160/lothern-speed.webp) were both visible during the fighting.

After [the summon expired](160/lothern-expiry.webp) the army had its original nine units and Loec’s Encore showed zero uses. The battle ended in a [Decisive Victory](160/lothern-win.webp). The [campaign results](160/lothern-return.webp) showed all nine units and no spectral regiment. The campaign script had set up the armies and ambush before the save. All orders in the replay went through the normal battle interface.

## Reinforcing another faction

On turn 21 an Elector Count event sent a new Reikland army to [help Talabecland at Kemperbad](140/kemperbad.webp). The garrison and reinforcements each had seven units. The player had one Loec’s Encore. The [targeting cursor](140/kemperbad-target.webp) placed the dancers behind the Skaven. The [summon](140/summon.webp) became the player’s eighth unit. The [battle record](tests/kemperbad.txt) shows 14 Winds available and 66 in reserve both before and after casting. The Ratling Guns’ melee defence fell from 24 to 12 on contact.

## Appearance

[Reference ledger and originals](../../../art/wardancers/README.md) · [Battle costume](../../wardancer_models.py) · [Game data](../../wardancers.py)

At Altdorf the [two armies](160/two-factions.webp) wore the same colours. The [Chaos control](160/enemy.webp) is the unit with a red nameplate. [Reikland’s dancers](160/masks.webp) have the same ivory face paint, blackened leather and gold fittings. The trailing ribbons move with each dancer’s hips. The costume uses the same material on all five head options and one ornament across the five torsos and three leg variants. The soldiers are drawn randomly in battle.

The [closer comparison](160/three-close.webp) shows the garrison on the left, the regiment in the middle and [the summoned unit](160/arrival.webp) on the right. All three are moving with banners hidden. The [battle record](tests/colours.txt) identifies the two regiments, two units of garrison Wardancers and the summon. The diagnostic script placed the formations together and set the camera. All screenshots are from the game.

At 140% the [costume test](tests/wardrobe.txt) added five temporary units to the same save. Each fixed one set of model parts so the camera could check every option. The five extra cards at the bottom of the 140% battle screenshot belong to these units. The 160% shot in the gallery uses the normal regiment. The test pack kept all 373 files of the preview at that point byte for byte and added 17 files for this check alone. The later expiry fix changed only the battle script.

| Head and torso | Legs | In motion |
| --- | --- | --- |
| 1 | 1 | [Front](140/outfit1.webp) |
| 2 | 2 | [Front](140/outfit2.webp) |
| 3 | 3 | [Front](140/outfit3.webp) · [Ribbons from behind](140/ribbons.webp) |
| 4 | 1 | [Front](140/outfit4.webp) |
| 5 | 2 | [Front](140/outfit5.webp) |

The [second siege](tests/independent.txt) used a Reikland regiment hired at rank 9 and a separate rank 0 control in a Chaos army. The latter was added by the test script. In an ordinary campaign the regiment is exclusive to the owner of the Glade. The same test also gave a comparison at equal experience against the ordinary Wardancers in the garrison.

| Battle unit | Melee attack | Melee defence | Charge | Weapon strength | Speed |
| --- | ---: | ---: | ---: | ---: | ---: |
| Wardancers, rank 0 | 40 | 38 | 24 | 36 | 46 |
| Loec’s Last Masque, rank 0 | 44 | 32 | 36 | 36 | 46 |
| Loec’s Last Masque, rank 9 | 54 | 41 | 36 | 36 | 46 |

The Masque deals 18 base and 18 armour-piercing damage, with magical attacks. Their lower melee defence makes it worth breaking contact for another charge. The base recruitment cost is 1,200 gold and base upkeep is 300.

## Diagnostic runs

Two instrumented runs ended in a crash. One followed a direct attempt to open an army exchange through the campaign script. The subsequent transfer through the normal game panel succeeded. The other occurred at Kemperbad while inspecting a combat stat tooltip through the test script. Neither diagnostic call ships in the mod. The cause of each crash is unconfirmed.

In the repeat siege the test opened the [ordinary speed tooltip](140/contact-speed.webp) in combat and let the battle continue. At 83.2 seconds the summoned unit was gone, the charge was still spent and the battle was running.
