"""Native settlement notices. These keys never go in a bonus or a campaign bundle."""

from dataclasses import dataclass

from locations import ALIGNMENT, ATTRITION, MAD_MISCAST, MAD_RESERVE, TRAINING, WORKSHOP_IDLE

EXPENSIVE = "wh3_main_foreign_removal_extremely_costly_dummy"
SCOPE = "region_to_region_own"


@dataclass(frozen=True)
class Notice:
    key: str
    text: str = ""
    icon: str = "diplomacy"
    colour: str = "yellow"
    detail: str = ""
    condition: str = ""
    live: bool = False


def decision(key, text, condition="", detail=""):
    """One pending decision replaces its trigger, including on a saved site."""
    return live("decision_" + key, text, "diplomacy", detail, condition=condition)


def live(key, fallback, icon="growth", detail="", colour="yellow", condition=""):
    return Notice(key, fallback, icon, colour, detail, condition, True)


def benefit(key, text, icon, detail="", condition=""):
    return Notice(key, text, icon, "green", detail, condition)


def danger(key, text, icon="attrition", detail="", condition=""):
    return Notice(key, text, icon, "red", detail, condition)


def hint(key, text, detail="", condition=""):
    return Notice(key, text, detail=detail, condition=condition)


CORRUPTIONS = ("skaven", "vampiric", "chaos", "khorne", "slaanesh", "nurgle", "tzeentch")
CONDITIONS = {
    "ulu_uneasy": ("Region.PublicOrder >= -50 && Region.PublicOrder < 0", "When Control is between −50 and −1"),
    "ulu_prophecy": ("Region.PublicOrder >= 100 && " + " && ".join(
        f'Region.Province.PooledResourceContextForKey("wh3_main_corruption_{k}").Total == 0' for k in CORRUPTIONS),
        "When Control is 100 and all corruption is at zero"),
    "ulu_surplus_four": ("Region.DevelopmentPoints >= 4", "When population surplus is 4 or more"),
}

# One name for each distinct defender. Count duplicates from the building's
# armed citizenry list, including units that share a card but have different keys.
STORIES = {
    "company": "The pay chest is empty. The names on the muster roll have been written in ink this time.",
    "growers": "The court wizard has taken to wearing a hood. His new assistants are very particular about the light.",
    "squigs": "The growers have fled. The Squigs ate the last of the props yesterday.",
    "crypt": "The cemetery register lies open on the gatepost. Someone is ticking off the names as they leave.",
    "sotek2": "A second cohort files up the steps. The priest has sent for a bigger whetstone.",
    "sotek3": "There’s no more room on the steps. The priest says there’s plenty on the altar.",
    "guild": "A guild seal hangs above the door. The prototype has acquired a second barrel.",
    "keep": "The challenger’s gauntlet hangs above the gate. At dusk the students file into the yard.",
    "rest": "The last drop went to the innkeeper. He’s expecting a fresh delivery from the mountains.",
    "oath": "A second axe rests upon the cairn. The hoofprints end here.",
    "airfield": "The pilot has returned the spanner. He’d now like to borrow the entire meadow.",
    "regulars": "The cook has ordered a larger spit. His regulars have ordered a second breakfast.",
    "tollhouse": "The Dwarfs have stamped the invoice paid. They’ve also brought an Organ Gun, just in case.",
    "bridge": "The toll chain has been taken down. The road is busy again.",
    "embassy": "The Skinks have accepted the apology. They have yet to return the merchant’s best tablecloth.",
    "study": "The scholars work behind locked doors. A small blue handprint has appeared on the window.",
    "awake": "The stone feet have worn a path from the crypt to the gate.",
    "silent": "The passage down to the crypt has fallen silent.",
    "order": "The world survived Tuesday. On Wednesday the congregation laid the first stone.",
    "chick": "Two eggs remain. The first hatchling has eaten its shell and half the nest.",
    "pair": "Two hungry heads peer over the rim. Something is tapping inside the last egg.",
    "eyrie": "Instructors come from miles around to watch the Wyverns dive.",
    "roosted": "The Orcs have chosen their mount. The remaining two are distinctly put out.",
    "blockhouse": "The commander has stopped asking for a tow. The masons are building round him.",
    "thaw": "The ice has melted. The graveyard is full of enormous footprints.",
    "waaagh": "Both batteries have agreed a range. Nobody has thought to tell the village in between.",
    "sigmar": "The priests have found a hammer callus on the palm. The matter is settled.",
    "lady": "A drop of clear water rests in the palm. No one has seen it dry.",
    "ulric": "The wolves of Middenheim bowed their heads as the reliquary passed.",
    "ursun": "The hand was warm throughout the blizzard. The bear beside it has yet to stir.",
    "barrow": "Four regiments answer the roll each evening. No one has missed a muster.",
    "feast": "The Stonehorn has been tethered outside. The cooks think it best to keep it out of sight of the guests.",
    "quarter": "The auctioneer’s bell now calls the muster.",
    "chapel": "The splinter rests behind glass. The pilgrims have moved their beds into the nave.",
    "hospital": "The copper has been scoured bright. Clean linen boils in it day and night.",
    "strain": "A second ladle hangs beside the pot. There’s a queue for seconds.",
    "chapter": "A fresh register lies open by the fire. The first page is already full.",
    "consecrated": "New bearers have shouldered the altar. The voice that answers is their own.",
    "free": "The bread still comes out hot at dawn. The governor hasn’t seen a bill in weeks.",
    "launcher": "The Gnoblars have run out of scrap. The governor has taken to counting his cutlery.",
    "retinue": "The carriage curtains are open. A footman is counting the guests.",
    "remains": "Three men stand watch over the ashes. None will take the night watch alone.",
}

# Discovery text stays separate from the short, italic building description.
DISCOVERY = {
    "coach": "A Black Coach guards the settlement. Each battle in the region fills a blood flask. The third brings a decision.",
    "dragon": "Your armies starting here lose 50% movement. One of your Lords can answer the challenge here from your next turn.",
    "cairn": "Three Slayers stand guard. Your next victory in the province starts a hunt. Expect a hostile army.",
    "nest": "Each of your victories in this or an adjacent province hatches an egg. The third hatch brings a decision.",
    "field": "Another regiment of Grave Guard joins the garrison each turn, up to four. On the following turn, whoever called the roll will have an answer.",
}


def flavour(item):
    if item.key.startswith("charter_"):
        return "The keys still hang by the gate. One by one they are finding new doors."
    return STORIES.get(item.key, item.story)


def discovery(item):
    return item.story + "\n\n" + DISCOVERY.get(item.key, item.rules)


NOTICES = {
    "beacon": [
        danger("wrecks", f"Attrition {ATTRITION}% per turn for all armies at sea off this port, including your own. Docked armies are safe.",
               detail="Only the sea region served by this port is affected. A Temple of Manann protects its owner’s armies."),
    ],
    "exchange": [
        benefit("salvage", "Post-battle loot +50% for your armies in this province", "treasury"),
        live("wagons", "Wagons filled in region effects", "treasury"),
        decision("exchange", "Each of your victories in this province fills a wagon. Three full wagons or resettling the last ruin trigger a dilemma. If all wagons are empty, the traders leave without paying."),
    ],
    "observatory": [
        danger("alignment", f"{ALIGNMENT}% chance each turn of +100 Tzeentch corruption for one turn. "
               "All susceptible Lords leading armies in this region then gain the Corrupted by Tzeentch trait, even enemies.",
               "corruption_tzeentch", "One roll at the start of the settlement owner’s turn affects all eligible Lords, even below 50 Tzeentch corruption. "
               "Warriors of Chaos, Norsca, Beastmen, Daemons of Chaos, Tzeentch and Chaos Dwarfs are exempt."),
        benefit("winds", "Winds of Magic reserve capacity +30 for five turns for your armies starting here",
                "magic", condition="TzeentchCorruption50"),
    ],
    "lanterns": [
        live("road", "Movement range +30% for your armies starting here", "campaign_movement", colour="green"),
        live("attack", "An enemy army triggers a dilemma on arrival or if already here at the start of your turn", "diplomacy"),
        danger("dark", "The lamplighters leave after two consecutive turns below 0 Control", "public_order"),
        live("lit", "Ambush defence +50% for your armies starting here", "icon_effects_ambush",
             colour="green", condition="PublicOrderGreaterThan50"),
    ],
    "muster": [decision("muster", "A dilemma follows after 5 turns, or sooner if you successfully defend this settlement")],
    "stromfels": [
        hint("blessing", "At turn start, one of your Lords in this province gains the Seafarer and Master & Commander traits at full rank",
             "The shrine chooses at random among Lords leading armies who lack either trait at full rank."),
        hint("departure", "The shrine waits for an eligible Lord, chooses one at random and then closes"),
    ],
    "crown": [
        benefit("crown_ambush", "Ambush success +10% for all armies in this province, including enemies", "icon_effects_ambush"),
        benefit("crown_stealth", "Stealth +1 for all armies in this province, including enemies", "cult"),
        live("rising", "2% chance each turn of an uprising. A dilemma lets you decide how to respond.", "cult"),
        live("investigate", "End a turn here with a Hero outside an army to investigate. A dilemma follows next turn.", "diplomacy"),
        Notice(EXPENSIVE),
    ],
    "pits": [
        benefit("thing", "Recruit The Thing-Thing as a Regiment of Renown. Skaven gain one extra slot.", "unit_capacity",
                "Recruitment costs and upkeep still apply."),
        danger("rampage", "At least 2% attrition each turn for all armies outside settlements in this province, even if immune",
               condition="SkavenCorruption100"),
    ],
    "caps": [decision("caps", "The growers will present a dilemma. Your choice can give new spellcasters in this province a permanent trait.", "ulu_surplus_four")],
    "growers": [
        benefit("taste", "Spellcasters recruited in this province gain the permanent trait A Taste for Mad Caps. "
                f"Winds of Magic reserve capacity +{MAD_RESERVE} for their army, miscast chance +{MAD_MISCAST}% for the caster.", "experience"),
    ],
    "roost": [
        danger("spies", "Factions of Grand Cathay can see armies here", "cult"),
        benefit("crowmen", "Enemy Hero action success chance −40% here", "defence"),
        hint("crow", "1% chance per turn to assassinate one random enemy Hero in your lands. Immortal Heroes are wounded for five turns.",
             "One roll covers all unwounded Heroes of factions at war with you in regions you own."),
        danger("scattered", "The Crowmen leave if the settlement is sacked", "cult"),
    ],
    "garden": [
        benefit("morr", "Raise Dead is blocked here. Battles in this region supply no corpses.", "defence",
                "The Vampire Counts and Vampire Coast cannot use the Raise Dead button here."),
    ],
    "crypt": [benefit("bodies", "Corpses +100 per turn in this province", "corruption_vampiric")],
    "workshop": [decision("workshop", f"A dilemma follows after {WORKSHOP_IDLE} turns without completing an artillery order in this province. A completed order resets the count.")],
    "akshina": [
        benefit("expose", "Enemy ambushes exposed here and in adjacent regions at turn start", "icon_effects_ambush"),
        danger("kislev", "Kislevite factions can see your armies here", "cult"),
        hint("training", f"Each of your Lords in this province has a {TRAINING[0]}% chance per turn of gaining the Assassin Training trait, rising to {TRAINING[1]}% in a settlement",
             "Each Lord with an army who lacks the trait gets a separate roll at the start of your turn."),
        danger("raided", "A sack or a successful enemy Hero action here closes the safe house", "cult"),
    ],
    "manann": [
        benefit("tides", "Movement range +30% for your armies starting in this province", "campaign_movement"),
        benefit("shelter", "Your armies ignore sea attrition off this province and in adjoining seas", "defence",
                "Covers the province’s coastal sea regions and the seas adjoining them, even within reach of a False Beacon."),
        danger("port", "A sack or the loss of the working port ends the blessing", "construction"),
    ],
    "dragon": [
        danger("tithe", "Movement range −50% for your armies starting here", "campaign_movement"),
        live("challenge", "From next turn, a dilemma awaits the first of your Lords here", "diplomacy"),
    ],
    "keep": [
        benefit("duellists", "Melee attack and melee defence +10% permanently for units recruited in this province", "melee"),
    ],
    "dancers": [
        benefit("dance", "Ambush defence +40% for your armies in this region", "icon_effects_ambush"),
        hint("last_dance", "The troupe leaves after the first defence of this settlement"),
    ],
    "cask": [decision("cask", "End a turn here with one of your Lords to trigger a dilemma next turn. That Lord can gain a permanent trait.")],
    "rest": [benefit("rangers", "Select a Lord here to hire up to two rank 5 Bugman’s Rangers for 800 gold each", "army",
                     "Normal upkeep applies.")],
    "cairn": [
        live("hunt", "Your next victory in this province starts a hunt. A hostile army will appear.", "army", colour="red"),
        benefit("hunt_prize", "Destroy that army to earn a trait for your victorious Lord. The Second Ghorgon grants Terror and +20 bonus vs Large.", "experience",
                "Keep the cairn until your Lord has destroyed the army. A retreating army can still return."),
    ],
    "gyro": [
        benefit("bombs", "Gyrocopter Bombs ×2 when defending this settlement", "general_ability"),
        hint("pilot", "Complete construction or repairs here, or end a turn here with artillery, to gain Gyrocopters (Brimstone Guns)"),
        hint("pilot_wait", "If there is no room in your army, the pilot waits here for five turns"),
    ],
    "airfield": [
        benefit("airfield", "Gyrocopter Bombs ×2 per battle for your armies in this province", "general_ability"),
        live("reserve", "Select a Lord here to collect the Gyrocopters before they leave", "army"),
    ],
    "zoo": [
        live("risk", "The escape risk depends on Control", "attrition"),
        danger("escape", "If the beasts escape, the Menagerie closes and they form a hostile army"),
        benefit("escape_prize", "Destroy that army to earn a trait for your victorious Lord. The Last Ticket grants Fear and +25 bonus vs Large.", "experience"),
        danger("low", "10% chance of escape per turn", condition="ulu_uneasy"),
        danger("riot", "25% chance of escape per turn", condition="PublicOrderLessThan-50"),
    ],
    "loft": [
        benefit("pigeons", "Pigeon Bombs ×3 when defending this settlement", "general_ability"),
        benefit("pigeon_hero", "Heroes recruited in this province gain the trait A Bird in Hand and keep one extra Pigeon Bomb per battle", "general_ability"),
        hint("siege", "Each turn under siege, an 80% chance the besieging army loses 10% strength"),
        danger("misfire", "Otherwise (20%) the main settlement building takes 25% damage", "construction"),
        danger("sack", "A sack closes the loft", "construction"),
    ],
    "regulars": [live("stock", "Select a Lord here to hire waiting Maneaters", "army", "Once two units are waiting or in service, cooking stops until there is room.")],
    "arrears": [
        danger("deduction", "The collectors take 40% of this region’s building income per turn", "treasury"),
        live("paid", "Gold collected in region effects", "treasury"),
        decision("arrears", "A dilemma follows when the collectors have taken 2,000 gold"),
        hint("refund", "If the last Dwarf faction you know dies out, the collectors leave and return your gold"),
    ],
    "bridge": [benefit("bridge", "Movement range +30% for your armies starting here", "campaign_movement")],
    "plaque": [
        live("learned", "Technologies completed in region effects", "experience"),
        live("relations", "Relations with Lizardmen −10 per completed technology", "diplomacy"),
        decision("plaque", "The third technology you research triggers a dilemma"),
    ],
    "guardians": [
        hint("walls", "The statues defend intact walls against assault, but cannot sally out"),
        hint("awaken", "Repel an assault on the settlement to awaken them"),
    ],
    "silent": [live("silent", "The guardians need walls and cannot sally while asleep", "defence")],
    "awake": [benefit("awake", "While the walls stand, the guardians also join sallies", "defence")],
    "brood": [
        live("broods", "Broods ready in region effects", "growth", "One brood hatches every two turns, up to three. Using a brood makes room for another."),
        live("appetite", "Growth −20 per brood in this province", "growth"),
        live("release", "Once per siege, all broods attack the besiegers for 8% damage each", "attrition"),
        live("squig_hire", "Broods feed the infestation", "army"),
    ],
    "prophet": [
        benefit("faith", "The garrison is Unbreakable", "defence", condition="PublicOrderLessThan0"),
        hint("fervour", "Six Flagellants at −25 Control or below, eight at −50 or below",
             "These totals replace the previous garrison. Every successful settlement defence restores 25 Control."),
        live("prophecy", "A dilemma follows at the start of your turn", "diplomacy", condition="ulu_prophecy"),
    ],
    "nest": [
        live("eggs", "Eggs hatched in region effects", "growth"),
        decision("nest", "Each of your victories in this or an adjacent province hatches an egg. The third hatch triggers a dilemma."),
        live("hatchlings", "Each of the first two adds a Feral Wyvern to the garrison, +3 Exotic Animals, −15 growth and −3 Control", "army"),
    ],
    "eyrie": [benefit("eyrie", "Flying units recruited in this province gain +20% speed and +25 charge bonus permanently", "army")],
    "roosted": [benefit("wyvern", "Recruit the Crag-Eater as a Regiment of Renown", "unit_capacity")],
    "tank": [decision("tank", "End a turn here with two or more cavalry or chariot units in one army to trigger a dilemma next turn")],
    "blockhouse": [benefit("ammo", "Ammunition +50% when defending this settlement", "artillery")],
    "ice": [hint("thaw", "A battle here involving artillery on either side frees the Mammoth. It joins the garrison and the gold and trade goods stop.")],
    "thaw": [live("mammoth", "Norscan chieftains can hire another Regiment of Renown", "unit_capacity"), benefit("tusk", "Units recruited in this province gain Immunity to Psychology", "defence")],
    "range": [decision("range", "End a turn with artillery garrisoned in this settlement to trigger a dilemma next turn")],
    "waaagh": [
        benefit("gun_range", "Range +5% and ammunition +10% for artillery recruited in this province", "artillery"),
        benefit("gun_damage", "Missile damage +10% and splash damage +30% for the same artillery", "artillery"),
        danger("gun_accuracy", "Accuracy −30% for that artillery. All five changes are permanent.", "artillery"),
    ],
    "saint": [decision("saint", "A visit from a non-player Empire, Bretonnian or Kislevite army triggers a dilemma while a religious building stands here")],
    "field": [
        live("guard", "One regiment of Grave Guard joins the garrison each turn, up to four", "army"),
        live("roll_call", "After the fourth regiment arrives, an event follows at the start of your next turn", "diplomacy"),
        live("pyre", "Destroy the risen army to give your victorious Lord the Keeper of the Pyre trait and remove 60 Vampiric corruption from this province.",
             "experience", "Your victorious Lord gains Flaming Attacks and +15 melee attack. Their army gains +10 leadership against Undead.", "green"),
    ],
    "market": [
        live("trade", "Your share of trade in region effects", "treasury",
             "At the start of your turn you receive 10% of factionwide trade value, including exported goods, rounded to the nearest gold piece.", "green"),
        live("convoy", "Defeat a Dark Elf or Chaos Dwarf army anywhere to trigger a dilemma. Your victorious Lord can gain a trait.", "diplomacy",
             "If both are extinct, end a turn here with one of your Lords."),
    ],
    "pilgrims": [hint("vigil", "The pilgrims will consecrate this site if you successfully defend the settlement or Grail Knights end a later turn here")],
    "chapel": [
        benefit("blades", "Cavalry recruited in this province gain Magical Attacks and +20 charge bonus permanently", "melee"),
        live("chivalry", "Bretonnia gains 2 Chivalry per turn", "diplomacy", colour="green"),
    ],
    "cauldron": [decision("cauldron", "A dilemma will decide the fate of the brew", "NurgleCorruption50")],
    "strain": [benefit("sickness", "Disease attrition 10% for enemy armies in this province", "plague")],
    "hospital": [benefit("hospital", "Your armies and settlements in this province are protected from hostile plagues", "plague",
                        "Harmful symptoms are suppressed. The infection and its notification may remain.")],
    "pit": [
        live("champions", "Recruits trained in region effects", "experience"),
        benefit("pit_rank", "Local melee infantry recruits in this province gain +2 ranks", "experience"),
        benefit("winner", "Every third recruit gains +5 ranks instead and permanent Frenzy", "melee"),
        live("prize", "The first champion earns one extra recruitment slot for Krimson Killerz", "unit_capacity"),
    ],
    "residence": [
        decision("residence", "End a turn here with a Hero outside an army to trigger a dilemma next turn. The Hero gains 4,000 experience once and can earn a permanent trait."),
    ],
    "chapter": [benefit("questioning", "Each turn the nearest lone enemy Hero in this province is wounded for five turns", "cult")],
    "burrow": [
        benefit("tunnels", "Movement range +40% for your armies starting here", "campaign_movement"),
        danger("exposed", "Ambush defence −40% for your armies here", "icon_effects_ambush"),
        danger("collapse", "Each Under-City destroyed in your lands, including the first, adds 30 Skaven corruption here and reveals another Under-City if possible", "corruption_skaven"),
        danger("breach", "The tunnels collapse and a hostile army emerges!", condition="SkavenCorruption100"),
        benefit("tunnel", "Destroy it and your victorious Lord gains the Through the Rat Runs trait, granting Stalk and Vanguard Deployment",
                "experience", condition="SkavenCorruption100"),
    ],
    "refugees": [
        decision("refugees", "A dilemma follows a settlement upgrade or the resettlement of a neighbouring ruin recorded on arrival. At maximum tier it triggers immediately.",
                 detail="Only neighbouring ruins recorded when the refugees arrived count. Any faction can resettle them."),
    ],
    "charter_brt": [benefit("horse_pay", "Cavalry upkeep −30% in this province", "treasury")],
    "charter_ksl": [
        benefit("healing", "Casualty replenishment rate +15% for your armies in this province", "army"),
    ],
    "charter_hef": [
        benefit("reserve_winds", "Winds of Magic reserve capacity +30 in this province", "magic"),
        benefit("mages", "Spellcaster recruit rank +5 in this province", "experience"),
    ],
    "charter_def": [benefit("poison", "Missile infantry recruited in this province gain Poison Attacks permanently", "army")],
    "charter_wef": [benefit("stalk", "Missile infantry recruited in this province gain Stalk and Vanguard Deployment permanently", "army")],
    "charter_lzd": [benefit("terrain", "Your armies in this province ignore mountain and swamp attrition", "defence")],
    "warshrine": [
        live("favours", "Enemy armies destroyed in region effects", "chaos_gifts"),
        live("voice", "Destroy three enemy field armies anywhere, then end a turn here with a Lord to trigger a dilemma. That Lord will gain a permanent trait.", "diplomacy",
             "Each field army destroyed earns one Favour. Retreating armies and garrisons do not count."),
    ],
    "loaf": [decision("loaf", "The bakers will present a dilemma at the start of your turn", "PublicOrderGreaterThan25")],
    "free": [hint("follow_up", "A further event follows 10–20 turns after you accept the offer")],
    "scrap": [
        live("scrap", "Scraplauncher chance in region effects", "construction"),
        hint("scrap_battle", "+1 percentage point per battle in this province, up to 100%"),
        hint("finished", "Once built, the Scraplauncher joins the garrison. Recruitment returns to normal and the crew cost 3 Control."),
    ],
    "coach": [
        live("flasks", "Blood flasks filled in region effects", "corruption_vampiric",
             "Every battle in this region fills one flask, whoever fights or wins."),
        decision("coach", "Each battle in this region fills one flask, whoever wins. The third triggers a dilemma."),
    ],
    "bell": [
        live("tolls", "Tolls and corruption in region effects", "corruption_skaven",
             "Corruption changes before the first roll. Each roll uses the new value, including any increase from the previous toll. "
             "Demolition costs 1,300 gold plus 50 per point of corruption and 500 per toll."),
        hint("swing", "Each turn, Skaven corruption has a 2 in 3 chance of rising by 13. Otherwise it falls by 13."),
        hint("ring", "Up to three rolls per turn. Each has a chance to ring equal to the Skaven corruption percentage. The first twelve tolls each add 5 corruption."),
        live("receipts", "Income in region effects", "income", "Gain 13 gold each turn per point of Skaven corruption.", "green"),
        benefit("bell_winds", "Winds of Magic reserve capacity +13 for your armies in this province", "magic"),
        hint("silence", "At zero Skaven corruption the Bell falls silent and disappears"),
        danger("loss", "At 100 Skaven corruption the thirteenth toll hands this settlement to the Skaven!", "corruption_skaven"),
    ],
}


def shared_notices(key):
    if key in ("caps", "growers"):
        amount = 20 if key == "caps" else 40
        return [benefit("magic_" + key, f"Winds of Magic reserve capacity +{amount} for all armies in this province", "magic"),
                danger("miscast_" + key, f"Miscast chance +{amount}% for all spellcasters in those armies", "magic")]
    if key in ("sotek", "sotek2", "sotek3"):
        return [benefit("sacrifice", "Skaven corruption −30 for each Skaven army defeated in this or an adjacent province", "corruption_skaven",
                        "The first sacrifice counts. Sacrifices continue after three cohorts have joined the garrison.")]
    if key in ("workshop", "guild"):
        return [benefit("range", "Range +5% permanently for artillery recruited in this province", "artillery"),
                benefit("munitions", "Artillery ammunition +100% when defending this settlement", "artillery")]
    if key in ("gyro", "airfield"):
        return [benefit("scouting", "Reveals enemy armies here and in adjacent regions", "defence")]
    if key in ("kitchen", "regulars"):
        return [benefit("meals", "Casualty replenishment rate +20% for your armies here", "army"),
                live("joints", "Joints roasted in region effects", "growth"),
                live("dinner", "Start a turn here with a wounded army to roast one joint. The third brings three Ogre Bulls to the garrison at a cost of 30 growth.", "diplomacy"),
                danger("farm", "The kitchen closes without a local farm or tavern", "construction")]
    if key in ("arrears", "tollhouse"):
        return [benefit("toll", "Movement range −50% for enemy armies starting here", "campaign_movement")]
    if key in ("tank", "blockhouse"):
        return [benefit("cannon", "Steam Cannon ×3 when defending this settlement", "artillery"),
                benefit("block", "Movement range −40% for enemy armies starting here", "campaign_movement")]
    if key in ("range", "waaagh"):
        rate = 4 if key == "waaagh" else 2
        return [danger("barrage_" + key, f"Attrition {rate}% per turn for all field armies in this province, even if immune"),
                live("divers", "Doom Diver Strikes for your armies in this province", "artillery", colour="green")]
    if key in ("maw", "feast"):
        return [benefit("salvage", "Post-battle loot +50% for your armies in this province", "treasury"),
                benefit("meat", "Meat +15 for Ogre armies starting in this region", "skaven_food"),
                live("places", "Places filled in region effects", "growth",
                     "Fill one place each turn. Add one for a farm or pasture you own in this province and one for the presence of your armies here. Surplus places carry over."),
                live("feast", "First milestones at 3 and 6 places. Feast every 12 places.", "army",
                     "A feast restores 10% strength to your surviving units in the province. The first two milestones happen only once.")]
    if key in ("cauldron", "strain"):
        return [benefit("plague", "Your armies in this province have −100% chance of infection and immunity to plague attrition", "plague",
                        "Harmful symptoms are suppressed even if a plague bypasses the normal spread roll."),
                live("brew", "Growth −40 in this province except for Nurgle", "growth"),
                danger("return", "Triple weight for this province when Nurgle chooses where to return", "corruption_nurgle",
                       "Only eligible provinces enter the draw. The chance depends on the other provinces in it.")]
    if key in ("residence", "chapter"):
        return [live("taint", "Recorded corruption in region effects", "corruption"),
                benefit("actions", "Enemy Hero action success chance −30% in this province", "defence"),
                danger("stealth", "Stealth −1 for all armies in this province", "cult")]
    if key in ("warshrine", "consecrated"):
        return [benefit("sacrifice_armies", "Enemy armies in this region suffer 10% attrition each turn", "attrition")]
    return []


def extra_notices(item):
    key = item.key
    if key in ("cairn", "oath"):
        yield live("slayers", "Dwarfs can hire up to three rank 5 Slayers here", "army")
    if key in ("guardians", "awake", "silent"):
        yield live("statues", "While walled, Tomb Kings gain +2 capacity for both types of Ushabti", "unit_capacity")
    if key in ("ice", "thaw", "charter_ksl"):
        yield benefit("snow", "Your armies in this province ignore snow attrition", "defence")
    relic = key in ("saint", "sigmar", "lady", "ulric", "ursun")
    if key == "ice" or relic:
        yield benefit("gold", "+200 gold at the start of your turn", "treasury")
    if relic:
        yield danger("faith_lost", "The relic leaves if the last religious building here is lost", "construction")
    if key in ("sotek", "sotek2", "sotek3"):
        count = len(item.units)
        yield hint("cohorts_" + key, f"Skink cohorts recruited {count}/3" +
                   (". Each sacrifice adds a cohort." if count < 3 else ". Sacrifices continue."))
    if key in ("prophet", "zeal", "frenzy"):
        yield benefit("prophet_order", "Control +25 after a successful settlement defence", "public_order")


def notices(item):
    key = "bell" if item.key.startswith("bell") else item.key
    if key in ("zeal", "frenzy"):
        key = "prophet"
    elif key in ("chick", "pair"):
        key = "nest"
    elif key in ("field1", "field2", "field3", "field4"):
        key = "field"
    rows = list(NOTICES.get(key, ())) + shared_notices(key) + list(extra_notices(item))
    if key == "bell":
        rows.append(danger(f"cost_{item.cost}", f"Demolition costs {item.cost // 4:,} gold", "treasury"))
    rows.extend(travellers(item))
    return rows


def add_tooltips(items, tables, loc):
    for key, (expression, heading) in CONDITIONS.items():
        tables["building_effect_context_expressions"].append((expression, key, False, False))
        loc["building_effect_context_expressions_display_text_" + key] = heading
    defined, bindings = {}, {}
    for item in items:
        level = "ulu_" + item.key + "_1"
        for rank, row in enumerate(notices(item), 2):
            key = row.key
            if row.text:
                key = "ulu_tip_" + key
                if key not in defined:
                    defined[key] = row
                    icon = row.icon + ".png"
                    tables["effects"].append((key, icon, rank, icon, "campaign", True))
                    # A literal percent in an effect goes through WH3's %n formatter.
                    label = row.text.replace("%", "%%")
                    loc["effects_description_" + key] = f"[[col:{row.colour}]]{label}[[/col]]"
                    if row.detail:
                        tables["effects_additional_tooltip_details"].append((key, "ui/campaign ui/effect_bundles/" + icon, None))
                        loc["effects_additional_tooltip_details_localised_description_" + key] = row.detail
                    if row.live or row.condition:
                        bindings[row.key] = key
                else:
                    assert defined[key] == row, key
            tables["building_effects_junction"].append((level, key, SCOPE, 1, 1, 0, row.condition))
    return ", ".join(f'{k}="{v}"' for k,v in sorted(bindings.items()))


def travellers(item):
    key = item.key
    if key in ("giant", "blackgrail", "challenge_road"):
        if key == "giant":
            yield danger("sleep", "Movement range −25% for all armies starting their turn in this region", "campaign_movement")
            yield decision("giant", "5% chance each turn that the Giant wakes and triggers a dilemma")
        else:
            yield danger("barred", "Movement range −50% for all armies starting their turn in this province", "campaign_movement")
            if key == "blackgrail":
                yield live("peace", "After ten turns without a provincial battle, the Knight attacks when your Lord is garrisoned here.")
            else:
                yield danger("duelling", "The Knight has left the garrison. Defeat his army to end the challenge.")
    elif key in ("renderers", "kettles"):
        yield benefit("regen", "Regeneration for all armies while in this province, including enemies", "defence")
        yield danger("flammable", "Weakness to fire +25% for those armies. Both effects end on leaving.")
        if key == "renderers":
            yield decision(key, "3% chance each turn of a hostile Troll army. Defeat it to trigger a dilemma.")
    elif key == "cellars":
        yield benefit("powder", "Ammunition +100% for armies defending this settlement", "army")
        yield danger("fuse", "Sacking destroys the Cellars, damages surviving buildings by 50% and costs the looters 25% of their strength. Razing destroys the entire razing army.")
    elif key == "waystone":
        yield danger("drain", "Winds of Magic reserve capacity −30 for all armies in the province", "magic")
        yield decision(key, "Start a later turn with all corruption here at zero to trigger a dilemma")
    elif key == "fissure":
        yield benefit("overflow", "Winds of Magic reserve capacity +40 for all armies in the province", "magic")
        yield live("fissure", "One random corruption +10 each turn", "corruption", colour="red")
    elif key in ("curios", "emporium"):
        yield live("stocked", "Three kinds of trade goods produced here", "treasury", colour="green")
        if key == "curios":
            yield decision(key, "A magical item every five turns. The third triggers a dilemma.")
        else:
            yield live("delivery", "A magical item every ten turns", "magic", colour="green")
    elif key in ("gallows", "haunted"):
        yield benefit("noose", "Ambush success chance +10% for friendly armies in this province", "army")
        if key == "gallows":
            yield decision(key, "At 50 Control or higher, a dilemma follows at the start of your turn")
    elif key == "runaway":
        yield decision(key, "2% chance of a dilemma each turn. Each defensive battle adds 1 percentage point.")
    elif key in ("anvil", "smiths"):
        yield benefit("forge", "Local recruits in this province gain +10 armour and +10% weapon strength permanently", "army")
        if key == "anvil":
            yield decision(key, "Complete ten local recruits in the province to trigger a dilemma")
    elif key.startswith("harpies"):
        yield danger("flock", "Besiegers suffer 8% attrition per turn, even with attrition immunity")
        if len(item.units) < 6:
            yield hint("nesting", "Each successful defence of this settlement adds one more unit of Harpies, up to six")
    elif key == "door":
        yield decision(key, "End a turn here with a Hero outside an army. A dilemma follows next turn. The visiting Hero can gain a permanent trait.")
    elif key == "sealed":
        yield benefit("shut", "Enemy Hero action success chance −30% in this province", "defence")
    elif key == "blackgrave":
        yield hint("lady_grave", "At 75 Control or higher, each of your characters starting here has a 5% chance per turn of gaining The Blessing of the Lady trait, rising to 20% in the settlement. Excludes Bretonnian owners.")
    elif key in ("riddle", "befuddled"):
        yield benefit("puzzle", "Friendly armies in the province gain +20 Winds of Magic reserve capacity and +20% power recharge in battle", "magic")
        if key == "riddle":
            yield decision(key, "Completing your next technology triggers a dilemma. A Hero with a special trait may join your faction.")
    elif key == "inn":
        yield live("lastnight", "Last night’s story", "public_order")
        yield hint("yarn", "Control changes each turn. Every value from −15 to +15 is equally likely.")

# Keep automatic risks on the main panel, including after a change of form.
NOTICES.update({
    "footprint": [
        benefit("stamp1", "Foot of Gork once per battle for your armies in this province", "army"),
        danger("stamp", "Each turn, 3% chance of 50% building damage or 1% chance of a tier-zero ruin and the loss of other buildings."),
        danger("stomp", "Either stamp costs every army in this region 25% strength. The gods stamp only once.")],
    "glass": [
        benefit("blackglass", "+20% ambush success, +2 Stealth and +10 Winds reserve capacity for your armies in this province", "army"),
        live("reflection", "End a turn garrisoned to copy your three most valuable ordinary units. Reflections 0/10. Reserve 0/19."),
        live("looking", "At 19 reserves the next garrisoned Lord is copied. A hostile army leaves next turn to hunt a Book of Nagash.", colour="red")],
    "strongbox": [decision("strongbox", "Salvage magical items. Receive a rare item at 5, 10 and 15, then a dilemma.")],
    "feeding": [live("hungry", "Every three magical items you salvage yield one rare item.")],
    "colours": [
        benefit("standfast", "+10 Leadership when defending in this province. Units garrisoned here gain 150 experience each turn.", "experience"),
        live("standards", "Each field army defeated anywhere adds one standard. Standards 0/5. Each adds +1 recruit rank in this province.")],
    "sawbones": [
        benefit("surgeon", "+20% casualty replenishment for your armies in this province", "growth"),
        danger("operation", "Each Lord or Hero recovering from wounds has a 50% chance of one of ten permanent operations. One operation per patient.")],
    "altar": [decision("altar", "Your first Lord to enter this settlement takes the Goat. Win six battles with its army for a dilemma.")],
    "ribs": [decision("ribs", "Bring a Lord into this settlement to investigate the eight ribs and trigger a dilemma.")],
    "bones": [
        benefit("ribbed", "Recruits in this province gain +24 armour permanently. All armies here gain three uses of Chain Lightning per battle.", "army"),
        danger("bones_cost", "Demolition costs 15,000 gold", "treasury")],
    "chains": [
        danger("squall", "All armies in this province suffer −40% missile range and −30% flying speed."),
        benefit("bolt", "Your armies here gain +15 Winds reserve capacity and two Urannon’s Thunderbolts per battle.", "army"),
        danger("break_chains", "At Tempestuous Winds a Storm of Magic inflicts 5% attrition on all armies here for ten turns, ignoring immunity. The Winds stay at least Tempestuous.")],
    "unchained": [live("tempest", "The Winds cannot fall below Tempestuous. During the storm all armies suffer 5% attrition per turn, ignoring immunity.", colour="red")],
})
for _key in ("tracks", "footsie"):
    NOTICES[_key] = [benefit("stamp3", "Three uses of Foot of Gork per battle for your armies in this province", "army")]
for _key in ("altar", "goatshrine"):
    NOTICES.setdefault(_key, []).insert(0, benefit("helmed", "+10 Leadership for your armies in this province", "army"))
for _key in ("ribs", "bones"):
    NOTICES[_key].insert(0, benefit("eight", "+40 armour when defending this settlement", "defence"))
for _key in ("pocket", "rewound"):
    NOTICES[_key] = [
        hint("clock", "Each turn has an equal chance of accelerated or reversed time."),
        (danger("fasttime", "Accelerated time. +200 unit experience per turn in this region. −20% provincial replenishment.")
         if _key == "pocket" else benefit("slowtime", "Reversed time. +30% provincial replenishment.", "growth")),
        danger("clock_collapse", "Your first spellcaster to enter this province gains Outside of Time and one Dance of Despair per battle, but returns critically wounded. The pocket vanishes.")]
for _key in ("derby", "racing", "circuit"):
    _speed, _charge = (40, 50) if _key == "circuit" else (20, 25)
    NOTICES[_key] = [benefit("laps" + str(_speed), f"Cavalry and chariots recruited in this province gain +{_speed}% speed and +{_charge}% charge bonus permanently.", "army")]
    if _key != "circuit":
        NOTICES[_key].append(live("laps", "A race damages one building by 25% every five turns.", colour="red"))
    if _key == "derby":
        NOTICES[_key].append(decision("derby", "The third race triggers a dilemma."))
