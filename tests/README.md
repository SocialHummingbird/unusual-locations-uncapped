# Marienburg campaign check

Windows Warhammer III 9.0.6.0, Steam build 27229048, Immortal Empires, Reikland, single-player under Proton 10. The game copy, profile, saves and display were isolated. The tested pack's SHA-256 was `69e1c7452f1c18246b6618ca12e0fa6ce360d1a4876d130cf70537c32aca088e`.

| Before demolition | After the next placement check |
| --- | --- |
| [![Healer’s Camp in Marienburg](evidence/before.png)](evidence/before.png) | [![The Counting House in Marienburg](evidence/after.png)](evidence/after.png) |

## What the test controlled

A separate test script put a completed Dwarf Mineshaft record in otherwise empty Marienburg before the first tick finished. It transferred the settlement to Reikland, supplied funds and placed a Healer’s Camp. It also temporarily set the Counting House’s earliest turn to 1 and its individual chance to 100% when checking eligibility. The test script called the game’s spawn function only after the Counting House’s own eligibility check returned Marienburg.

These screenshots show two different locations using the same settlement. The staged sequence says nothing about how often that happens in normal play. The playable pack contains no test script or changes to the rolls.

## Observations

1. The stale Mineshaft entry cleared on startup. The completed status remained. The mod’s normal turn listener ran ahead of the game’s placement listener.
2. The Counting House failed its eligibility check while the camp stood. Demolishing the camp through the settlement panel cost 1,000 gold. The game marked the camp complete and retained its region during the removal event.
3. On turn two Marienburg was available again. The Counting House passed its eligibility check and appeared in the settlement. Transferring Marienburg to Middenland then removed the Counting House.
4. Reloading the turn-one autosave from immediately after demolition also released the site. The Counting House passed its eligibility check there again.
5. After saving with the Counting House active, a fresh game process loaded it with its slot, region entry and active status intact. A duplicate placement check failed.

[Selected campaign log lines](evidence/campaign.txt) show the live slot, the region entry and each location’s status and region. A status of −1 means complete, 0 means unused and 1 means active.

The [offline tests](campaign.lua) use the installed scripts for all 40 types. They compare vanilla behaviour to the mod, exercise the placement listener with deterministic rolls, check removal rewards and test the Purple Hand and Peg Street Pawnbroker exceptions. Those two exceptions were tested only in Lua.
