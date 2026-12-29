# A Knock from Inside

[The Coach at discovery](160/png/09-coach.png) · [Two flasks](160/png/09-coach-two.png) · [The Keepers in battle](Keepers.md)

## Discovery and the third battle

The [eligibility trace](logs/gates.log) tests the actual location search in Immortal Empires. We supplied the corruption values and recent history. Altdorf failed at 19 Vampiric corruption, even for a battle this turn. At 20 it passed for a battle this turn or nine turns ago. A ten-turn-old battle failed. We checked the normal turn gate before lowering it on a scratch copy of the search so that we could reach the 10% roll on the opening map. The search returned Altdorf. We did not wait twenty turns for a random discovery.

The [battle sequence](logs/coach-first.log) used real campaign battles with staged armies. Reikland owned all four towns. None of the setup battles or stored history gave a starting flask.

| Fight | Where | Flask count after resolution |
| --- | --- | --- |
| Reikland against the Dune Kingdoms | Altdorf | 1 |
| Reikland against the Dune Kingdoms | Grunburg in the same province | 1 |
| Reikland against the Dune Kingdoms | Altdorf | 2 |
| Empire Secessionists against the Dune Kingdoms | Altdorf | 3, followed by the dilemma |

The last fight had no player army. It triggered a decision for the owner. Burning the Coach removed all 55 points of Vampiric corruption in Altdorf, Ubersreik, Grunburg and Eilhart. Tzeentch corruption stayed at 18 in each region. The Remains’ continuing Corruption modifier is a separate building effect.

The scripted campaign suite also sends duplicate completion notifications, skips fifty turns with two flasks filled and tries another battle after the final choice. It checks the cap and one-shot rewards.

## What a reload preserves

For a second campaign we kept Altdorf and left three of the four towns in Secessionist hands. The Coach began here without a previous unlock. All three fights in this run were between the Secessionists and the Dune Kingdoms. We arranged each attack in Altdorf, let the engine resolve it and saved the results.

- The first reload restored **0/3**. Two battles then filled two flasks. Asking the completion handler to process each result a second time left the count unchanged.
- The second reload restored **2/3**. The third fight generated a real *A Knock from Inside*. A test listener requested a save during BattleCompleted, after the Coach had registered all three flasks and before the game could display the decision. This is an interruption test. The normal player interface offers no save button inside the dilemma.
- We opened the door. The game created Vampire (Death) 1068, Wight King 1069 and Banshee 1070. After a further reload each appeared once, on the map and outside an army. Their family numbers remained 16867, 16868 and 16869. The site had no request or outstanding choice. There were no Keepers in the pool.
- We returned to the interrupted third battle save. The count was **3/3**, the battle marked counted and the request still pending. The engine still considered the battle in progress. On ending the turn [the decision returned once](characters/coach-choice-recovered.webp) at the start of turn two. No additional battle was needed.
- This time we burned the Coach. Each of the four regions went from 51 Vampiric corruption to zero, including the three enemy regions. All retained their six points of Tzeentch corruption. The progress bundle disappeared. We restored 28 points of Vampiric corruption to test for a second purge.
- The next reload kept all 28 points in the four regions and one Keepers entry. It restored no flask display or choice. We gave Grunburg to the player to avoid losing the last town, transferred Altdorf to Middenland and transferred it back. The site closed, Reikland retained its right, Middenland had no right or pool entry and the province still had 28 Vampiric corruption.

[Five reloads, the interruption and the ownership changes](logs/coach-reloads.log) · [Hiring, transfer and replacement](Keepers.md)

Look for `REVIEW` lines with the site, current form, outstanding request, dilemma, count and number of Heroes supplied. `COACH` gives the campaign turn, most recent battle turn and number of Keepers pool entries. `RETAINER` gives the sub-type, character number, family member number, region and wounded state. Repeated queries of the same three characters are readings of the same Heroes.
