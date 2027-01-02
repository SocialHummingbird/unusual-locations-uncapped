"""Native settlement notices. These keys never go in a bonus or a campaign bundle."""

from dataclasses import dataclass

from locations import ALIGNMENT, ATTRITION, BY_KEY, CHALLENGE_WAIT, MAD_MISCAST, MAD_RESERVE, SOTEK_STAGES, TRAINING, WORKSHOP_IDLE, WRECK_INCOME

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
    heading: str = ""
    recruitment: str = ""


def decision(key, text, condition="", detail=""):
    """One pending decision replaces its trigger, including on a saved site."""
    return live("decision_" + key, text, "diplomacy", detail, condition=condition)


def live(key, fallback, icon="growth", detail="", colour="yellow", condition=""):
    return Notice(key, fallback, icon, colour, detail, condition, True)


def benefit(key, text, icon, detail="", condition=""):
    return Notice(key, text, icon, "green", detail, condition)


def danger(key, text, icon="attrition", detail="", condition="", *, heading=""):
    return Notice(key, text, icon, "red", detail, condition, heading=heading)


def hint(key, text, detail="", condition=""):
    return Notice(key, text, detail=detail, condition=condition)


CORRUPTIONS = ("skaven", "vampiric", "chaos", "khorne", "slaanesh", "nurgle", "tzeentch")
CONDITIONS = {
    "ulu_prophecy": ("Region.PublicOrder >= 100 && " + " && ".join(
        f'Region.Province.PooledResourceContextForKey("wh3_main_corruption_{k}").Total == 0' for k in CORRUPTIONS),
        "At 100 Control with no corruption"),
    "ulu_surplus_four": ("Region.DevelopmentPoints >= 4", "When population surplus is 4 or more"),
}

# One name for each distinct defender. Count duplicates from the building's
# armed citizenry list, including units that share a card but have different keys.
STORIES = {
    "workshop": "The ranges are entered in chalk. The grudges are entered in ink.",
    "nest": "The watchman has been issued with a long pole and a shorter term of service.",
    "ice": "The cutters are paid by the tusk. The lookouts are paid by the hour.",
    "range": "The record for the longest flight is still disputed. The pilot has yet to return.",
    "pilgrims": "Every pilgrim brings a candle. Very few think to bring their supper.",
    "pit": "The only rule is that the winner must be able to climb out.",
    "anvil": "It works by day and by night. On holy days it hammers rather more quietly.",
    "derby": "There is a prize for the first wagon home. So far the stewards have only had to pay for the wheels.",
    "ribs": "For a penny, the sexton will let you climb the smallest rib. For twopence, he will lend you a rope.",
    "coach": "Each night the coach returns to the battlefield. The passenger has been dead for some time, but the servants are hopeful.",
    "pits": "The Packmasters buy anything that still draws breath. Every night the bars bend a little further.",
    "caps": "A Night Goblin offers the court wizard a handful of scarlet mushrooms. The wizard has already paid for a second helping.",
    "roost": "The gargoyles on the roof of the governor’s house have begun changing places.",
    "garden": "The priests of Morr have recorded the name, age and resting place of every soul in the garden. Someone has asked for a copy.",
    "crown": "The sentries swear the antlers above the gate were smaller yesterday.",
    "exchange": "The salvagers take only from the dead. The better a man’s boots, the less particular they are on this point.",
    "observatory": "The roof turns to follow the stars. On a clear night you can see the stars turn to follow the roof.",
    "beacon": "The wreckers tend their beacon with all the diligence of the harbour watch, lest any richly laden merchantman pass the reef in safety.",
    "loaf": "Long before the ovens are lit, the hungry throng the bakehouse steps, for the guild dispenses its loaves at the governor’s expense.",
    "muster": "Yesterday’s casualties have reported for duty. The quartermaster would like to know whether to pay their arrears.",
    "stromfels": "The priest promises safe passage. He won’t say what happened to the last man who refused to pay.",
    "scrap": "The Gnoblars have bought every broken sword for miles around. They’ve no intention of mending them.",
    "company": "The company has never deserted, complained about its rations or requested leave. Several of the wives have, however, raised objections.",
    "growers": "The court wizard has taken to wearing a hood. His new assistants are very particular about the light.",
    "squigs": "The growers have fled. The Squigs ate the last of the props yesterday.",
    "crypt": "The cemetery register lies open on the gatepost. Someone is ticking off the names as they leave.",
    "sotek": "The Skinks have brought the surviving ratmen to the altar. At the foot of the steps a priest is sharpening a fresh blade.",
    "sotek2": "A second cohort files up the steps. The priest has sent for a bigger whetstone.",
    "sotek3": "There’s no more room on the steps. The priest says there’s plenty on the altar.",
    "sotek4": "The Skink Chief has arrived to oversee proceedings. He has brought a list of names. It is considerably longer than the steps.",
    "guild": "A guild seal hangs above the door. The prototype has acquired a second barrel.",
    "keep": "The challenger’s gauntlet hangs above the gate. At dusk the students file into the yard.",
    "rest": "The cask went back to the mountains, seal intact. The Rangers have paid for the room above the bar a year in advance.",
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
    "free": "The millers deliver their flour and the carters their firewood, yet neither has called upon the governor for payment in quite some time.",
    "launcher": "The Gnoblars have run out of scrap. The governor has taken to counting his cutlery.",
    "retinue": "The carriage curtains are open. A footman is counting the guests.",
    "remains": "Three men stand watch over the ashes. None will take the night watch alone.",
}

# Discovery text stays separate from the short, italic building description.
DISCOVERY = {
    "muster": "The first of the headstones has just been delivered.",
    "stromfels": "According to the harbourmaster’s accounts, it was paid for by a ship due in on Thursday.",
    "scrap": "Two of them are now pacing out the distance to his office.",
    "exchange": "Their owners have enquired how soon you mean to give battle, and whether your men will be wearing their good armour.",
    "observatory": "They are rather less pleased to report that the discovery appears to be mutual.",
    "beacon": "Whatever the truth of the matter, the number of merchant vessels foundering upon the nearby reefs has increased considerably. "
              "Curiously, so too have the fortunes of the local merchants.\n\n"
              "The harbourmaster has recently acquired a rather splendid new residence.",
    "loaf": "The Guild of Bakers has pledged a loaf to every household in need. "
            "The master baker sends his first bill, with his warmest thanks for your generosity.",
    "coach": "The ostler is quite certain he buried this pair yesterday.",
    "pits": "Once to make them, and once to untie them.",
    "caps": "His assistant has just gone through a wall.",
    "roost": "One of the gargoyles counted the watch.",
    "garden": "It was signed by the deceased.",
    "sotek": "The priests of Sotek have asked which part.",
    "crown": "Every man he’s posted to the north gate has come back wearing the same little red crown.",
    "workshop": "The youngest of the engineers suggests that you stand well back.",
    "ice": "One of the cutters has asked if he might be excused the use of a hammer.",
    "range": "A third Goblin has volunteered to find out. His mates are winding back the sling.",
    "pilgrims": "He has put the bread on your account.",
    "pit": "The governor has been invited to open the proceedings.",
    "refugees": "Every morning someone comes to see if a neighbour has arrived.",
    "anvil": "In evidence they have submitted a breastplate, still warm.",
    "derby": "The baker has lodged an objection. He was under the impression that the first lap was the last.",
    "ribs": "This morning, the bellringer handed in his notice.",
    "nest": "On the opposite slope, a party of Orcs is making the ascent. Each is carrying a saddle.",
    "field": "Another regiment of Grave Guard joins the garrison each turn, up to four. On the following turn, whoever called the roll will have an answer.",
}


def flavour(item):
    if item.key == "refugees":
        return "The gatekeeper has put up another row of hooks."
    if item.key == "charter_def":
        return "The fletchers have asked for a lock on the well. They have supplied their own key."
    if item.key == "charter_wef":
        return "A copse has sprung up inside the walls. At roll call, it answers."
    if item.key.startswith("charter_"):
        return "The keys still hang by the gate. One by one they are finding new doors."
    return STORIES.get(item.key, item.story)


def discovery(item):
    if item.key in ("akshina", "manann", "dragon", "dancers", "cask", "cairn", "gyro", "zoo", "loft", "kitchen", "arrears", "plaque", "guardians", "brood", "bell", "prophet", "wreck"):
        return item.story
    return item.story + "\n\n" + DISCOVERY.get(item.key, item.rules)


def local_training(key, effects, who="units", icon="army", extra=""):
    return Notice(key, f"{effects}\n({who} recruited locally in this province)", icon, "green",
                  "Training is fixed when the order is placed. The regiment keeps it when it moves or changes armies." + extra,
                  recruitment=effects)


def teacher(key, effect, trait, who="Lords"):
    return benefit(key, f"{who} recruited in this province {effect}", "general_ability",
                   f"Trait gained: {trait}. Only newly recruited {who} gain this trait. "
                   "It stays with the character. Army effects apply to both new and existing units.")


AMBUSH_DEFENCE = benefit("dance", "Ambush defence chance: +40% (armies in region)", "icon_effects_ambush")
END_TIMES = live("end_times", "An event will trigger at the first warning of the End Times.", "diplomacy")

TOLL = benefit("toll", "Campaign movement range −50% for enemy armies starting their turn in this region",
               "campaign_movement")
NOTICES = {
    "beacon": [
        danger("wrecks", f"Causes {ATTRITION}% attrition per turn to all armies in the neighbouring sea region (excluding armies in port)",
               detail="All armies, regardless of allegiance, suffer attrition at the beginning of their faction’s turn. "
                      "Armies under the protection of a Temple of Manann are exempt."),
    ],
    "exchange": [
        benefit("exchange_loot", "Income from post-battle loot: +50%\n(your armies in this province)", "treasury"),
        live("wagons", "Each of your victories in this province fills a wagon. (Wagons filled: 0/3)", "treasury"),
        decision("exchange", "Once all three wagons are filled, or the last ruined settlement in the province is colonised, the salvagers will offer you their spoils."),
        hint("exchange_price", "Each filled wagon may be exchanged for a Magic Standard or 1,500 gold."),
        live("exchange_empty", "If the last ruin is resettled before your first victory, the salvagers will leave empty-handed.", "diplomacy"),
    ],
    "observatory": [
        danger("alignment", f"{ALIGNMENT}% chance at the start of your turn for Tzeentch corruption to surge "
               "and Lords in this region to gain a negative trait.",
               "corruption_tzeentch", "A single roll affects all eligible Lords leading armies in this region, "
               "friend or foe, even at 0 Tzeentch corruption. "
               "Warriors of Chaos, Norsca, Beastmen, Daemons of Chaos, Tzeentch and Chaos Dwarfs are immune.",
               heading="An Unfortunate Alignment"),
        benefit("winds", "Winds of Magic reserve capacity: +30 for 5 turns\n(your armies starting their turn in this region)",
                "magic", condition="TzeentchCorruption50"),
    ],
    "lanterns": [
        live("road", "Movement range +30% for your armies starting here", "campaign_movement", colour="green"),
        live("attack", "An enemy army triggers a dilemma on arrival or if already here at the start of your turn", "diplomacy"),
        danger("dark", "The lamplighters leave after two consecutive turns below 0 Control", "public_order"),
        live("lit", "Ambush defence +50% for your armies starting here", "icon_effects_ambush",
             colour="green", condition="PublicOrderGreaterThan50"),
    ],
    "muster": [decision("muster", "Pay Parade in 5 turns, or sooner if you successfully defend this settlement. Arrears due: 2,000 gold")],
    "company": [benefit("company_winds", "Winds of Magic reserve capacity: +10\n(all Vampire Counts armies in this province, including enemies)", "magic")],
    "stromfels": [
        hint("blessing", "At the start of your turn, one of your Lords in this province will gain traits associated with this location.",
             "One Lord leading an army in this province is chosen at random. Lords who already have both traits "
             "at full rank are excluded. If no Lord qualifies, the shrine will wait."),
        hint("departure", "This location will then be removed."),
    ],
    "crown": [
        Notice(EXPENSIVE),
        benefit("crown_ambush", "Ambush success chance +10%", "icon_effects_ambush"),
        benefit("crown_stealth", "Stealth +1\n(all armies in this province, including enemies)", "cult"),
        live("rising", "2% chance of an event each turn.", "cult"),
        live("investigate", "End the turn with a Hero outside an army in this region to investigate the camp.", "diplomacy"),
    ],
    "pits": [
        benefit("locksmith", "Allows recruitment of The Locksmith (Hell Pit Abomination)", "unit_capacity",
                "If you demolish the Pits or lose the settlement, The Locksmith stays in your army. "
                "You can no longer recruit it."),
        danger("rampage", "Minimum attrition of 2% per turn for all armies outside settlements in this province, "
               "regardless of attrition immunity.", detail="Encamping offers no protection. Higher attrition still applies.",
               condition="SkavenCorruption100"),
    ],
    "caps": [decision("caps", "An event will be triggered.", "ulu_surplus_four")],
    "growers": [
        benefit("taste", "Spellcasters you recruit in this province gain the permanent trait A Taste for Mad Caps. "
                f"Winds of Magic reserve capacity +{MAD_RESERVE} for their army, miscast chance +{MAD_MISCAST}% for the caster.", "experience"),
    ],
    "roost": [
        benefit("crowmen", "Enemy Hero action success chance −40% in this region", "defence"),
        danger("spies", "Factions of Grand Cathay can see armies in this region, including yours.", "cult"),
        danger("scattered", "This location is removed if the settlement is sacked.", "cult"),
        live("crow", "While an enemy Hero is in your territory\n3% chance of an event at the start of your turn.", "diplomacy",
             "The first enemy Hero gives a 3% chance. +1% chance for each additional enemy Hero in your territory, up to 10%. "
             "Wounded Heroes do not count. Only one check is made each turn."),
    ],
    "garden": [
        benefit("morr", "Raise Dead is unavailable in this region.", "defence",
                "The priests of Morr prevent armies of the Vampire Counts and Vampire Coast from raising the dead here."),
        benefit("no_corpses", "Battles fought in this region yield no Corpses.", "corruption_vampiric"),
    ],
    "crypt": [benefit("bodies", "+100 Corpses per turn (this province)", "corruption_vampiric")],
    "akshina": [
        benefit("expose", "Enemy ambushes in this and adjacent regions are revealed and broken at the start of your turn.",
                "icon_effects_ambush"),
        danger("kislev", "Kislevite factions can see your armies in this region.", "cult"),
        danger("raided", "The safe house closes if this settlement is sacked or an enemy Hero succeeds in an action in this region.",
               "cult"),
        hint("training", f"Each of your Lords in this province has a {TRAINING[0]}% chance to gain a trait at the start of your turn, "
             f"rising to {TRAINING[1]}% in a settlement.",
             "Each Lord leading an army is checked separately. A Lord can only gain this trait once."),
    ],
    "manann": [
        benefit("tides", "Campaign movement range: +30% for own armies starting their turn in this province", "campaign_movement"),
        benefit("shelter", "Your armies are immune to attrition in this province’s coastal waters and adjacent sea regions.", "defence",
                "Armies sailing into these waters are protected even if they began their turn elsewhere. "
                "This includes attrition caused by a False Beacon."),
        danger("port", "The temple closes if this settlement is sacked or its port is destroyed.", "construction"),
    ],
    "dragon": [
        danger("tithe", "Campaign movement range: −50% for own armies starting their turn in this region", "campaign_movement"),
        live("challenge", f"In {CHALLENGE_WAIT} turns, an event will trigger if one of your Lords is in this region.", "diplomacy"),
    ],
    "keep": [
        local_training("duellists", "Melee attack and melee defence: +10%", icon="melee"),
    ],
    "dancers": [
        AMBUSH_DEFENCE,
        hint("last_dance", "An event will trigger after the next battle in defence of this settlement."),
        END_TIMES,
    ],
    "clearing": [
        hint("troupe_return", "1% chance of an event each turn."),
        END_TIMES,
    ],
    "last_dance": [
        AMBUSH_DEFENCE,
        benefit("dance_stores", "Initial defensive supplies: +2,000", "defence"),
        benefit("dance_siege", "Immunity to siege attrition", "defence"),
        benefit("dance_defence", "Melee defence: +10, leadership: +15, ammunition: +50%\n"
                "(armies defending this settlement)", "melee"),
        benefit("dance_spells", "Bound spells: Earth Blood (3), Shield of Thorns (3) and The Dwellers Below (2)", "general_ability"),
        benefit("dance_cataclysms", "Cataclysm spells: Dance of Despair (1) and Storm of Renewal (1)", "general_ability"),
        benefit("dance_encore", "Army ability: Loec’s Encore (1)", "general_ability",
                "Summons spectral Wardancers for 60 seconds. While in melee, they reduce the melee defence, speed "
                "and leadership of enemies within 30 metres. All spells and abilities are shared by the defenders."),
        live("dance_due", "Defend this settlement against both armies.", "defence",
             "Demolishing The Last Dance before the assault cancels the defence."),
    ],
    "glade": [
        AMBUSH_DEFENCE,
        benefit("glade_renewal", "Storm of Renewal: 1 use when defending this settlement", "general_ability"),
        benefit("last_masque", "Allows recruitment of Loec’s Last Masque (Wardancers)", "unit_capacity",
                "If you demolish the Glade or lose the settlement, Loec’s Last Masque stays in your army. "
                "You can no longer recruit the regiment."),
    ],
    "cask": [decision("cask", BY_KEY["cask"].rules)],
    "rest": [benefit("rangers", "Allows recruitment of The Caskguard (Bugman’s Rangers)", "unit_capacity",
                     "Recruit at rank 9 from Regiments of Renown. If you lose the settlement or demolish Rangers’ Rest, "
                     "the regiment stays in your army but you can no longer recruit it.")],
    "cairn": [live("hunt", "Win a battle in this province to trigger an event.", "army")],
    "wreck": [
        benefit("port_income", f"Income generated: {WRECK_INCOME}", "treasury",
                "Bonuses to Port income apply to this building. "
                "The Blessed Dread count provincial capitals with a Wreck as major ports for Black Ark recruitment. "
                "The Wreck does not provide access to the sea."),
        danger("pirates", BY_KEY["wreck"].rules, "defence",
               "Vampire Coast factions can establish Pirate Coves here. "
               "An existing Pirate Cove may remain if the Wreck is demolished."),
    ],
    "gyro": [
        benefit("scouting", "Reveals enemy armies in this region and adjacent regions.", "defence"),
        benefit("bombs", "Grants 2 uses of the army ability ‘Gyrocopter Bomb’ when defending this settlement.", "general_ability"),
        hint("pilot", "Construct, upgrade or repair a building in this settlement to trigger an event."),
        hint("pilot_artillery", "Alternatively, end the turn with an army containing artillery in this region."),
    ],
    "airfield": [
        benefit("scouting", "Reveals enemy armies in this region and adjacent regions.", "defence"),
        benefit("airfield", "Grants 2 uses of the army ability ‘Gyrocopter Bomb’ per battle to your armies in this province.", "general_ability"),
        benefit("bellringers", "Allows recruitment of The Bellringers (Gyrocopters – Brimstone Guns).", "unit_capacity",
                "Recruit at rank 9 from Regiments of Renown. If you lose the settlement or demolish the Landing Ground, "
                "the regiment stays in your army but you can no longer recruit it."),
    ],
    "zoo": [
        live("risk", BY_KEY["zoo"].rules, "public_order",
             "Chance of an event at the start of your turn:\n"
             "0 Control or higher: 0%\n−50 to −1 Control: 10%\nBelow −50 Control: 25%"),
    ],
    "loft": [
        benefit("pigeons", "Grants 3 uses of the army ability ‘Pigeon Bomb’ when defending this settlement.", "general_ability"),
        benefit("pigeon_hero", "Heroes recruited in this province gain a permanent trait.", "general_ability"),
        hint("siege", BY_KEY["loft"].rules),
        danger("sack", "This location is removed if the settlement is sacked.", "construction"),
    ],
    "arrears": [
        TOLL,
        live("deduction", "At the start of your turn, you pay a toll equal to 40% of this region’s building income.",
             "treasury", colour="red"),
        live("paid", "Gold collected (see region effects)", "treasury"),
        decision("arrears", BY_KEY["arrears"].rules),
        live("refund", "An event is also triggered if the last known Dwarf faction is destroyed before then.", "diplomacy"),
    ],
    "tollhouse": [TOLL],
    "bridge": [benefit("bridge", "Campaign movement range +30% for own armies starting their turn in this region",
                       "campaign_movement")],
    "plaque": [
        live("relations", "Diplomatic relations −10 with Lizardmen for each technology researched", "diplomacy", colour="red"),
        decision("plaque", BY_KEY["plaque"].rules),
    ],
    "brood": [
        live("broods", "Broods ready (see region effects)", "growth",
             "The pens hold up to 3 broods. Each reduces Growth in this province by 20. "
             "The pens start with 1 brood per point of Population Surplus. Spending surplus does not remove broods."),
        live("hatching", BY_KEY["brood"].rules, "growth"),
        live("appetite", "Growth −20 per brood (this province)", "growth", colour="red"),
        live("squig_hire", "Local recruitment (Greenskins only)", "army",
             "Select a Lord in this region with room in the army. Recruitment costs no gold. "
             "Normal upkeep applies. Only 1 Colossal Squig from this location can be in service at a time.", "green"),
        live("release", "With at least 1 brood, an event is triggered when this settlement is besieged or assaulted.", "diplomacy"),
    ],
    "prophet": [
        benefit("faith", "The garrison is Unbreakable", "defence", condition="PublicOrderLessThan0"),
        hint("fervour", "More Flagellants join the garrison as Control falls.",
             "The Prophet adds 4 Flagellants to the garrison. This increases to 6 at −25 Control or below and 8 at −50 or below."),
        live("prophecy", "A dilemma is triggered at the start of your turn.", "diplomacy", condition="ulu_prophecy"),
    ],
    "last_stand": [
        benefit("congregation_held", "The garrison is Unbreakable", "defence"),
        danger("congregation_enemy", "Destroy the invading army and hold this settlement.", "army"),
    ],
    "nest": [
        live("eggs", "Eggs hatched in region effects", "growth"),
        decision("nest", "Each of your victories in this or an adjacent province hatches an egg. The third hatch triggers a dilemma."),
        live("hatchlings", "Each of the first two adds a Feral Wyvern to the garrison, +3 Exotic Animals, −15 growth and −3 Control", "army"),
    ],
    "eyrie": [
        local_training("eyrie", "Charge bonus: +25%", "flying units", "melee"),
        teacher("wyvern_training", "grant +20% Speed to flying units in their army", "Raised Amongst Wyverns"),
    ],
    "roosted": [benefit("wyvern", "Recruit the Crag-Eater as a Regiment of Renown", "unit_capacity")],
    "tank": [decision("tank", "End a turn here with two or more cavalry or chariot units in one army to trigger a dilemma next turn")],
    "blockhouse": [benefit("ammo", "Ammunition +50% when defending this settlement", "artillery")],
    "ice": [hint("thaw", "A battle here involving artillery on either side frees the Mammoth. It joins the garrison and the gold and trade goods stop.")],
    "thaw": [
        local_training("tusk", "Leadership: +10", icon="defence"),
        teacher("mammoth_training", "grant Immune to Psychology and +5 Bonus vs. Large to their army", "Seen Bigger"),
        live("mammoth", "Unit capacity: +1 for Soulcrusher", "unit_capacity", colour="green"),
    ],
    "range": [decision("range", "End a turn with artillery garrisoned in this settlement to trigger a dilemma next turn")],
    "waaagh": [
        local_training("gun_ammo", "Ammunition: +20%", "artillery units", "artillery"),
        teacher("gun_damage", "grant +5% range, +10% missile damage and +30% explosive damage to artillery in their army",
                "Goblinoid Ballistics"),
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
        local_training("blades", "Charge bonus: +30%", "cavalry units", "melee"),
        teacher("chapel_training", "grant Magical Attacks to cavalry in their army", "Blessed Lances"),
        live("chivalry", "Bretonnia gains 2 Chivalry per turn", "diplomacy", colour="green"),
    ],
    "cauldron": [decision("cauldron", "A dilemma will decide the fate of the brew", "NurgleCorruption50")],
    "strain": [benefit("sickness", "Disease attrition 10% for enemy armies in this province", "plague")],
    "hospital": [benefit("hospital", "Your armies and settlements in this province are protected from hostile plagues", "plague",
                        "Harmful symptoms are suppressed. The infection and its notification may remain.")],
    "pit": [
        benefit("pit_rank", "Recruit rank: +2 for melee infantry recruited locally in this province", "experience"),
        live("champions", "Melee infantry trained: 0/3", "experience",
             "Every third local melee infantry unit to finish training gains +5 ranks instead of +2. Cancelled orders, global recruitment and instant hires do not count."),
        benefit("winner", "Every third unit gains +5 ranks instead", "experience"),
        benefit("pit_training", "Lords and Heroes recruited in this province gain Pit Fighter", "general_ability",
                "Lords grant Frenzy to melee infantry in their army. Heroes gain Frenzy themselves. The trait stays with the character."),
        live("prize", "The first champion grants +1 unit capacity for Krimson Killerz", "unit_capacity", colour="green"),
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
    "charter_def": [
        local_training("def_shot", "Base missile damage: +20%", "missile infantry"),
        teacher("poison", "grant Poison Attacks to missile infantry in their army while embedded", "Druchii Fletching", "Heroes"),
    ],
    "charter_wef": [
        local_training("wef_ammo", "Ammunition: +20%", "missile infantry"),
        teacher("stalk", "grant Stalk and Vanguard Deployment to missile infantry in their army while embedded", "Forest Ways", "Heroes"),
    ],
    "charter_lzd": [benefit("terrain", "Your armies in this province ignore mountain and swamp attrition", "defence")],
    "warshrine": [
        live("favours", "Enemy armies destroyed in region effects", "chaos_gifts"),
        live("voice", "Destroy three enemy field armies anywhere, then end a turn here with a Lord to trigger a dilemma. That Lord will gain a permanent trait.", "diplomacy",
             "Each field army destroyed earns one Favour. Retreating armies and garrisons do not count."),
    ],
    "loaf": [decision("loaf", "At the start of your turn, the master baker will make you an offer", "PublicOrderGreaterThan25")],
    "free": [hint("follow_up", "A further event will trigger 10–20 turns after the offer is accepted")],
    "scrap": [
        live("scrap", "The Gnoblars may finish their contraption at the start of your turn. "
             "See region effects for the current chance.", "construction"),
        hint("scrap_battle", "Each battle fought in this province increases this chance by 1 percentage point",
             "Battles involving any faction count towards this total. The chance cannot exceed 100%."),
    ],
    "coach": [
        decision("coach", "Each battle fought in this region fills one blood flask. Filling the third triggers a dilemma.",
                 detail="Battles between other factions count, whoever wins."),
        live("flasks", "Blood flasks filled 0/3", "corruption_vampiric"),
    ],
    "remains": [
        benefit("vigil_training", "Lords and Heroes recruited in this province gain the trait Keepers of the Vigil", "army",
                "Grants Flaming Attacks and Magical Attacks to the character. Lords also grant Immune to Psychology and +15% Spell Resistance to their army."),
    ],
    "bell": [
        live("receipts", "Income +13 gold per point of Skaven corruption", "income",
             "At the start of your turn, gain 13 gold for each point of Skaven corruption in this province, before corruption changes.", "green"),
        benefit("bell_winds", "Winds of Magic power reserve capacity +13\n(own armies in this province)", "magic"),
        Notice("swing", "Skaven corruption +13 or −13 per turn (this province)", "corruption_skaven", "yellow",
             "After income is collected, there is a 2 in 3 chance that Skaven corruption rises by 13. Otherwise it falls by 13. An event is triggered at 0 Skaven corruption."),
        live("ring", "Skaven corruption +5 per toll", "corruption_skaven",
             "Each of the first twelve tolls adds 5 Skaven corruption to this province, up to 100.", "red"),
        live("tolls", "Tolls heard (see region effects)", "corruption_skaven",
             "Each turn the bell can toll up to three times. Each point of Skaven corruption gives a 1% chance of a toll on each attempt. The chance changes after each toll."),
        live("tenth", "A dilemma is triggered on the tenth toll.", "diplomacy"),
        hint("loss", "The thirteenth toll requires 100 Skaven corruption and triggers an event."),
    ],
    "cracked": [
        benefit("bell_winds", "Winds of Magic power reserve capacity +13\n(own armies in this province)", "magic"),
        benefit("bell_spell", "Army ability The Dreaded Thirteenth Spell\n(1 use per battle when defending this settlement)", "general_ability"),
    ],
}


def shared_notices(key):
    if key in ("caps", "growers"):
        amount = 20 if key == "caps" else 40
        return [benefit("magic_" + key, f"Winds of Magic reserve capacity +{amount} for all armies in this province", "magic"),
                danger("miscast_" + key, f"Miscast chance +{amount}% for all spellcasters in armies in this province", "magic")]
    if key in SOTEK_STAGES:
        stage = SOTEK_STAGES.index(key) + 1
        rows = [benefit("sacrifice", "Skaven corruption −30 per sacrifice (local province)", "corruption_skaven",
                        "A sacrifice is made whenever a Skaven army is defeated in this or an adjacent province.")]
        if stage >= 3:
            rows.append(benefit("sotek_adjacent", "Skaven corruption −20 per sacrifice (adjacent provinces)", "corruption_skaven"))
        if stage < len(SOTEK_STAGES):
            rows.append(hint("cohorts_" + key, f"Sacrifices made {stage}/4."))
        return rows
    if key in ("workshop", "guild"):
        rows = [
            benefit("munitions", "Artillery ammunition +100% when defending this settlement", "artillery"),
            benefit("range", "Lords first recruited in this province grant +5% range and +10% reload skill to artillery in their army",
                    "general_ability", "The Lord keeps this bonus permanently. It applies to all artillery in the Lord’s army, wherever it was recruited."),
        ]
        if key == "workshop":
            rows.append(decision("workshop",
                f"A dilemma is triggered after {WORKSHOP_IDLE} turns without recruiting artillery in this province (0/{WORKSHOP_IDLE}).",
                detail="Completing local or global artillery recruitment in this province resets the count. Queuing or cancelling an order has no effect."))
        return rows
    if key in ("kitchen", "regulars"):
        rows = [benefit("meals", "Casualty replenishment rate +20% (own armies in this region)", "army"),
                live("dinner", "At the start of your turn, 1 joint is roasted if any of your armies in this region remain below full strength after replenishment.", "growth"),
                live("joints", "An event is triggered after 3 joints have been roasted.", "diplomacy")]
        if key == "regulars":
            rows.append(live("stock", "The cook keeps a count of his regulars.", "army"))
        return rows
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
        yield benefit("slayers", "Enables local recruitment of Slayers in this province.", "army")
        yield live("slayer_rank", "+5 recruit rank for Slayers recruited locally in this province.", "experience", colour="green")
    if key in ("guardians", "awake", "silent"):
        yield live("statues", "Unit capacity +2 for Ushabti", "unit_capacity", colour="green")
        yield live("statues_bows", "Unit capacity +2 for Ushabti (Great Bows)", "unit_capacity", colour="green")
        if key == "awake":
            yield benefit("awake", "The guardians also join sallies while this settlement has walls.", "defence")
        else:
            if key == "guardians":
                yield Notice("walls", "The Ushabti defend this settlement but cannot sally out.", "defence")
            else:
                yield live("silent", "The Ushabti will defend against an assault but cannot join a sally.", "defence")
            yield live("awaken", "An event is triggered when you repel an assault on this settlement.", "siege_defence")
    if key in ("ice", "thaw", "charter_ksl"):
        yield benefit("snow", "Your armies in this province ignore snow attrition", "defence")
    relic = key in ("saint", "sigmar", "lady", "ulric", "ursun")
    if key == "ice" or relic:
        yield benefit("gold", "+200 gold at the start of your turn", "treasury")
    if relic:
        yield danger("faith_lost", "The relic leaves if the last religious building here is lost", "construction")
    if key in ("prophet", "penitents", "zeal", "frenzy", "last_stand", "last_stand_unrest"):
        yield benefit("prophet_order", "Control +25 after a successful defence of this settlement", "public_order")
        yield danger("prophet_cost", f"Demolition cost {item.cost // 4:,} gold", "treasury")


def notices(item):
    key = "bell" if item.key.startswith("bell") else item.key
    if key in ("penitents", "zeal", "frenzy"):
        key = "prophet"
    elif key == "last_stand_unrest":
        key = "last_stand"
    elif key in ("chick", "pair"):
        key = "nest"
    elif key in ("field1", "field2", "field3", "field4"):
        key = "field"
    rows = list(NOTICES.get(key, ())) + shared_notices(key) + list(extra_notices(item))
    if key == "bell":
        rows.append(danger(f"cost_{item.cost}", f"Demolition cost {item.cost // 4:,} gold", "treasury",
                           "Demolition costs 1,300 gold plus 13 gold per point of Skaven corruption in this province and 130 gold per toll."))
    rows.extend(travellers(item))
    return rows


# Place the Roost notices around native diplomacy (5) and corruption (104).
ROOST_PRIORITIES = {"crowmen": 2, "spies": 6, "scattered": 105, "crow": 106}


def add_tooltips(items, tables, loc):
    loc["ulu_training_title"] = "Local training"
    loc["ulu_order_workshop"] = loc["ulu_order_guild"] = "Recruit rank: +4"
    loc["ulu_order_pit"] = ("Recruit rank: +2 on completion\n"
                            "Every third unit gains +5 instead.\n"
                            "Melee infantry trained: %d/3")
    for key, (expression, heading) in CONDITIONS.items():
        tables["building_effect_context_expressions"].append((expression, key, False, False))
        loc["building_effect_context_expressions_display_text_" + key] = heading
    defined, bindings = {}, {}
    for item in items:
        level = "ulu_" + item.key + "_1"
        for rank, row in enumerate(notices(item), 1 if item.key == "exchange" else 2):
            key = row.key
            if item.key == "roost":
                rank = ROOST_PRIORITIES[key]
            elif item.requirement == "prophet":
                # The native local income line has priority 162.
                rank = {"prophet_order": 163, "fervour": 164, "faith": 165, "prophecy": 166,
                        "congregation_held": 165, "congregation_enemy": 166, "prophet_cost": 167}[key]
            elif item.key == "zoo":
                rank = 32  # After the native Growth row (31).
            elif item.key == "plaque":
                rank += 59  # Both notices follow the native research row (60).
            if row.recruitment:
                loc["ulu_order_" + item.key] = row.recruitment
            if row.text:
                key = "ulu_tip_" + key
                if key not in defined:
                    defined[key] = row
                    icon = row.icon + ".png"
                    tables["effects"].append((key, icon, rank, icon, "campaign", True))
                    # A literal percent in an effect goes through WH3's %n formatter.
                    label = f"[[col:{row.colour}]]{row.text}[[/col]]"
                    if row.heading:
                        label = f"[[col:yellow]]{row.heading}[[/col]]\n{label}"
                    loc["effects_description_" + key] = label.replace("%", "%%")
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
        yield local_training("forge", "Armour: +10 and base weapon damage: +10%", extra=" Armour-piercing damage is unchanged.")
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
        local_training("ribbed", "Armour: +24", icon="defence", extra=" Each of the eight ribs grants +3 Armour."),
        benefit("chain_cast", "Chain Lightning: 3 uses per battle\n(all armies in this province)", "magic"),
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
    NOTICES[_key] = [
        local_training("laps" + str(_speed), f"Charge bonus: +{_charge}%", "cavalry and chariot units"),
        teacher("race_training_" + str(_speed), f"grant +{_speed}% Speed to cavalry and chariots in their army",
                "Master of the Circuit" if _key == "circuit" else "Race Steward"),
    ]
    if _key != "circuit":
        NOTICES[_key].append(live("laps", "A race damages one building by 25% every five turns.", colour="red"))
    if _key == "derby":
        NOTICES[_key].append(decision("derby", "The third race triggers a dilemma."))
