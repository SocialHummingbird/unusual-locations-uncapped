# 29 · The Sleeping Guardians

[Gallery image](site-29.png) · [Campaign guide](../../README.md#locations-2130) · [Catalogue](../../../LOCATIONS.md)

The gallery shows the discovery and full starting tooltip at the Black Pyramid of Nagash. The painting, building icon and discovery rules are unchanged. The building now explains who will sally out and when an event can occur.

## Placement

In Immortal Empires on build 27229048 the search checks the following five provinces. The installed data has no matching Nehekhara region group. **Bold** settlements had walls at the start of the test campaign.

| Province | Settlements |
| --- | --- |
| Great Mortis Delta | **Black Pyramid of Nagash** |
| Land of the Dead | **Khemri**, Numas, Quatar, Springs of Eternal Life |
| Shifting Sands | Antoch, Bhagar, **Ka-Sabar** |
| The Cracked Land | **Black Tower of Arkhan**, El-Kalabad, Pools of Despair, Zandri |
| Crater of the Waking Dead | Doom Glade, **Lahmia**, Lybaras, Rasetra |

I ran the [placement function](logs/placement.txt) against the campaign map, giving Settra the test regions for the ownership checks. The test supplied the turn and controlled the result of the 4% roll. Each of the five walled settlements qualified separately. With all five eligible, turn 19 gave no roll. Turn 20 gave one roll on both the success and failure runs. A success picked one settlement. Unwalled Quatar, walled Altdorf outside the area and Khemri with its slot occupied each gave no roll.

## Campaign captures · spoilers

All captures are from the game at 2560 × 1440. The building uses the native garrison panel. The two yellow lines have separate icons. The capacity lines appear in green above them for Tomb Kings. Losing walled status leaves a single red instruction. The crops were checked against their full frames.

| Scale | Discovery and garrison | Tomb Kings | The Silent Crypt | After the defence |
| --- | --- | --- | --- | --- |
| [140%](logs/140.txt) | [Discovery](140/discovery.png) · [Building](140/guardians.png) | [Building](140/khemri.png) · [Regional effect](140/region-khemri.png) | [Under siege](140/siege.png) · [Without walls](140/unwalled.png) | [Incident](140/woken.png) · [Building](140/awake.png) |
| [160%](logs/160.txt) | [Discovery](160/discovery.png) · [Building](160/guardians.png) | [Building](160/khemri.png) · [Regional effect](160/region-khemri.png) | [Khemri](160/siege.png) · [Altdorf](160/besieged.png) · [Without walls](160/unwalled.png) | [Incident](160/woken.png) · [Building](160/awake.png) · [Second win](160/after-repeat.png) |

## Who fought at Khemri

I started a campaign as Settra and placed the location early. The test script created the enemy armies, gave the siege orders and reduced enemy strength to get repeatable victories. I issued the sallies from the settlement panel and used the game's autoresolve. The counts below come from the [battle rosters](logs/rosters.txt). They include **one ordinary Ushabti from Khemri itself**.

| Branch from the same besieged save | Ushabti | Great Bows | Scorpions | Result |
| --- | ---: | ---: | ---: | --- |
| [Turn 2, sally](campaign/sally-fixed.webp) | 1 | 0 | 0 | [Victory](campaign/sally-fixed-result.webp) lifted the siege. The six returned that turn. No incident. |
| [Turn 2, defend](campaign/assault.webp) | 5 | 2 | 0 | [Victory](campaign/assault-result.webp) triggered The Walls Have Eyes. One Scorpion joined. |
| [Turn 4, sally](campaign/sally-awake.webp) | 5 | 2 | 1 | [Victory](campaign/sally-awake-result.webp) with all seven extra defenders. |
| [Turn 4, defend](campaign/repeat.webp) | 5 | 2 | 1 | [Victory](campaign/repeat-result.webp) left one Scorpion. No further incident. |

Originally a victorious sally left the defenders absent for the rest of the turn. [Replaying that save](logs/siege.txt) confirmed they returned when the siege ended. At Altdorf I removed the besieging force without fighting. The six returned and the incident stayed available. A [nearby field engagement](campaign/field.webp) listed the garrison as reinforcements for Settra. The game recorded an ambush with no contested garrison. [Winning it](campaign/field-result.webp) left the original building in place.

For the [losing defence at Altdorf](campaign/defeat.webp), I reloaded the original siege and weakened the defending armies instead. The six Ushabti took part. The game recorded a [Valiant Defeat](campaign/defeat-result.webp). Chaos took the settlement, the slot was free on turn 12 and no incident fired.

## Unit limits and walls

I gave Khemri a tier two Ushabti recruitment building to make both cards available. The [recruitment panel before discovery](campaign/recruit-control.webp) showed 0/2 and 0/1. It showed **0/4 and 0/3** [with the location](campaign/recruit-sleeping.webp) and [after the incident](campaign/recruit-awake.webp). During a siege I read the faction limits directly. They stayed at 4 and 3 through the siege, reloads and repeat refreshes. Scorpion capacity stayed at zero. The Empire and Nagash received no capacity bonus.

The [wall tests](logs/capacity.txt) used the campaign wall damage command and switched Khemri’s primary building between its own walled chain and an unwalled minor settlement. I refreshed the location after the staged changes. Breaches left the defenders available. Removing walled status suspended the six defenders before the incident and [all seven afterwards](160/unwalled-after.png). Both times the limits returned to 2 and 1. Restoring the original building brought back the previous guard and both bonuses.

## Demolition and ownership

| Building removed through the panel | Gold before | Gold after | Cost |
| --- | ---: | ---: | ---: |
| [The Sleeping Guardians](160/initial-cost.png) | 7,763 | 7,138 | 625 |
| [The Silent Crypt](160/silent-cost.png) | 9,589 | 8,964 | 625 |
| [The Awakened Guardians](160/awake-cost.png) | 10,214 | 9,589 | 625 |

[Demolition and region transfers](logs/removal.txt) freed the slot and removed the site's garrison and regional effect. Transferring Khemri to Numas also removed the site's record in each state. The native recruitment building can be lost on transfer too.

## Save compatibility and method

I made three [r2.11 saves and loaded them in the rebuilt preview](logs/legacy.txt). The turn 1 Black Pyramid kept its four Ushabti and two Great Bows. Besieged Altdorf on turn 11 stayed silent on its owner’s turn. The [turn 13 garrison](140/empire-awake.png) after a successful defence retained all seven. The before and after records match, including treasury, unit limits and the occupied slot.

I used a separate game profile and a test-only campaign script. I placed the building directly at the Black Pyramid and Khemri and also used Altdorf outside its usual area. I reopened discovery messages to capture them. Both incident screenshots came from winning the assault. The [campaign records](logs/campaign.txt) distinguish the first run from the replay with the siege fix. The 160% first defence, subsequent sally and recruitment panels came from the initial preview. The revised preview repeated the first sally, a later defence and the 140% first defence. Only the campaign script changed between these two builds.

The automated checks cover duplicate battle notifications, restoring a siege save, losing and rebuilding walls, changes of owner, and the tooltip rows for Tomb Kings and other factions in each state. The pack contains no test scripts or saves.
