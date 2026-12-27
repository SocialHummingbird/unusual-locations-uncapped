# Batch 1 campaign checks

I used a separate copy of Warhammer III 9.0.6 under Proton with a disposable Reikland profile, single-player Immortal Empires and a private display. I made the migration save in the old six-location pack. I loaded it under the expanded pack and branched the campaign to check incompatible choices.

[Selected campaign readings](campaign.txt) · [Automated checks](checks.txt) · [Placement and event rules](../../../LOCATIONS.md#all-47-locations)

## What ran in game

A separate test mod staged settlements, armies, dates, rolls and battle callbacks. It also let me inspect the game’s live foreign slots, force effects, garrisons, treasury and trait levels. I used the actual UI for the decisions shown below and called the mod’s choice handlers directly for some alternative branches. A second test pack mirrored the engine’s applied effects into readable bonus values to check which armies received them. Both test packs stayed outside the deliverable.

For the standalone discovery check I staged appropriate territory, Control, corruption, battle history and a turn-21 eligibility date. I called each real selector until it passed its own campaign RNG roll, then used the game’s placement function. All ten chose distinct valid sites, including a nine-turn-old Ogre battle in Nuln and an eight-turn-old battle in Pfeildorf. This bypasses the calendar wait and the outer search roll. The normal search rate and skipped turn are covered by automated tests.

I then aligned the ten start dates with the real campaign clock and advanced one full turn. The [Eilhart defence panel](defence.png) showed all three Grave Guard. The Empire Secessionists won the autoresolve, took Eilhart and received none of the old garrison. The empty Exchange closed when they resettled Grunburg. The Gnoblars’ construction chance rose from 2% to 4%. Eight sites remained at the start of Reikland’s next turn. The campaign script log showed no errors during this run.

| Check | Result |
| --- | --- |
| Upgrade | The same six locations and IDs survived. The old Muster initially lacked its new defenders. Refreshing its building once during migration produced exactly three Grave Guard. The old save had no timers to carry over. |
| Beacon | Marienburg identified the River Reik. The leading units of two different factions went from 100% to 92.01% and 92.00%. The same Reikland force stayed at 92.01% after moving to the Gulf of Kislev. A second force in the gulf stayed at 100%. |
| [Last Loaf](loaf.png) | Recalculated Control totals were 21 at −51 and 11 at −50, including the rest of the province. The free branch removed the income penalty. Turn 20 stayed fixed through a reload. Advancing the date to that deadline produced the Yellow Fang. Disbanding released the site. |
| [Carrion Exchange](exchange.png) | In a [real campaign battle](prebattle.png) I clicked autoresolve and [resolved the victory](victory.png). Exactly one wagon was filled. Resettling Grunburg triggered the sale, which took the treasury from 31,680 to 33,180. The three-wagon alternative gave +3 rank and −45% cost for five turns. |
| Lantern Road | At 50 Control the army had +30 movement and +50 ambush defence. Dousing removed those effects and gave +50 ambush success for two turns. Lighting took the enemy from 18 to −12 ambush bonus and 0 to −5 Stealth, leaving Karl unaffected. No reveal command is used. |
| Observatory | Forced the 3% alignment at 60 Tzeentch corruption. The game reported a one-turn source worth 100, the Winds bundle and a 20-point rank-one corruption trait. |
| [Second Muster](muster.png) | Paying took the treasury from 32,750 to 30,750. Three Grave Guard persisted through further forced defence checks, a time advance beyond ten turns and a reload. Dismissal raised Control from 0 to 25, cut Vampiric corruption from 40 to 20 and left no Grave Guard. |
| [Stromfels](shrine.png) | Karl already had three naval victory points. He received [Seafarer](seafarer.png) at 8 points and [Master & Commander](commander.png) at 9. The shrine closed and the traits persisted. |
| Gnoblar Scrapheap | Three staged provincial battles moved the live construction chance from 2 to 5. Forcing completion removed −2 rank and −30% recruitment cost. Provincial Control fell by three. One Scraplauncher survived three more staged defences and reload. |
| [Black Coach](coach.png) | Reloading with three flasks retained the pending choice. The game dropped the queued popup in one forced save. The next owner check reissued it. Keeping gave one Vampire, Wight King and Banshee, the same three IDs after reload, one garrison Coach, +10 total Vampiric corruption, −5 Control and −5 Order relations. Burning yielded three different garrison defenders and zero mobile Heroes. The native corruption reduction source changed from −2 to −7, a five-point increase in cleansing. |
| [Red Crown](camp.png) | [Investigation](investigate.png) took priority over the passive roll. Moving retained a single camp. [Spread](rise.png) reduced the settlement and barracks from 100 to 50 health, kept two Ungor Herds at the original and added two at the new camp. The spent flag and fresh camp survived reload. Fighting raised a hostile Great Bray-Shaman, seven Marauders, seven Ungor Herds and one Jabberslythe. The log records the attack order. The army had yet to start a siege when inspected. |

## Settlement reuse and interaction checks

The [camp discovery](camp.png) and [building tooltip](camp-panel.png) use the new art. I clicked [Destroy location](demolition.png) in Kemperbad. The first version left the two Ungors in the old garrison even though the building had gone. I changed the removal code to refresh the garrison and repeated the same test. Gold fell from 30,750 to 20,750, both Ungors disappeared, and the Cult of Shallya could use the settlement immediately. The discounted investigation path cost 2,000. Transferring Grunburg and razing Nuln cleared their site records without paying rewards.

The combined runs used the local Ambush Uncapped r30 Underway preview, Corruption Uncapped and Public Order Uncapped. See the [startup records](compatibility.txt). On the final manual demolition run I checked the following.

- **Ambush and Stealth.** In a divided province, a friendly Lord and an enemy Lord both received +10 ambush and +1 Stealth. Removing the camp took Karl from 18.5 to 8.5 and 1 to 0. Repeated updates did not stack. The game applies some regional modifiers more than once in a divided province, so the mod keeps one copy of each affected bonus on each eligible army.
- **Corruption and Control.** The burnt Coach had a cleansing contribution of five with no Coach corruption. The occupied Coach had 10 Vampiric corruption total, −5 Control and −5 Order relations. The Scraplauncher replaced the two recruitment modifiers with −3 Control. These are measured effect contributions. Other buildings, provincial mechanics and companion mods still affect net changes.
- **Maritime attrition.** Marienburg touches the River Reik and Southern Sea of Chaos. The Reikland army took damage in the river. Docking it left its strength unchanged. The Empire Secessionists took no damage in the adjacent sea, then lost about 8% after crossing into the river. This checks the Beacon with the other mods loaded. Overlapping sources of damaging corruption at sea were not separately balanced.

## Coverage and balance

The bakery takeover draws from the Purple Hand, Painted Skin, the Possessed, the Exquisite Cadaver and the Yellow Fang. Each must still be unused and eligible for that faction and settlement. A takeover can therefore exhaust a cult’s normal discovery. If none qualify, the bakers retire.

The Lua simulations use the installed campaign scripts and staged engine interfaces. They cover the discovery pause, ordinary and extra rolls, vanilla stories, delay endpoints, duplicate event delivery, unavailable destinations, loss during a choice, all allegiances at sea, and timed expiry. Run the three commands in the [preview notes](../../README.md#building-and-testing) to reproduce the checks.

The campaign was accelerated for testing. Permanent rewards were checked by loading saves, advancing the date in handlers and injecting further defences. This was not a long campaign played through from turn one. Live fleet checks covered Reikland, Middenland and the Empire Secessionists. The allied case was simulated. The game supplied a real autoresolve. A manually fought battle, the full duration of every timed effect at normal speed, and the outcome of the Beastmen siege remain unverified. Settlement garrison capacity can affect the final roster in a very full town.

**Black Coach trade-off.** Demolishing the Coach immediately after opening it left all three mobile Heroes in the faction. Players can pay for demolition to escape the ongoing penalties. The preview leaves that option open. It has no permanent demolition lock.
