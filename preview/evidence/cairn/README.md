# A Slayer’s Last Stand

Local Immortal Empires preview, 1 January 2027. The tests used copies of Reikland and Karaz-a-Karak campaigns on an isolated 2560 × 1440 display. The Workshop build and the player's saves were left alone.

## What the player sees

| Campaign state | 140% | 160% |
| --- | --- | --- |
| Discovery in Altdorf | [Incident](140/discovery.png) | [Incident](160/discovery.png) |
| The Unfinished Oath, Empire | [Tooltip](140/cairn.png) | [Tooltip](160/cairn.png) |
| The Unfinished Oath, Dwarfs | [Tooltip](140/dwarf.png) | [Tooltip](160/dwarf.png) |
| Recruit Units in Eilhart | [Empire](140/empire.webp) | [Empire](160/bounds.webp) |
| Recruit Units in Karaz-a-Karak | [Dwarfs](140/dwarfs.webp) | [Dwarfs](160/dwarfs.webp) |
| Finish the Oath | [Incident](140/oath-event.png) | [Incident](160/oath-event.png) |
| Beastlord at large | [Objective](140/active.png) | [Objective](160/active-dwarf.png) |
| The Fulfilled Oath | [Three Giant Slayers](140/oath.png) | [Three Giant Slayers](160/oath.png) |
| The Second Ghorgon | [Trait](140/trait.webp) | [Trait](160/trait.webp) |
| Reward on the Lord | [Damage](140/large.webp) · [Terror](140/terror.webp) | [Damage](160/large.webp) · [Terror](160/terror.webp) |

## How the campaign was staged

A separate test pack positioned armies, provided gold, skipped unrelated AI turns, opened panels and logged results. The battles used the game's autoresolve. The tests invoked the placement checks separately and then placed the site and opened discovery deliberately. The screenshots show in-game UI. They do not measure how often a random campaign finds the cairn.

### Loss and search

- On turn 1 Karl Franz defeated an [AI Dwarf army](tests/160/emp-before.txt) with Doomseekers and Slayer Pirates at Altdorf. The [battle](160/empire-loss-result.webp) left a [provincial record](tests/160/empire-loss-after.txt). In a separate Dwarf victory [a surviving regiment](tests/160/greenskins-after.txt) left no such record.
- In the Blood River Valley [a field battle without participating Slayers](tests/140/control-end.txt) left the record empty. We [positioned a second Dwarf army](tests/140/reinforce-order2.txt) with weakened Slayers and Doomseekers within [reinforcement range](140/reinforce-check.webp). On [defeat](140/reinforced-result.webp) the [battle cache](tests/140/reinforced-end.txt) listed those units only in attacking army two. The force was destroyed. The provincial record and placement condition both switched to true.
- The placement function skipped [turn 4](tests/160/turn-4.txt). On [turn 5](tests/160/turn-5.txt) it made one 10% roll with Altdorf and Eilhart both eligible. Carroburg in Middenland failed. Marking all candidates occupied skipped the roll. The same loss still qualified both towns [after reloading turn 12](tests/160/bounds-load.txt).
- [Eilhart changed hands](tests/160/owners.txt) between Greenskins, Skaven, Chaos Dwarfs, Warriors of Chaos and the Empire. We treated each real owner as active and human for the check and forced a successful turn-five roll. Only the Empire got a candidate. The Lua tests cover all eleven blocked subcultures.

### Recruit Units

The native queue is labelled **The Slayer’s Cairn**. It supplies ordinary Slayers, with a base cost of 900 gold, one turn and 225 upkeep. There is no scripted unit limit. At Eilhart [four orders](tests/160/empire-queue.txt) cost 3,420 gold after modifiers and [all four arrived](tests/160/fourth-final.txt), one per turn. Transferring Altdorf [ended access and left the four units in the army](160/post-transfer.webp).

| Karl Franz in encampment | Without Recruitment Uncapped, 140% | With Recruitment Uncapped, 160% |
| --- | --- | --- |
| Carroburg, another province | [No Slayer offer](140/other-province.webp) | [No Slayer offer](160/other-province.webp) |
| Grunburg, enemy-held Reikland | [No Slayer offer](140/foreign-town.webp) | [No Slayer offer](160/foreign-town.webp) |
| Eilhart, owned Reikland | [One local order](tests/140/empire-queue.txt) | [One local order](tests/160/bounds-queue.txt) |
| Next turn | [Rank 0](tests/140/empire-delivered.txt) | [Rank 0](tests/160/bounds-delivered.txt) |

WH3 also offered the foreign building’s unit through Global and in enemy regions while encamped. The preview filters those extra cards in **Recruit Units** for the player. The underlying database still uses a normal unit and queue. Another mod issuing recruitment orders directly or replacing the panel could bypass the filter. A separate Slayer shrine retains its own source. [The standard provincial card](160/ordinary-native.webp) delivered [one rank 5 unit](tests/160/ordinary-done.txt) without a duplicate cairn card.

### The oath

- Thorgrim's [turn-one order](tests/140/dwarfs-queue.txt) reduced the treasury from 56,000 to 55,100. [Turn two](tests/140/dwarf-delivery.txt) delivered an ordinary Slayer at rank 5. [The 160% test](tests/160/dwarf-delivery.txt) includes a rank 0 control and a rank 5 recruit after completion.
- Winning against the Bloody Spearz produced [one hostile Beastlord, one Ghorgon, two units of Minotaurs and six Gor Herds](tests/140/hunt.txt). The test recorded the call ordering that Lord to attack Karaz-a-Karak. We intercepted him in the field. The test did not wait for a natural siege.
- The Beastlord [survived a reload](tests/140/manual-load.txt). With the normal campaign controls, [Thorgrim attacked](140/actual-contact.webp), [the Beastlord withdrew](140/natural-withdrawal.webp) and [the objective remained](140/withdrawn.png). Thorgrim then [pursued him](140/manual-pursuit.webp) and chose Retreat. The game [returned to the campaign map](140/manual-retreat.webp). [Force 949 was still the target](tests/140/manual-retreat.txt), and there was no reward.
- A separate test used a scripted attack order. Its [pursuit panel](140/withdraw-0.webp) stayed open after the [battle flag cleared](tests/140/withdrawal.txt). One trial crashed when the test script removed the target during that transition. The production mod does not issue that pursuit command or delete the Beastlord on retreat. The normal controls above completed both withdrawals cleanly.
- In separate battles Thorgrim won as [attacker](tests/160/beastlord-win-after.txt) and [defender](tests/140/defence-after.txt). Each branch showed three Giant Slayers, no ordinary Slayer guards and one trait point. Compare [his original card](140/control-large.webp) with [his reward](140/large.webp). Both show 300 base damage and 200 armour-piercing damage. The second adds 20 against Large and [Causes Terror](140/terror.webp).
- When [a third party destroyed the herd](tests/160/third-party.txt) the [objective cleared](160/target-lost.png). Three ordinary Slayers remained. The event did not pay out. In a separate clean run we removed the target outside combat. [The following turn](tests/140/lost-record.txt) kept three Slayers and no trait, and [the building](140/target-lost.png) omitted the objective.

### Save compatibility and the Deeps

A held foreign recruitment building occupies a separate one-slot manager. Vanilla Dwarf scripts normally clean up managers without a Deep entrance. The preview filters its own manager out of that sweep and lets the vanilla construction callback initialise a new Deep first. The mod depends on the current names and behaviour of the two vanilla Underdeep listeners.

[Both managers coexisted](tests/160/deep-pair.txt) and [orders still completed](tests/160/deep-pair-after.txt). On [demolition](tests/160/demolished.txt) the cairn, recruitment building, bonus and guards went away. In a town with a Deep, a vacant one-slot manager can remain. Deleting every manager would also delete the Deep.

[The next Dwarf turn after reloading](tests/140/deep-kept.txt) kept all six Deep slots, four serving units and the Lord’s trait, even though The Gallows Tree had since occupied the unusual location slot.

The migration trials used local test saves with the earlier site and regional loss fields. [Altdorf on turn two](tests/140/legacy.txt) kept one recruitment source, its three defenders, the serving Slayer and the treasury of 115,372. Both the old regional table and the hiring counter were cleared after importing the loss. Records already purged by earlier releases cannot be recovered. [A staged Greenskin site at Mount Squighorn](tests/140/excluded-before.txt) [retired on reload](tests/140/excluded.txt). The province retained its loss record. The Dwarf treasury stayed at 53,336, three serving regiments kept their ranks and the Dwarfs’ ordinary shrine survived.

## Reproducing the automated checks

Run the following from the mod directory with the installed WH3 data available.

```sh
python -B preview/build_preview.py
python -B tests/check.py
python -B preview/check_preview.py
python -B art/check_full.py --verify-local
python -B workshop/cairn_gallery.py
```

The base suite reported 17 passes and the expanded suite reported 487. [Selected results](tests/selection.txt) include winning and losing reinforcements, surviving regiments, excluded owners, the occupied-slot rule, third-party victories, the native recruitment panel and saved hunts. The preview check also reconstructs the pre-cairn pack and compares its hash to catch changes outside this review.

The local art check verified 256 vanilla references. The painting and icon are unchanged. The offline gallery kept the launcher thumbnail first. All 82 images loaded and navigation from the Caskguard to the cairn worked at 390 and 1,400 pixels.

Tested preview SHA-256 `bee317f50396f68afa27e5ee5f1dca19de0e06db6ce9b98f1739e0722a989c83`.
