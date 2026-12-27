# Unusual Locations Uncapped · Batch 1

Build a playable Immortal Empires preview of [locations 1–10](LOCATIONS.md#all-47-locations), from the False Beacon to the Red Crown Encampment. Update the six existing locations and add the other four. A player should be able to discover each one naturally, understand its visible effects, act on its choices and see the consequences persist after a reload.

Deliver the expanded pack in `dist-preview/uncapped_unusual_locations.pack`. Keep the standalone settlement fix in `dist/` unchanged. Leave locations 11–47 and Workshop publication for later.

## Keep the campaign rules intact

Use the table for the earliest turns, chances, owner races, geography, effects and endings. Extend [the catalogue](preview/locations.py), [placement script](preview/expansion.lua) and [pack builder](preview/build_preview.py). Preserve the six existing keys, save records and database IDs. The Observatory has ID `63732004` and the Lantern Road has ID `63732005` even though the table lists the road first.

Keep the normal and additional searches, the turn skipped after a discovery and the once-per-type limit on natural discoveries. A type rolls once however many sites qualify. A settlement can host one active Unusual Location and can be used again after removal. Transformations keep the slot occupied. Only scripted Red Crown spread can create another Red Crown camp. Preserve vanilla behaviour including Purple Hand hideouts, the Peg Street Pawnbroker’s unfinished story, Under-Cities and outposts.

Save progress per site and owner. Count each qualifying battle once, including autoresolve. Use campaign random rolls and persist decisions, counters, due turns, paid rewards and spent triggers. Cancel pending events on demolition, capture or razing. Recheck ownership, the active building and any destination before committing a choice. A failed placement must leave the original site intact. Loading a game must never pay twice, move a timer or grant an extra roll.

## What must work in the first ten

| Location | Campaign check |
| --- | --- |
| 1. The False Beacon | Keep the income and Control effects. Apply attrition to all armies afloat in the port’s associated sea region, including the owner, allies, neutrals and enemies. Test a port bordering two seas, a docked army and one crossing the boundary. Remove the wreck payouts and convoy dilemma. |
| 2. The Last Loaf | Check the −50 and +25 Control boundaries. Charge 10% regional income until the choice. Disband cleanly or keep the bonus for free. Save one hidden delay of 10–20 turns. Replace the bakery in place with a random eligible cult without exposing the twist in the choice. Test both delay endpoints, no eligible cult and a transfer during the wait. |
| 3. The Carrion Exchange | Keep the three-wagon design. Test zero, one and three wagons, both payouts and resettling the final ruin. A simultaneous third wagon and resettlement pays once. |
| 4. The Lantern Road | Check both lighting choices. The lit road gives enemies −30 points of ambush success and −5 Stealth province-wide for five turns. Confirm no forced reveal. Test expiry, the +50 Control threshold and two successive turns of unrest. |
| 5. The Crooked Observatory | Retain the research, corruption and Winds bonuses. On a successful hazard roll, add a one-turn +100 Tzeentch corruption source and immediately grant Corrupted by Tzeentch to eligible army Lords here. Respect immunities. Check the source expires, the site stays and the hazard can recur without a dilemma. |
| 6. The Second Muster | After defence or five turns, pay 2,000 gold to retain exactly three Grave Guard permanently in the Unquiet Company, or dismiss them for the listed cleansing and Control. End the temporary bonuses and costs. Check the paid garrison beyond turn ten and after a second defence. |
| 7. Shrine of Stromfels | Choose one random eligible friendly Lord in the province. Grant that same Lord Seafarer and Master & Commander at maximum rank. Check `wh2_main_trait_sea_legs` at rank 1 (8 points) and `wh2_main_trait_wins_at_sea` at rank 3 (9 points, level `wh2_main_trait_wins_at_sea_3`) before retiring the shrine. Test no Lord, several Lords and partially earned traits. |
| 8. A Gnoblar Scrapheap | Roll once per owner turn at 2% plus one percentage point per subsequent provincial battle. Three battles give 5% on every later check. Completion stops rolls and recruitment modifiers. Keep the building, exactly one permanent Gnoblar Scraplauncher and −3 Control. Check after three defences. |
| 9. The Black Coach | Wait indefinitely for three local battles, then offer one choice. Keeping it grants exactly one mobile Vampire, Wight King and Banshee to the faction. Keep one coach in the garrison, +10 total Vampiric corruption, −5 Control and −5 relations with all Order factions. Burning replaces it with the remains, +5 Untainted and three garrison defenders only, a Witch Hunter, Warrior Priest of Sigmar and Priest of Ulric. Test a non-Vampire owner and verify both outcomes after reload. |
| 10. Red Crown Encampment | Give every army in the province +10 ambush success and +1 Stealth, plus two Ungor Herds in the settlement. A friendly Hero outside an army can investigate for discounted demolition or relocation. Otherwise roll 2% per turn for spread with damage or a hostile uprising. Verify the four outcomes below. |

## Distinguish the Red Crown outcomes

- **Destroy.** Charge the discounted price once and release the settlement. Ordinary demolition before investigation costs the full price.
- **Relocate.** Move to another eligible vacant settlement the player owns. Keep the number of camps and the state of the uprising roll unchanged.
- **Spread.** Damage every building in the original region. Its bonuses and garrison remain but its passive roll stops. Add one camp with a fresh roll elsewhere in the player’s empire. Removing either camp must leave the other intact.
- **Fight.** Remove the camp. Spawn a hostile Great Bray-Shaman with equal numbers of Marauders and Ungors and one Jabberslythe. Verify actual hostility and an order to attack the settlement.

## Starting values and edge cases for playtesting

Use the values marked † in the table as adjustable starting points. Test 8% maritime attrition, a 3% alignment chance, Red Crown demolition at 10,000 or 2,000 gold and 50% damage on spread. Try a 16-unit uprising with the Lord, seven Marauders, seven Ungors and the Jabberslythe. Keep these numbers easy to tune.

Test the following proposed safeguards. Give investigation priority if both Red Crown triggers coincide. When there is no legal destination, keep the other choice available and explain why moving or spreading is unavailable. If no cult qualifies when the bakery’s timer expires, let the bakers retire and free the site. Test immediate demolition after recruiting the Coach’s Heroes and report the trade-off before adding any permanent lock.

## Show and verify the results

- Package the [ten icons and campaign paintings](art/batch-01/overview.png) from [the art folder](art/batch-01/ui/). Match by name. Use the appropriate painting on discovery or a related incident or dilemma. Include English names, tooltips, choices, costs and outcomes. Show wagon and flask counts and the current construction chance. Keep hidden cult information private until the takeover.
- Verify the standalone preview and check interactions with Ambush Uncapped, Corruption Uncapped and Public Order Uncapped. Check actual changes to Stealth, corruption, Untainted, attrition and public order. Avoid applying the same effect twice. Document any unsupported interactions.
- Extend the [pack checker](preview/check_preview.py) and [campaign tests](tests/). Run `python -B preview/build_preview.py`, `python -B preview/check_preview.py` and `python -B tests/check.py` against the existing standalone pack. Validate the packed tables, scripts, text and images against installed WH3 data. Keep forced placements and test rolls out of the deliverable.
- In an isolated single-player campaign, test discovery, both sides of every choice, mid-event save and reload, transfer, razing, demolition and settlement reuse. Check a save from the six-location preview. Record any migration limits. Capture screenshots and log evidence of outcomes, including garrison contents and actual trait levels. Distinguish simulated tests from in-game observations.
- Deliver the tested local preview, reproducible source, tests and updated [preview notes](preview/README.md). Report remaining gaps and balance findings.
