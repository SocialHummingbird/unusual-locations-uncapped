# A Sacrificial Pit of Sotek

Immortal Empires · 29 December 2026 · [Campaign measurements](measurements.tsv) · [Province readings](provinces.tsv) · [Garrisons by owner](owners.tsv)

| UI scale | Discovery | First sacrifice | Second | Third | Fourth | Garrison | Demolition |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 140% | [Itza](140/discovery.png) | [1/4](140/sotek.png) | [2/4](140/sotek2.png) | [3/4](140/sotek3.png) | [Skink Chief](140/sotek4.png) | [14 units](140/garrison.png) | [625 gold](140/price.png) |
| 160% | [Itza](160/discovery.png) | [1/4](160/sotek.png) | [2/4](160/sotek2.png) | [3/4](160/sotek3.png) | [Skink Chief](160/sotek4.png) | [14 units](160/garrison.png) | [625 gold](160/price.png) |

The discovery fits without scrolling at both scales. Hovering over the eye explains which battles count. The second corruption line appears on the third sacrifice. The fourth replaces the counter with the completed garrison list. The original illustration, icon and Cult of Sotek subtitle are unchanged.

| UI scale | Eye details by sacrifice | River Qurveza, home province | Mosquito Swamps, adjacent province |
| --- | --- | --- | --- |
| 140% | [First](140/sotek-detail.png) · [Second](140/sotek2-detail.png) · [Third](140/sotek3-detail.png) · [Fourth](140/sotek4-detail.png) | [40 before](140/home-before.png) → [10 after](140/home-after.png) | [80 before](140/neighbour-before.png) → [60 after](140/neighbour-after.png) |
| 160% | [First](160/sotek-detail.png) · [Second](160/sotek2-detail.png) · [Third](160/sotek3-detail.png) · [Fourth](160/sotek4-detail.png) | [40 before](160/home-before.png) → [10 after](160/home-after.png) | [80 before](160/neighbour-before.png) → [60 after](160/neighbour-after.png) |

## Campaign checks

These runs used the local preview pack in an isolated installation with a separate test script. The script staged settlements, corruption and Clan Mors armies on turn one. Battles used the campaign autoresolve button. For discovery we called the registered creation handler and opened the game’s incident directly. The automated campaign tests cover the normal turn 10 threshold, shared 10% roll, eligible owners, geography and recent victory requirement.

- In a fresh Reikland campaign, winning at Itza satisfied the battle requirement. Discovery brought the first unit of Red Crested Skinks and took local Skaven corruption from 100 to 70. Winning at Grunburg left the Pit and all eight readings unchanged.
- The previous local pack supplied three saves. Loading them kept one, two or three Skink units, 70, 40 or 10 local corruption respectively and 80 in the Mosquito Swamps. The third stage waited for another victory before adding the Chief.
- The second sacrifice left adjacent provinces alone. For the third, we set all seven neighbours to 80. A victory at Xlanhuapec reduced each to 60, including both Skaven-held capitals. At 140%, two more victories took them to 40 and 20. The last of these started with zero local corruption.
- We saved at the fourth sacrifice and reloaded at 160%. The Chief and all three Skink units were still present. The next victory again took all seven neighbours from 40 to 20. After resetting River Qurveza to 70 and the Mosquito Swamps to 50, a sixth sacrifice reduced them to 40 and 30. The garrison stayed at 14.
- Reikland also defeated three Skaven armies in separate battles at Xlanhuapec while the Lizardmen held the Pit there. Its garrison rose from 11 to 15. The fourth stage added one unmounted Skink Chief alongside the three units of Red Crested Skinks.
- For a separate check we placed the completed building directly at Copher, the Fortress of Dawn, the Temple of Kara and Xlanzec. Each gained the same four defenders. Each returned to its original strength after removal and a garrison recount.
- At both scales, using the demolition button at Itza charged the displayed 625 gold, cleared the location and returned the garrison to ten units. At 140% another victory left all seven neighbours at 20.
- Transferring Itza to the Chevaliers de Lyonesse removed the Pit, the campaign marker and the four defenders. The next victory at Xlanhuapec left corruption unchanged.

The packed Lua tests also cover several defeated armies in one battle, duplicate force entries, repeated battle notifications, non-Skaven losses and overlapping province links.
