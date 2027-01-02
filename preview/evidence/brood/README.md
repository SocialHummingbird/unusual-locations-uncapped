# 30 · A Squig Infestation

[Gallery image](site-30.png) · [Campaign guide](../../README.md#locations-2130) · [Catalogue](../../../LOCATIONS.md)

The [discovery](140/mine-discovery.png) and [full starting tooltip](140/mine.png) at Black Iron Mine show the same settlement with two points of Population Surplus. The gallery keeps the original painting and icon. The farmer tells his story, then the building explains the Growth penalty and when an event can happen.

## Where it can appear

I ran the [placement search](logs/placement.txt) on the Immortal Empires map. I gave the Empire three eligible minor settlements and controlled the turn and the result of the 5% roll. Turn four gave no roll. On turn five, the search rolled once across all three, picking one settlement on success. It also accepted Black Iron Mine, Barag Dawazbag and Iron Rock separately.

Middenheim failed even with Greenskins next door because it was a provincial capital. Eilhart qualified only after I gave neighbouring Blackstone Post to the Scabby Eye. Occupying the slot stopped further rolls there. These checks used the existing mountain, Badlands and Greenskin neighbour rules. I placed the sheds directly for the remaining tests. Altdorf was useful for sieges but cannot receive the location through the normal search.

## Population Surplus

[New sheds](logs/discovery.txt) with zero, two and five unspent points started with zero, two and three broods. The province kept its points. With the shed in Eilhart, I added two points in Altdorf. The game sent one provincial notification naming Altdorf. Eilhart gained two broods and lost 40 Growth.

I loaded an [r2.11 save](logs/growth.txt) with two broods and a hatch due on turn ten. [Ordering an upgrade](campaign/upgrade.webp) in Eilhart spent a point and 2,000 gold. [Cancelling](campaign/cancel.webp) returned both. The refund and the old hatch date left the count at two. When I ordered the upgrade again, normal Growth earned the point back during that turn. Turn eleven began with two surplus points and three broods.

| Broods | Provincial Growth | 140% | 160% |
| --- | ---: | --- | --- |
| 0/3 | No penalty | [Empty](140/empty.png) | [Empty](160/empty.png) |
| 1/3 | −20 | [During a siege](140/besieged.png) | [One brood](160/one.png) |
| 2/3 | −40 | [Building](140/partial.png) · [Hungry Squigs](140/hungry.png) | [Building](160/partial.png) |
| 3/3 | −60 | [Full](140/full.png) | [Full](160/full.png) |

At maximum surplus, the usual Growth rate reads zero even when the provincial breakdown shows positive Growth. I [measured the thresholds](logs/cap.txt) from zero to five points. In Reikland the fifth point cost **1,875 Growth**. The panel then quoted 2,625 for a hypothetical sixth point. The shed uses the fifth point’s cost and the sum of the provincial Growth factors, beginning the turn after reaching the cap.

I emptied the pens and adjusted net Growth with a test modifier. A turn at zero added nothing. I saved at [1,874/1,875](160/capped.png), reloaded and added one Growth. The result was [one brood](160/capped-hatched.png), zero progress and five surplus points. Automated tests also check that spending surplus or filling the pens clears any excess and that repeated notifications cannot pay twice.

## Greenskins

At the Eagle Eyries, [both orders](campaign/enlist.webp) added units to Grimgor’s army immediately. A Squig Herd used one brood and a Colossal Squig used three. The treasury stayed at 61,000 gold. The [army records](logs/greenskins.txt) include the unit IDs before and after each order. A second Colossal Squig from the same shed was refused. A [full army](campaign/full-army.webp) could take neither order and kept all three broods. A Colossal Squig from elsewhere left the shed’s allowance free. An Empire Lord with room received no unit and kept both broods.

Loading an r2.11 save kept the shed’s Colossal Squig and its empty pens. I repeated the load with a unit hired in the preview. I then set up a new shed, hired a [Colossal Squig](campaign/serving.webp) and refilled the pens using test surplus. [Disbanding it](campaign/disband.webp) immediately [restored the order](campaign/available.webp). The [replacement](campaign/replacement.webp) used all three broods. Over [three more turns](logs/orders.txt) provincial Growth rose from 0 to 90 while surplus stayed at three. The pens stayed empty.

| Scale | Discovery and details | Greenskin orders | Colossal Squig in service |
| --- | --- | --- | --- |
| [140%](logs/140.txt) | [Empire](140/discovery.png) · [Eye](140/partial-detail1.png) · [Greenskins](140/grn-discovery.png) | [Full](140/grn-full.png) · [Eye](140/grn-full-detail2.png) | [Hired](140/grn-in-service.png) · [At maximum surplus](140/grn-capped.png) |
| [160%](logs/160.txt) | [Empire](160/discovery.png) · [Eye](160/partial-detail1.png) | [Full](160/grn-full.png) · [Eye](160/grn-full-detail2.png) | [Hired](160/grn-in-service.png) · [At maximum surplus](160/grn-capped.png) |

## Siege checks · spoilers

I created hostile armies, issued siege or assault orders and used the game’s autoresolve for the battles. The [strength readings](logs/siege.txt) are percentages taken at the start of the siege, before ordinary attrition. The incident **A Hole in the Cattle Shed** reports the actual number released.

| Broods ready | Observed result |
| --- | --- |
| 0 | [An assault with empty pens](campaign/vacant.webp) left all ten units at 100%. No incident. [Defence result](campaign/vacant-result.webp). |
| 1 | After the first besiegers withdrew, a new army arrived the same turn. Its infantry went from 100% to 92%. [Incident at 160%](160/release-one.png). |
| 2 | The infantry went from 100% to 84%. [Incident at 140%](140/release.png). |
| 3 | The infantry went from 80% to 56%. The Lord went from 80% to 55.99%. [Incident at 160%](160/release.png). |

I replayed the [immediate assault](campaign/direct.webp) from the same turn nine save with two broods and with none. WH3 issued both a siege notification and a pending battle notification. The [unit readings](logs/assault.txt) were identical at both stages. Two broods gave one incident. [Altdorf held](campaign/direct-result.webp). The automated test also covers a direct assault reported only through the pending battle.

The script sets a 1% minimum. WH3 rounds the result for some units. The injured infantry regiment read 6% both before and after a full release. The Hellcannon read 83.33% after a two-brood release.

I loaded another [r2.11 save](logs/reload.txt) with [one brood born during the siege](140/besieged.png). The event prompt stayed hidden, as it did with [empty pens](160/besieged.png). I breached the walls and added a Hellcannon to test the [assault](campaign/siege-before.webp). All fourteen units kept their strength. [Winning the defence](campaign/siege-result.webp) cleared the siege and kept the brood. In a separate test I removed the besieging army without a battle. The shed was ready for a new siege that same turn.

## Removal and test setup

[Demolishing the shed](160/remove.png) took exactly 250 gold, from 93,290 to 93,040. [Demolition and transfer to Middenland](logs/removal.txt) both freed the slot and removed the Growth effect and saved record.

I used isolated single-player campaigns in Immortal Empires on Windows build 27229048 under Proton 10, with separate saves and a test script. I skipped unrelated AI turns and reopened discovery messages for the captures. All crops were checked against the 2560 × 1440 game frames. The pack contains no test tools or campaign saves. The public r2.11 pack, Steam and GitHub remain unchanged.

I rebuilt the pack and compared it byte for byte with the one tested. The preview checks passed alongside the base and gallery checks. The [pack comparison](logs/build.txt) covers the earlier local work on locations 24–29 as well as the published archive.
