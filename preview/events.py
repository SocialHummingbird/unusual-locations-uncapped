"""Player-facing outcomes. The bakers’ offer deliberately gives nothing away."""

from locations import DAMAGE, INVESTIGATION_COST, PAIRS
import exchange

DILEMMAS = {
    "loaf": ("loaf", "No Queue This Morning",
             "For once the guild has bread left at noon. The master baker offers to keep the ovens lit at his own expense.",
             ("Disband the guild", "Close the bakehouse and free the site."),
             ("Accept his offer", "Keep the Control bonus. The bakehouse no longer costs you income.")),
    "lanterns": ("lanterns", "Put Out the Lights",
                 "An enemy army is on the road. The lamplighters have their snuffers ready.",
                 ("Douse the lamps", "For two turns your armies here trade the road’s movement and ambush defence for +50 ambush success."),
                 ("Keep them lit", "Enemy armies across the province suffer −30 ambush success and −5 Stealth for five turns.")),
    "muster": ("muster", "Pay Parade",
               "Three companies stand at attention. The men have brought the pay ledgers with them. Several entries predate the town.",
               ("Pay 2,000 gold", "Keep 3 Grave Guard and +2 global recruitment capacity. Gain 1 Wight King. Growth −10, Vampiric corruption +10. All Vampire Counts armies in the province gain +10 Winds of Magic capacity."),
               ("Strike them from the rolls", "Dismiss the company. Gain The Quartermaster’s Ledger, +25 Control and −20 Vampiric corruption immediately.")),
    "coach": ("coach", "A Knock from Inside",
              "The footman empties the third flask. From inside the coach come three sharp knocks. He hands you the key.",
              ("Open the door", "Gain three Heroes: a Vampire (Death), a Wight King and a Banshee.\n\nThe Black Coach stays in the garrison. Vampiric corruption rises to +10 per turn. Control: −5. Diplomatic relations: −5 with all Order factions."),
              ("Burn the coach", "Remove 100 Vampiric corruption across the province. Unlock one regiment of Keepers of the Pyre for recruitment.\n\nThe Remains give −5 Corruption and +5 Control. A Witch Hunter and priests of Sigmar and Ulric replace the Coach in the garrison. New Lords and Heroes here gain Keepers of the Vigil.")),
    "investigate": ("crown", "Antlers in the Treeline",
                    "Your agent has found a trail through the woods. You could take the camp tonight or drive the faithful elsewhere.",
                    (f"Pay {INVESTIGATION_COST:,} gold", "Destroy the camp and free this settlement."),
                    ("Drive them out", "Move the camp to another eligible settlement you own. Its chance of an event stays the same.")),
    "rise": ("crown", "The Red Crown Rises",
             "The horn sounds again. The men at the barricade are beginning to answer it.",
             ("Let them spread", f"Every building here suffers {DAMAGE}% damage. The camp stays but will never rise again. A new camp opens elsewhere in your empire."),
             ("Fight", f"The camp closes. A hostile Great Bray-Shaman attacks with {PAIRS} Marauders, {PAIRS} Ungor Herds and a Jabberslythe.")),
}
# Preserve two-button offers already queued in a save. Fresh offers use the
# full menu appended below, keeping the other locations' junction IDs stable.
for count in range(1, 4):
    DILEMMAS[f"exchange_{count}"] = ("exchange", exchange.TITLE, exchange.STORY,
        exchange.sale(count), ("Examine the standards", "Choose a Magic Standard for each wagon you keep."))

# A choice that cannot be honoured never silently consumes the site.
for event, skip, why in [
    ("investigate", 1, "There is no other eligible settlement for the cult to move to."),
    ("rise", 0, "There is no other eligible settlement for the cult to spread to."),
    ("muster", 0, "The company demands 2,000 gold. The treasury cannot cover the arrears."),
    ("investigate", 0, "The treasury cannot cover the raid."),
]:
    site, title, desc, first, second = DILEMMAS[event]
    choices = [first, second]
    choices[skip] = ("Leave them for now", why + " Reconsider next turn.")
    DILEMMAS[event + "_no" + str(skip)] = (site, title, desc + " " + why, *choices)

INCIDENTS = {
    "launcher": ("scrap", "Mind the Spoon", "The first shot demolished the quartermaster’s office.\n\n"
                 "The Gnoblars are loading what remains of it for the second.\n\n"
                 "Recruitment cost and recruit rank return to normal. One Gnoblar Scraplauncher joins the garrison. "
                 "This province suffers −3 Control."),
    "stromfels": ("stromfels", "Stromfels’ Blessing", "The tide has taken the shrine. {{CcoCampaignEventIncident:FirstTargetName}} has gained both Seafarer and Master & Commander at full rank."),
    "empty": ("exchange", "Nothing to Declare", "The last ruin has been resettled. The salvagers leave with empty wagons."),
    "retire": ("loaf", "The Last Batch", "The ovens are cold. The guild has closed its doors."),
    "walkout": ("lanterns", "Out of Oil", "After two turns of unrest, the lamplighters have abandoned the road."),
    "blocked": ("crown", "No Way Through", "There is no vacant destination and no gold for the raid. The camp remains."),
}
BUNDLES = {}


def add_bundles(**entries):
    """Python rejects repeated keywords within a batch. Check earlier batches here."""
    duplicates = BUNDLES.keys() & entries.keys()
    if duplicates:
        raise ValueError("Duplicate effect bundle keys " + ", ".join(sorted(duplicates)))
    BUNDLES.update(entries)


add_bundles(
    wreck_harbour=("region", "The Wretched Wreck"),
    grafts=("faction", "Rejected Grafts"),
    wagons=("region", "The Carrion Exchange"),
    flasks=("region", "The Black Coach"),
    chance=("region", "A Gnoblar Scrapheap"),
    kit=("region", "Salvaged Equipment"),  # Only for timers already running in old saves.
    dark=("region", "Lamps Extinguished"),
    light=("force", "The Lantern Road"),
    camp=("force", "Red Crown Encampment"),
    salvage=("force", "The Carrion Exchange"),
    arrears=("region", "Pay in Arrears"),
    company_winds=("force", "The Unquiet Company"),
    alignment=("region", "An Unfortunate Alignment"),
    road=("force", "The Lantern Road"),
    winds=("force", "The Crooked Observatory"),
)


from locations import ENDOWMENT, TITHE, MAD_RESERVE, MAD_MISCAST, WORKSHOP_IDLE, WIND_CHANCE

DILEMMAS.update({
    "caps": ("caps", "One Cap Too Many",
             "The growers have packed the caverns with mushrooms. Something is eating its way up through the beds. The Goblins swear they can keep it down if they’re allowed to stay. Your population surplus is safe either way.",
             ("Keep the growers",
              "All armies in this province gain +40 Winds capacity and +40% miscast chance. "
              f"+{2*WIND_CHANCE}% chance of stronger Winds. −10 Control. Both types of Fanatics and a Night Goblin Shaman defend the town. "
              f"Spellcasters you recruit in this province permanently gain +{MAD_RESERVE} reserves for their army and +{MAD_MISCAST}% miscast chance."),
             ("Flush them out", "A Nasty Cave of Squigs replaces the Caverns. The magical effects end. Five Squig Herds replace the Fanatics. −5 Control and −30 growth.")),
    "workshop": ("workshop", "Idle Hands",
                 f"The last job in the book is {WORKSHOP_IDLE} turns old. The master engineer has wrapped his measuring tools in oilcloth. A permanent charter would persuade him to unpack.",
                 (f"Endow the workshop for {ENDOWMENT:,} gold", "Keep the engineers permanently. They will never ask for another payment."),
                 ("Let them go", "The workshop closes. Artillery keeps its ranks. Lords retain Dwarfen Tuition.")),
    "dragon": ("dragon", "The Gauntlet or the Purse",
               "At the crossing the knight waits in absolute silence. His squire points to the gauntlet, then the purse. A line of crimson lances rises from the mist.",
               ("Accept the duel", "A hostile Blood Dragon army will appear in this region. Defeat it to establish a Blood Dragon Keep. The Keep adds 1 unit of Blood Knights to the garrison and +10 Vampiric corruption to this region. From then on, units recruited locally in this province gain a permanent +10% to melee attack and melee defence."),
               (f"Pay the tithe of {TITHE:,} gold", "Concede the challenge. The knight leaves and the crossing reopens. You forfeit the Keep.")),
})
for event, index in [("workshop", 0), ("dragon", 1)]:
    slug, title, text, *options = DILEMMAS[event]
    options[index] = ("Ask for time", "You cannot afford the payment. Reconsider next turn.")
    DILEMMAS[f"{event}_no{index}"] = (slug, title, text, *options)
INCIDENTS.update({
    "keep": ("dragon", "The Empty Saddle", "The gates stand open. A company of Blood Knights bows to the victors. Your new recruits will learn the sword at the Keep."),
    "farewell": ("dancers", "An Empty Clearing", "By dawn the dancers have gone. The tree that has taken their place is older than the town.\n\nA unit of Dryads has joined the garrison. The Wardancers’ ambush defence bonus has ended."),
})
for report in ("feather", "feather_wounded"):
    INCIDENTS[report] = ("roost", "A Feather on the Pillow",
        "The governor finds a single black feather on his pillow.\n\n"
        '{{CcoCampaignEventIncident:ScriptObjectContext(Format("ulu_' + report + '_%d", PrimaryTargetFactionContext.CQI)).StringValue}}')
add_bundles(
    crowmen=("region", "The Moon Empress’s Roost"),
    madcaps=("force", "Mad Cap Mushroom Caverns"),
    manann=("force", "Manann’s Blessing"),
    temple_road=("force", "The Temple Road"),
    toll=("force", "A Blood Dragon’s Challenge"),
    dancers=("force", "The Wardancers’ Warning"),
    # Keep the existing shared Workshop and Stranded Crew record unchanged.
    guns=("region", "The Stranded Crew"),
    morr=("force", "The Black Gate"),
)

DILEMMAS.update({
    "cask": ("cask", "The Last Round",
             "The innkeeper lays a single wooden mallet beside the tap. At the door stand two Rangers with an empty cart. Neither has taken his eyes off the mallet.",
             ("A pint for every soldier", "The visiting Lord gains Regeneration and grants their army immunity to psychology permanently. The cask, income and guards go."),
             ("Send it home unopened", "Rangers’ Rest keeps both guards and the 200 gold per turn. While you own the inn, you can recruit The Caskguard (Bugman’s Rangers) at rank 9.")),
    "arrears": ("arrears", "Eight Centuries in Arrears",
                "The clerk turns over the final page. Stuck to the back is a receipt for the entire sum. After some muttering he asks whether you have considered employing a bridge guard.",
                ("Give them the keys", "The Dwarfen Tollhouse adds 2 Ironbreakers and 1 Organ Gun to the garrison. Enemy armies starting their turn in this region keep the −50% movement penalty."),
                ("With interest, if you please", "Gain 4,000 gold. The Free Bridge gives +20% building income here and +30% movement for your armies starting their turn in this region. Enemies cross freely.")),
    "plaque": ("plaque", "The Great Plan, Upside Down",
               "Three Skinks have turned the table over. One points at a constellation. Another points at your capital. The third is counting the scratches.",
               ("Give back the plaque", "Lose the research bonus. The Skink Embassy replaces the penalty with +40 diplomatic relations with Lizardmen and adds 2 Chameleon Skinks to the garrison. A Skink Priest (Heavens) joins your faction."),
               ("We are still reading it", "Keep Research rate +40. A hostile Saurus Oldblood arrives with 6 Saurus Warriors (Shields), 2 Chameleon Skinks and 2 Stegadons. The penalty to relations with Lizardmen becomes −60 and stays after victory."))
})
INCIDENTS.update({
    "quarry": ("cairn", "Finish the Oath", "The tracks end at a Beastlord’s camp. His herd marches on the settlement. Hold the cairn and destroy his army in battle. Your victorious Lord will cause Terror and gain +20 bonus vs Large. Three units of Giant Slayers will take up the watch."),
    "oath": ("cairn", "Two Skulls on the Cairn", "The Giant Slayers have carved your Lord’s name beneath that of the fallen Dwarf."),
    "flight": ("gyro", "A Slight Rattle", "The pilot has a new rotor and the smith has lost a weathercock. The Bellringers are available to recruit from Regiments of Renown while you hold the Landing Ground. Your armies can now call in two bombing runs per battle in this province."),
    "escape": ("zoo", "Feeding the Exhibits", "The ticket booth is empty. The Beastmaster and all three exhibits are at large. Destroy their army to earn Fear and +25 bonus vs Large for your Lord."),
    "tamer": ("zoo", "The Last Ticket", "Your Lord has settled matters with the Beastmaster. What remains of the crowd wants an encore."),
    "misfire": ("loft", "Return to Sender", "The bird did exactly as it was trained. The main building has suffered 25% damage."),
    "feast": ("kitchen", "Room for One More?", "The splinter is out. The Ogres are still here. They have volunteered to guard the kitchen in exchange for board.\n\nThe garrison gains 3 units of Ogre Bulls. Growth in this province falls by 30 while the Kitchen remains."),
    "dinner": ("kitchen", "The Late Sitting", "A unit of Maneaters (Ogre Pistols) will work for supper. Select a Lord in this region with room in the army to hire them for free. Normal upkeep applies.\n\nThe cook can feed 2 units at a time, including those already in service."),
    "receipt": ("arrears", "An Empty Tollbooth", "The collectors have left in a hurry. The clerk has returned every coin they collected."),
    "woken": ("guardians", "The Walls Have Eyes", "The statues step down from the parapet. A Tomb Scorpion follows them out of the crypt. All seven will now join your sallies."),
    **{key: ("brood", "A Hole in the Cattle Shed",
             "The gates are open. The herders have counted their Squigs out and fervently hope nobody expects them to count them back in.\n\n"
             f"{n} {'brood' if n == 1 else 'broods'} released. Each unit in the attacking army lost up to {8 * n}% of its full strength.")
       for n, key in enumerate(("loose", "loose_two", "loose_three"), 1)},
})
add_bundles(
    aviation=("region", "Air support"), birds=("region", "The Pigeon Loft"),
    pantry=("region", "The Halfling’s Kitchen"), account=("region", "Bridge account"),
    bridge_road=("region", "Crossing the bridge"),
    letters=("region", "The Gilded Table"), tunnels=("region", "Hungry Squigs"),
    watch=("region", "The Sealed Crypt"), crossing=("force", "Crossing the bridge"),
    contract=("region", "Local recruits"), hangar=("region", "The stranded pilot"),
    menagerie=("region", "The Abandoned Menagerie"),
)

DILEMMAS.update({
    "doom": ("prophet", "The End Is Nigh (Again)",
             "The prophet points north. A rank 30 Chaos Lord marches to raze this town with 6 Chosen, 4 Chaos Warriors (Halberds), 4 Chaos Knights, 2 Chaos Spawn, 2 Hellcannons and a Dragon Ogre Shaggoth. Or so he says.",
             ("The doom was imagined", "The Prophet and his followers leave. The collections cease."),
             ("The doom is real", "8 Flagellants defend the town. The garrison is Unbreakable until the invasion ends. Destroy the army and keep the town to found a Shrine to Order (+5 Control, −5 corruption, +5% provincial building income, +10 relations with factions that favour no corruption, trade goods and a Warrior Priest).")),
    "hatch": ("nest", "Still Warm",
              "The Orcs have brought three saddles. The eldest Wyvern has already eaten a rider. Two will stay here either way, producing 6 Exotic Animals at the cost of 30 growth and 6 Control.",
              ("Keep the eyrie", "Flying units recruited locally gain +25% charge bonus. Lords recruited in this province grant +20% Speed to flying units in their army."),
              ("Give the Orcs their pick", "Unlock the Crag-Eater (Feral Wyvern) for recruitment through Regiments of Renown. Only one can serve at a time.")),
    "horses": ("tank", "More Horses",
               "‘Just lend me the teams for an hour.’ The commander looks at the mud. ‘Perhaps two.’ The road reopens either way and you keep the horses.",
               ("Tow it out", "Clear the site and gain one recruitment slot for The Last Tram to Nuln (Steam Tank)."),
               ("Make a blockhouse", "Keep the bombardments and movement penalty. Gain a garrison Steam Tank and +50% ammunition on defence.")),
    "artillery": ("range", "Artillery War",
                  "A Goblin in a singed leather apron has brought you a range chart. He wants to see which of you can hit the town from furthest away.",
                  ("Pound them to dust", "Destroy the proving ground. You keep your artillery."),
                  ("Give ’em a proper target", "Long Range Waaagh! Four guns join the garrison. Keep the strikes. Attrition rises to 4%. −10 Control, −20 growth, −5% building income and +30 relations with Greenskins.\n\nArtillery recruited locally gains +20% ammunition. New Lords grant their artillery +5% range, +10% missile damage and +30% explosive damage.")),
    "patron": ("saint", "Whose Saint Is It Anyway?",
               "The visiting chaplain has counted six fingers on the hand. The pilgrims have asked him to count again. Dedicate the shrine. The collections and Control bonus continue.",
               ("Sigmar", "Reiksguard defend the relic. +5 relations with Reikland."),
               ("The Lady of the Lake", "Grail Knights defend the relic. +5 relations with Couronne."),
               ("Ulric", "Knights of the White Wolf defend the relic. +5 relations with Middenland."),
               ("Ursun", "War Bear Riders defend the relic. +5 relations with the Ice Court.")),
    "pages": ("market", "The Missing Pages",
              "The convoy is home. Several families have asked for the auctioneer’s keys. Others would like his pistols. The search ends and the ledgers lose their value.",
              ("Give them the market square", "The Freedmen’s Quarter keeps the militia and growth. +30% regional building income and +8 Control."),
              ("Arm the rescuers", "Clear the market. Gain three recruitment slots for Stirland’s Revenge. The Lord recovers 30% movement after their first victory on each of your turns.")),
})
INCIDENTS.update({
    "warning": ("bell", "Count the Strokes", "The tenth stroke shattered every window in the market square."),
    "silence": ("bell", "A Quiet Night", "No sound from the belfry. Without the taint of the rats, the stones have fallen in on themselves."),
    "thirteen": ("bell", "Who Rang Thirteen?", "The streets have split open. A Grey Seer and his vermin now hold the capital."),
    "shrine": ("prophet", "See You Next Tuesday", "The survivors have raised a Shrine to Order where the preacher stood. A Warrior Priest keeps watch with four Flagellants."),
    "thawed": ("ice", "A Cloud of Breath", "The first breath sent the cutters running. The second blew the roof off their hut.\n\nA War Mammoth now guards the settlement. Local recruits gain +10 Leadership. Lords recruited here grant Immune to Psychology and +5 Bonus vs. Large to their army."),
    "rising": ("field", "The Roll of the Dead", "A Master Necromancer has taken the four regiments. Destroy his army to remove 60 Vampiric corruption here. Your winning Lord gains Flaming Attacks and +15 melee attack, and their army gains +10 leadership against Undead factions."),
    "burial": ("field", "Present and Correct", "The Grave Guard stay. A Necromancer joins you and you gain one slot for The Claw of Nagash."),
    "pyre": ("field", "Ashes to Ashes", "The dead are quiet again. Their conqueror bears the flame."),
    "horn": ("maw", "A Place at the Table", "The last guest has eaten the benches. A Stonehorn guards the shrine."),
    "snowhorn": ("maw", "Six Plates Down", "The hunters return from the high passes. You gain one recruitment slot for The Snowhorn of Mourn."),
    "banquet": ("maw", "A Table for Twelve", "The guests are full. Your surviving units in the province recover 10% strength. Your armies here can call on The Maw once per battle. The cooks have already started again."),
})
add_bundles(
    chimes=("region", "The Thirteenth Bell"), congregation=("region", "The Last Congregation"),
    eggs=("region", "Wyvern eggs"),
    cutters=("region", "Shelter from the snow"), pilots=("region", "Da Test Pilots"),
    pilgrims=("region", "Pilgrims’ offerings"), roll=("region", "The Roll of the Dead"),
    ledger=("region", "Trade from the deserted market"),
    places=("region", "A Table for Twelve"), roadblock=("force", "The blocked road"),
    proceeds=("force", "The Maw’s share"), regiments=("faction", "Regiments of Renown"),
)

from locations import COMMUNITIES

DILEMMAS.update({
    "ladle": ("cauldron", "The Last Ladle",
              "The physician claims a spoonful saved his life. He will not explain what happened to his assistants.",
              ("Distil a cure", "Remove 50 Nurgle corruption. A Plague Hospital protects your armies and settlements in the province. End the growth penalty, Infections and extra return risk."),
              ("Cultivate the strain", "Keep the brewing effects and triple Nurgle return weight. Enemy armies suffer 10% disease attrition in the province. Nurgle receives 200 Infections a turn in total.")),
    "names": ("residence", "The Last Three Names",
              "Our investigator gains 4,000 XP. The three suspects have scattered. The last page gives enough evidence to pursue them, or enough names to staff a new chapter.",
              ("Rebuild the chapter house", "Gain a Witch Hunter and +1 capacity. Remove 50 of the recorded corruption and 8 per turn. Keep both provincial penalties. Wound the nearest lone enemy Hero here for five turns each turn."),
              ("Follow the suspects", "Close the site. Wound up to three enemy Heroes for five turns. Investigator permanently gains +30% success and −50% costs. Successful hostile actions remove 30 dominant corruption and one enemy cult at the target.")),
    "voice": ("warshrine", "It Knows Your Name",
              "Three victories. Three voices from beneath the altar. The last voice belongs to the Lord standing before it.",
              ("Shatter it", "Remove the shrine and 50 Undivided corruption. The Lord permanently grants Magical Attacks and +15% spell resistance to their army."),
              ("Answer it", "The Lord gains +30% weapon strength, Regeneration and Rampage permanently. Keep enemy attrition. Gain a Warshrine garrison, +10 Chaos relations and +20 Undivided corruption per turn in total.")),
})
for origin, community in COMMUNITIES.items():
    DILEMMAS["refugees_"+origin] = (
        "refugees", "A Street of Their Own",
        f"The {community.people} families have hung their colours over the lane. Their elders ask for a charter. The younger ones have brought their weapons. Either decision ends the housing payments.",
        ("Raise a relief company", f"Clear the site. Gain 2 population surplus, up to the cap, and one permanent recruitment slot for {community.title}. Normal costs apply."),
        ("Give them a charter", f"Keep +80 growth and gain 2 {community.label} in the garrison. In this province {community.benefit}"))
INCIDENTS.update({
    "splinter": ("pilgrims", "A Splinter of the Lance", "The first Grail Knight knelt before the splinter. The pilgrims began laying the foundations that afternoon.\n\nGrail Knights join the garrison. Cavalry recruited locally gain +30% charge bonus. Lords recruited here grant Magical Attacks to cavalry in their army."),
    "champion": ("pit", "Who’s Next?", "The crowd wanted a rematch. The other fellow had to be carried out in a bucket.\n\nYour first champion grants +1 unit capacity for Krimson Killerz. Every third local melee infantry recruit continues to gain +5 ranks."),
    "breach": ("burrow", "Scratching at the Bricks", "A Master Assassin, 6 Gutter Runners and 2 Death Runners have emerged. The burrow has collapsed. Destroy this army to earn Stalk and Vanguard Deployment for your Lord."),
    "tunnels": ("burrow", "Through the Rat Runs", "Your victorious Lord has learnt how to disappear in broad daylight, gaining Stalk and Vanguard Deployment permanently."),
    "summons": ("warshrine", "Three Offerings", "The shrine waits. End a turn in the region with the Lord who will answer it."),
})
add_bundles(
    brew=("region", "The plagues of Nurgle"), cases=("region", "The Witch Hunter’s case"),
    watched=("force", "Under suspicion"),
    race=("region", "Who’s Next?"), favours=("region", "Offerings to the Warshrine"),
    passage=("region", "The tunnel roads"), charter=("region", "A Street of Their Own"),
    quarantine=("region", "Plague Hospital"), breach_warning=("region", "Skaven below"),
)

# Site and event share a key in batch six. Keep names separate from the
# trigger notices so the player sees the offer only on opening the dilemma.
DILEMMAS.update({
    "giant": ("giant", "Let Sleeping Giants Lie",
              "A head the size of a haywain appears over the palisade. He wants breakfast. The brewer has a suggestion of his own.",
              ("Feed him", "Keep one Giant in the garrison and −20 growth permanently. The road reopens and he will sleep soundly."),
              ("Get him drunk", "Spend 500 gold. He recalls the ancient memories of his people. Gain +20% research for ten turns. The Giant leaves and the road reopens.")),
    "renderers": ("renderers", "A Matter of Taste",
              "A representative of the Grandmarkt Gourmand Club of Altdorf has heard of our particularly fine Trolls. He offers to buy the lot, vats and all.",
              ("Accept the offer", "Receive 10,000 gold. Close the renderers and end all their effects."),
              ("Turn them down", "Pay 2,000 gold. Keep −30 growth, Regeneration and 25% weakness to fire for all armies in the province. No more Troll armies will appear.")),
    "waystone": ("waystone", "The Great Vortex",
              "The last stain has faded from the land. With the right tools the crack might be sealed. A hammer would suffice for the alternative.",
              ("Restore the stone", "End the Winds penalty. Gain +15 Untainted in total."),
              ("Shatter it", "A permanent fissure grants all armies in this province +40 Winds reserve capacity. Lose the cleansing and add +10 of one random corruption each turn.")),
    "curios": ("curios", "Everything Must Go!",
              "The market has sold its last curiosity. The proprietor offers us a very good price for the stall. His cousins are already unloading another cart.",
              ("Give them a lease", "Produce six of each of the same three resources. Pay 300 gold per turn in total. Receive a new magical item every ten turns."),
              ("Send them away", "Receive an extra rare item. The market closes and the payments end.")),
    "gallows": ("gallows", "A Shortage of Criminals",
              "The cells stand empty. The hangman has sent in a list of volunteers. Several names have been crossed out in the same hand.",
              ("Stop the executions", "Remove the tree. End the Control, growth, corruption and ambush effects."),
              ("Leave it to the dead", "Lose the Control bonus and growth penalty. Keep +20 Vampiric corruption and +10% friendly ambush success. Three Cairn Wraiths and two Hexwraiths join the garrison.")),
    "runaway": ("runaway", "Off the Chain",
              "The smith has a length of black iron ready. He wants his fee in perpetuity. The cannon has begun to wag its tail.",
              ("Reinforce the chains", "Pay 50 gold a turn. Keep the Hellcannon, −5 Control, +5 Undivided corruption and −5 Chaos Dwarf relations. End the risk."),
              ("Let it loose", "Lose the location and face a hostile army with Hellcannons. Defeat it to recruit The Soul of Damnation or add one more place for it.")),
    "anvil": ("anvil", "The Smith’s Due",
              "Ten regiments equipped, and not a single farthing paid in guild dues. The smiths would like either a pension or a very large hammer.",
              ("Pay the smiths", "Pay 100 gold per turn. Local recruits keep gaining +10 armour and +10% base weapon damage. Retain −10% building income and −2 Control."),
              ("Break the Anvil", "Receive a rare weapon. Lose the location. Units already trained keep their improvements.")),
    "door": ("door", "What’s on the Other Side?",
             "There is a polite cough from the empty field. A key turns in the lock. Our visitor has a hand on the latch.",
             ("Open it", "The visiting Hero gains five ranks and a permanent trait granting +15% action success and +20 Winds reserve capacity for their army. The Door disappears."),
             ("Seal it", "Replace the Door with a Sealed Threshold granting +5 Untainted and −30% enemy Hero action success in the province."),
             ("Best Leave It Alone…", "Keep +20% research, +5 Tzeentch corruption and −5 Control indefinitely. No further visitors will trouble the Door.")),
    "riddle": ("riddle", "Oh! We Know This One!",
               "Our latest discovery answers part of their riddle. The Horrors arrive at the gates, delighted, with eight hundred and eighty-eight supplementary questions.",
               ("Help them", "Lose 100 percentage points of research rate for ten turns. The cave empties. An immortal rank 15 Exalted Horror Hero joins you with the Nearly There trait, granting +10 research while active."),
               ("Tease them", "The Cave of Befuddlement keeps all existing effects, adds +10 research and houses one regiment each of Blue, Pink and Exalted Pink Horrors.")),
})
for event in ("giant", "renderers"):
    site, title, story, first, second = DILEMMAS[event]
    DILEMMAS[event+"_no1"] = (site, title, story, first, ("Ask for time", "Insufficient funds. Reconsider next turn."))
INCIDENTS.update({
    "trolls": ("renderers", "Some Assembly Required", "The vats have grown legs. A hostile army of Trolls is on the loose. Defeat it to hear an offer."),
    "boiling": ("curios", "Something for the Mantelpiece", "Beneath three layers of sacking lies a magical item. The bill for the sacking will follow."),
    "unleashed": ("runaway", "Fetch!", "The Hellcannon has found friends. Defeat their army to claim The Soul of Damnation."),
    "damnation": ("runaway", "The Soul of Damnation", "Your faction can now hire one more regiment of The Soul of Damnation."),
    "insult": ("blackgrail", "An Insult to My Honour!", "Ten turns and not one challenger. Deeply offended, the Knight has left his post and turned his lance towards the gates."),
    "grave": ("blackgrail", "The Last Crossing", "The Black Grail Knight lies beneath the bridge. The road is open again."),
    "powder": ("cellars", "A Particularly Loud Goodbye", "The cellars have exploded. Every building still standing has been damaged and the looters have lost a quarter of their strength."),
    "ruins": ("cellars", "Nothing Left to Sack", "The enemy razed the town. The powder took their army with it."),
})
add_bundles(
    memories=("faction", "The Giants Remember"), answers=("faction", "Eight Hundred and Eighty-Eight Questions"),
    fat=("force", "Troll fat"), blocked_road=("force", "The Sleeping Giant"),
    vow=("force", "None shall pass"), stone_winds=("force", "The Waystone"),
    noose=("force", "The Gallows Tree"), bickering=("force", "A Bickering of Horrors"),
    goods=("region", "Gnoblar goods"), lastnight=("region", "Last night at the inn"),
    rift=("region", "A Magical Fissure"), threshold=("region", "The Sealed Threshold"),
    cellar_shot=("region", "Blackpowder Cellars"),
)

DILEMMAS.update({
    "derby": ("derby", "Once More Round the Bakery",
              "The winning driver has been found in the flour bin. He would like to go round again.",
              ("Maintain the races", "Unlock Da Last Lap Ladz for recruitment. Remove the Control penalty. Races still damage a building every 5 turns. Keep −10% building income, the garrison and current training."),
              ("Establish a proper circuit", "End the damage. Keep −5 Control, −10% building income and the garrison.\n\nCavalry and chariots recruited locally gain +50% charge bonus. New Lords grant them +40% Speed in their army. Existing units and Lords keep their original bonuses.")),
    "strongbox": ("strongbox", "A Taste for Enchantment",
                  "Someone left a chain on the lid. It has eaten all the links except the one with the padlock.",
                  ("Chain it shut", "Receive a unique magical item. Remove the Strongbox and all its effects."),
                  ("Continue feeding it", "Gain another rare item every three salvages. Chaos Undivided corruption rises to +15 in total. Keep the other effects.")),
    "altar": ("altar", "An Unfortunate Matter of Seniority",
              "By the articles of war the newly promoted General now outranks half the army. The other half are standing to attention.",
              ("Return the Goat", "Keep the shrine. One unit each of Khorngors, Pestigors, Tzaangors and Slaangors joins the garrison. Unlock The Witnesses immediately."),
              ("Promote the Goat", "Replace the follower with the rank 7 Legendary Hero, the Unslain Goat. Clear the altar. Unlock The Witnesses at Hero rank 20.")),
    "ribs": ("ribs", "Who Wakes the Mountain?",
             "The eighth arch ends in a shoulder blade. Your scouts have uncovered the remains of a Dragon Ogre Shaggoth.",
             ("Leave them intact", "Keep +2,000 defensive supplies, +40 defender armour and 8 Exotic Animals each turn."),
             ("Unearth the Shaggoth", "Lose the supplies. Retain +40 armour for defenders. Local recruits gain +3 armour per rib (+24 in total). Produce 10 Exotic Animals and +5 of each Chaos corruption. All armies in the province gain 3 uses of Chain Lightning per battle. Demolition costs 15,000 gold.")),
})
INCIDENTS.update({
    "tracks": ("footprint", "The Other Foot", "Every building took 50% damage. Armies in the region lost a quarter of their strength. Gork has finished walking."),
    "footsie": ("footprint", "It Was Mork’s!", "The gods have settled their differences on top of the town. Three Savage Orc units guard the shrine."),
    "collapse": ("pocket", "Outside of Time", "The spellcaster will return critically wounded, with one free Dance of Despair each battle."),
    "broken": ("chains", "The Last Link Snaps", "For ten turns all armies in this province suffer 5% attrition, even with immunity. The Winds can never fall below Tempestuous again."),
    "mirror": ("glass", "One More Than a Reflection", "The other army has marched out to hunt the nearest Book of Nagash. Check your baggage."),
    "mascot": ("altar", "Regimental Mascot", "The Goat has joined the army. Six victories will settle its commission. You may transfer it between Lords."),
    "witnesses": ("altar", "The General’s Escort", "The Witnesses can now be recruited from the Regiments of Renown panel."),
})
for _name in ("footprint", "tracks", "pocket", "rewound", "glass", "colours", "sawbones", "altar", "bones", "chains", "gales", "storm", "study", "watch", "ribguard", "standard", "disaster"):
    add_bundles(**{"seven_" + _name: ("region" if _name in ("standard","disaster") else "force", {
        "gales": "A Tempest in Chains", "ribguard": "The Ribcage", "disaster": "An Agricultural Disaster",
        "study":"Accelerated Time", "watch":"The Cairn of Lost Colours", "standard": "Lost Colours", "storm": "Storm of Magic"}.get(_name, _name.title()))})

DILEMMAS.update(exchange.offers())

# Preserve the old first deferral key and the IDs of every existing choice.
for missed, cost in enumerate((
    "Miss your first payment. Control −5 per turn until settled. The quartermaster returns next turn.",
    "Miss your second payment. Control stays at −5. Vampiric corruption rises to +16 in total. A third refusal will provoke a revolt.",
    "The company will desert. The location will be lost and a hostile undead army will attack this settlement.",
)):
    label = "Leave them for now" if missed < 2 else "Refuse them a third time"
    suffix = ("no0", "late", "last")[missed]
    DILEMMAS["muster_" + suffix] = (*DILEMMAS["muster_no0"][:3], (label, cost), DILEMMAS["muster"][-1])

# Append the new incidents after the released junctions, even though the troupe
# belongs to the second batch. The key for the old departure stays valid.
DANCE_PICTURES = {"farewell": "clearing", "last_step": "glade", "troupe_returns": "dancers"}
INCIDENTS.update({
    "troupe_returns": ("dancers", "From the Wings",
                       "A child points out that the oak has gone. Behind her, someone laughs.\n\n"
                       "Two units of Wardancers replace the Dryads. Your armies in this region regain +40% ambush defence chance."),
    "last_step": ("dancers", "The Last Step",
                  "The performance ended long ago. Yet whenever the drums of war sound, the dancers return. They still wear your colours.\n\n"
                  "All armies gain Loec’s Encore permanently (1 use per battle). "
                  "You can recruit Loec’s Last Masque."),
    "dance_broken": ("dancers", "The Drums Fall Silent",
                     "The hosts have scattered. The dancers bow to an empty field and slip away between the trees.\n\n"
                     "The Last Dance has ended without a defence of the settlement."),
})
DANCE_PICTURES["dance_broken"] = "last_dance"
for _key, _enemy in (("chaos", "Warriors of Chaos and Daemons"), ("nagash", "Undead"), ("skaven", "Skaven")):
    DANCE_PICTURES["dance_" + _key] = "last_dance"
    INCIDENTS["dance_" + _key] = ("dancers", "The Last Dance",
        "“You have already seen how this ends.”\n\n"
        f"Two armies of {_enemy} march to raze " + "{{CcoCampaignEventIncident:FirstTargetName}}. "
        "You have 5 turns to prepare. Hold the settlement against both armies.")
add_bundles(loec_watch=("region", "The Last Dance"), loec_defence=("force", "The Last Dance"),
            loec_victory=("faction", "Loec’s Encore"))
add_bundles(caskguard=("faction", "Rangers’ Rest"), bellringers=("faction", "Gyrocopter Landing Ground"))

DILEMMAS["strokes"] = (
    "bell", "Count the Strokes",
    "The tenth stroke shattered every window in the market square. The townsfolk swear that something beneath the cobbles answered.",
    ("Pull down the tower!", "Remove the Bell free of charge. Every other building in the settlement loses 50% of its maximum health, except the main settlement building."),
    ("Let it ring.", "Keep the Bell, its income, Winds of Magic bonus and current tolls. The bell can ring again next turn. You can still pay to demolish the tower."),
)
INCIDENTS.update({
    "bell_assault": ("bell", "The Thirteenth Toll",
               "The tower vanishes into a pit. From the darkness below comes the sound of thirteen thousand claws on stone.\n\n"
               "A Grey Seer leads a Skaven assault on {{CcoCampaignEventIncident:FirstTargetName}}. Defend the settlement!"),
    "cracked": ("bell", "The Cracked Bell",
                "The Grey Seer is gone. His bell still answers to a sharp blow with a hammer.\n\n"
                "Skaven corruption −13 per turn. Winds of Magic power reserve capacity +13 for your armies in this province. "
                "The defenders of this settlement can cast The Dreaded Thirteenth Spell once per battle."),
    "scattered_rats": ("bell", "Back to the Tunnels",
                       "The scratching beneath the streets has stopped. Only a hole in the cobbles marks the spot where the tower stood."),
})
add_bundles(cracked=("force", "The Cracked Bell"), shard=("region", "The Cracked Bell"))
