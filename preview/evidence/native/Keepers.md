# Keepers of the Pyre

[On the field](battles/ulu-ror-09.png) · [Light the Pyre](battles/fire-hover.png) · [Sanctified Silver](battles/silver-hover.png) · [The regiment at close range](art/keepers-model.png)

On Ultra the regiment fields 120 men with 40 armour, 36 speed, 42 melee attack, 36 melee defence and 32 weapon strength. Each carries 24 shots with a range of 110. They are Unbreakable, resist 30% of spell damage, have Vanguard Deployment and can Fire Whilst Moving. The [opening reading](logs/keepers-live.log) shows 120 men, 2,880 shots and the four attributes on side one, slot six.

## An ordinary hire after a staged dilemma

Burn the Coach as Reikland. Hire the Keepers in the Regiments of Renown panel. The treasury went from 69,599 to 68,399. Regiment 8098 cost 1,200 and had a base upkeep of 300. A second hire was unavailable. The [transfer and replacement log](logs/cooldown.log) covers a transfer to another Lord, the loss of Altdorf, disbandment on turn one and replacement on turn eleven. Regiment 16503 cost 1,200 again, with 306 upkeep including the campaign’s 2% increase. One allowance survived. Grimgor also paid the normal price through his own panel.

Here is [Grimgor’s offer](characters/grn-pyre-offer.webp) and [the regiment in his army](characters/grn-pyre-hired.webp). The [second Reikland payment](characters/paid-replacement.webp) came after the normal ten turns.

## Light the Pyre

I set the fire to **one point of damage per model in reach every three seconds**, ten pulses over thirty seconds. The 35-metre circle moves with the regiment. This lets the Keepers punish packed infantry without melting a single monster. The following measurements compare a pair of Giants and two groups of Goblins on the same ground.

A real manual battle used a staged formation. The first sample in [the battle log](logs/keepers-live.log) gives both sides, array positions and the initial values. Fields after the sample label are elapsed milliseconds, side, slot, x, z, distance between the closest entities, total ammunition, melee status, surviving models, HP, speed, melee defence, leadership, psychological immunity, the stat display for generic resistance, the ability query and a list of attributes. The ability list gives the Ward Save. Use the coordinates for the centre of the circle.

| Where to look | What happened |
| --- | --- |
| `pulse`, side 1 slots 3 and 4 | The nearer Swordsmen gained Immune to Psychology and +15% Ward Save. Their matched neighbours outside the circle had neither. Both kept 8,280 HP. |
| `pulse`, side 2 slots 6 and 7 | The Giant 34 m from the centre took ten one-point hits from 90.3 s to 117.3 s, finishing at 12,610 HP. The other Giant at 36 m stayed on 12,620. |
| `pulse`, side 2 slots 2 and 3 | The nearer Goblins went from 8,960 to 7,492 HP. Only the part of the formation in the circle took fire damage. The other unit kept 8,960 HP. The nearer unit’s Leadership went from 57 to 47. |
| `mobile`, side 2 slot 7 | The second Giant stood at x = 64 m. The Keepers advanced from x = 0 m. The Giant lost a point at 224.7 s and another at 227.7 s before the melee started. |

The chosen rate is one point of base fire damage per model per pulse, with no armour-piercing component. It rewards catching a mass of infantry and does little direct harm to a single monster. Enemies suffer ten pulses if they stay in range. WH3’s generated line says “Damage Per Second” and displays the integer 1. The ability text states the actual three-second interval. The damage comes from the regiment’s moving area effect. No battle script supplies its statistics.

## Sanctified Silver

The [first trial](logs/keepers-first.log) used an explicit healing debuff as well as fire. Healing stopped. The final version uses the native healing penalty from ignition once. A melee-only contact test left the Trolls at 54 speed and 32 melee defence. A flaming sword can still apply the game’s normal healing penalty.

For the final test compare the two Troll units at `SilverB` in the [battle log](logs/keepers-live.log). The struck unit, slot 8, dropped from speed 54 to 45.9 and melee defence 32 to 27. Another volley refreshed the effect. It never fell to 22 defence. Between 261.7 and 270.7 seconds its HP rose from 5,111 to 5,147, four per second. Healing returned to eight per second, reaching 5,227 at 280.7. Speed and defence returned to 54 and 32. Slot 9 remained a separate control. The shot applies a ten-second contact phase. There is no extra healing reduction on top of the native fire penalty.

## How long until the second use?

In a separate manual battle I put the Keepers beside ordinary Swordsmen, away from the firing range. The [timer trace](logs/pyre-timing.log) records the activation attempts and watches for the change in psychological immunity every tenth of a second. The game accepted the first command at 320.2 seconds. The ward appeared at 320.4 and ended at 350.5. The game refused attempts at 355.3, 408.7, 410.8 and 413.7. It accepted the second use at 440.6, 90.1 seconds after the ward ended. The second ward expired at 470.9. A third attempt at 564.7, after another full cooldown, failed. The failed commands in this trace are the expected responses to early or spent uses.
