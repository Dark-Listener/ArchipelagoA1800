from dataclasses import dataclass
from typing import Any

from Options import Choice, DefaultOnToggle, ExcludeLocations, OptionCounter, OptionGroup, OptionList, PerGameCommonOptions, Toggle, Visibility

################
# Game Options #
################


class EnabledDLCsOption(OptionList):
    """
    List of enabled DLCs. Per default, all DLCs except for docklands are enabled.
    It's recommended to match this list when creating the game.

    Valid keys: 'sunken-treasures', 'botanica', 'the-passage', 'seat-of-power', 'bright-harvest', 'land-of-lions',
    'docklands', 'tourist-season', 'the-high-life', 'seeds-of-change', 'empire-of-the-skies', 'new-world-rising'

    Enabling docklands is strongly discouraged unless you want the option to skip most of the randomizer.
    """
    display_name = "Enabled DLCs"
    valid_keys = ["sunken-treasures", "botanica", "the-passage", "seat-of-power",
                  "bright-harvest", "land-of-lions", "docklands", "tourist-season",
                  "the-high-life", "seeds-of-change", "empire-of-the-skies", "new-world-rising"]
    default = [key for key in valid_keys if key != "docklands"]


class EnableDocklandsLogicOption(Toggle):
    """
    Per default, docklands outputs will not be included in the randomizer logic. Turn this on to include them.
    Leads to short and simple randomizers since docklands can supply pretty much everything before skyscrapers and
    artistas.
    Has no effect unless the Docklands DLC is enabled.
    """
    display_name = "Enable Docklands Logic"


class EnforceCapeTrelawneyOption(Choice):
    """
    Select whether Cape Trelawney should be enforced at a certain point in the game or not.
    Has no effect unless the Sunken Treasures DLC is enabled.

    Off: Cape Trelawney is fully optional. You might never reach it.

    By Artisans: The Cape Trelawney expedition will be completable before you require artisans.

    By Engineers: The Cape Trelawney expedition will be completable before you require engineers.

    By Investors: The Cape Trelawney expedition will be completable before you require investors.
    """
    display_name = "Enforce Cape Trelawney"
    option_off = 0
    option_by_artisans = 1
    option_by_engineers = 2
    option_by_investors = 3
    default = 0


class EnableProgressiveUnlocksOption(DefaultOnToggle):
    """
    Per default, all upgradable buildings and monuments are found as progressive unlocks, meaning there are multiple of
    the same item that progressively unlock the upgrade levels / stages.
    When this is turned off, it is common that an early upgrade level is placed late in the game while later upgrades
    are placed early, meaning you can often only upgrade later, but then all at once.
    For non-tiered residences, this normally will progress the regular upgrade path (e.g. Engineer -> Investor).
    For tiered residences, this normally will progress the tiered upgrade path (e.g. Skyscraper Level 1 -> Level 2).
    """
    display_name = "Enable Progressive Unlocks"


class HintModeOption(Choice):
    """
    Determines the kind of hints Anno 1800 will send out. Hints will be shown for all items for which the game would
    usually display an unlock requirement - that means visible, but not unlocked buildings in the build menu as well as
    upgrades to any buildings.

    Off: Don't send any hints

    Local: Send hints only for items that are available to unlock in Anno 1800.

    Global: Send hints for all items that are visible, but not unlocked.
    """
    display_name = "Hint Mode"
    option_off = 0
    option_local = 1
    option_global = 2
    default = 0


class StartWithFlagshipOption(Toggle):
    """
    Per default, the starting flagship will not be included in the randomizer logic. If you intend to start with a
    flagship, turn this on to tell the randomizer you have a decent expedition ship from the start.

    If you start with one of the fleets, you will have some out-of-logic ships.
    """
    display_name = "Start with Flagship"


class StartWithTradingPostOption(DefaultOnToggle):
    """
    Per default, the randomizer assumes you start with a trading post. If you intend to start without one, turn this
    off. Important: DO NOT settle on an island without a clay and an iron deposit or you may get stuck.
    """
    display_name = "Start with Trading Post"


class EnabledNPCTradersOption(OptionList):
    """
    List of all enabled NPC Traders. Only relevant so the 'Glitched NPC Trader Logic'-option knows which NPC traders
    are available. This should match your settings when starting your game.

    Note: Only traders which can be disabled must be selected here (see valid keys below).

    Warning: If you select any of the pirates, the glitched NPC trader logic will require you to get trading rights
    with them.

    Valid keys: 'eli-bleakworth', 'madame-kahina', 'isabel-sarmento', 'anne-harlow', 'jean-la-fortune'
    """
    display_name = "Enabled NPC Traders"
    valid_keys = ["eli-bleakworth", "madame-kahina", "isabel-sarmento", "anne-harlow", "jean-la-fortune"]
    default = ["eli-bleakworth", "madame-kahina", "isabel-sarmento"]


class RequiredStreetForSettlingOption(Choice):
    """
    Sets which level of street must be available for the randomizer to assume ability to settle. Only affects the New
    World.

    Basic: The dirt road must be available.

    Upgraded: The dirt road or the paved street must be available. Often requires shipping many bricks to the New World.

    Hacienda: The dirt road or any of the two hacienda streets must be available. Hacienda streets are limited to 999
    squares, which makes settling very restrictive and likely makes settling multiple islands required. Same as Basic
    unless the Seeds of Change DLC is enabled.

    Hacienda and Upgraded: The dirt road, paved street or any of the two hacienda streets must be available. Same as
    Upgraded unless the Seeds of Change DLC is enabled.
    """
    display_name = "Required Street for Settling"
    option_basic = 0
    option_upgraded = 1
    option_hacienda = 2
    option_hacienda_and_upgraded = 3
    default = 0


class AllowHaciendaResidencesUponUnlockOption(Toggle):
    """
    Per default, Hacienda residences must not only be unlocked, but their corresponding regular residence also has to be
    built at least once first. By turning this on, they will be buildable as soon as they are unlocked. This often
    results in skipping most of the New World goods as these residences allow the randomizer to progress without
    fulfilling the needs of the New World populations.
    """
    display_name = "Allow Hacienda Residences upon Unlock"


class IncidentDifficultyOption(Choice):
    """
    Select how challenging incidents (fire, riots, illness) should be. Can be combined independently with the ingame
    setting to adjust difficulty to your liking. If you intend to disable incidents, use the brutal option below to
    remove the responder buildings from logic alltogether.

    Easy: Incidents unlock once you have unlocked the responder building and had enough materials to build them in 
    storage at least once. They are guaranteed to be available before upgrading to the tier of population after the
    one they would unlock with in vanilla.

    Normal: Incidents unlock once you have unlocked the responder building. They are guaranteed to be available before
    upgrading to the tier of population after the one they would unlock with in vanilla.

    Challenging: Incidents unlock once you reach the local incident requirement. They are guaranteed to be available
    before upgrading to the tier of population after the one they would unlock with in vanilla.

    Brutal: Incidents unlock once you reach the local incident requirement. There are no guarantees about ever
    unlocking the responder building.
    """
    display_name = "Incident Difficulty"
    option_easy = 0
    option_normal = 1
    option_challenging = 2
    option_brutal = 3
    default = 1


class FreeGoodsAndShipsOption(Choice):
    """
    Determines what goods and ships and how many you receive for free at game start and when entering sessions for the
    first time.

    Minimal: Close to the minimum required to beat the game (only game start wood and Enbesa starting goods)

    In Logic: Only receive goods and ships that are in logic. If you started with a flagship and didn't unlock any ships
    yet, you may end up empty-handed. Otherwise, unavailable goods are replace with timber and ships are downgraded to
    the next-largest option available (min. Schooner for Enbesa).

    In Logic Generous: As 'In Logic', but with more goods and ships.

    Vanilla: No change to vanilla Anno 1800. May allow skipping some logic.

    Generous: As 'Vanilla', but with more goods and ships.
    """
    display_name = "Free Goods and Ships"
    option_minimal = 0
    option_in_logic = 1
    option_in_logic_generous = 2
    option_vanilla = 3
    option_generous = 4
    default = 1


class GlitchedGameplayLogicOption(Choice):
    """
    Determines whether glitched logic for gameplay is turned off, displayed in the tracker (yellow boxes) or in logic.
    Glitched logic for gameplay groups all things that can be done during normal gameplay to skip progression in an
    unintended way - for example by supplying a population with a lifestyle good to skip the marketplace or upgrading
    population before reaching the trade volume level the randomizer usually ensures or even settling a session
    without a warehouse.
    This does not include NPC traders or item use.

    Note: Incident difficulty settings take precedence over this setting, so with glitched gameplay logic on "in logic"
    on normal incident difficulty, you are still guaranteed a fire station before workers.

    Off: Glitched gameplay logic is ignored and not shown in the tracker.

    Tracker: Glitched gameplay logic is shown in the tracker as yellow squares when it would be possible to reach checks
    outside of normal logic.

    In Logic: You are expected to use anything you can during gameplay to reach checks. Only recommended for advanced
    players - you'll have to pull out all the tricks. This may not be terribly fun since you may have to settle the
    entire New World without a warehouse for example. You were warned.
    """
    display_name = "Glitched Gameplay Logic"
    option_off = 0
    option_tracker = 1
    option_in_logic = 2
    default = 1


class GlitchedNPCTraderLogicOption(Choice):
    """
    Determines whether glitched logic for NPC traders is turned off, displayed in the tracker (yellow boxes) or in
    logic. Glitched logic for NPC traders groups all things that can be done to skip progression in an unintended way by
    purchasing goods from an NPC trader - for example by upgrading workers to artisans using steel beams from Archie.
    This does not include regular gameplay skips or item use.

    Off: Glitched NPC trader logic is ignored and not shown in the tracker.

    Tracker: Glitched NPC trader logic is shown in the tracker as yellow squares when it would be possible to reach
    checks outside of normal logic.

    In Logic: You are expected to purchase goods from NPC traders to reach checks. This may have you source almost
    all your construction materials from Archie with his limited refill. You were warned.
    """
    display_name = "Glitched NPC Trader Logic"
    option_off = 0
    option_tracker = 1
    option_in_logic = 2
    default = 1


class GlitchedItemLogicOption(Choice):
    """
    Determines whether glitched logic for items is turned off, displayed in the tracker (yellow boxes) or in logic.
    Glitched logic for items groups all things that can be done to skip progression in an unintended way by
    using items (whether from expeditions or NPC traders) - for example by using the actor to supply canned food from a
    variety theatre.
    This does not include regular gameplay skips or NPC traders.

    Off: Glitched item logic is ignored and not shown in the tracker.

    Tracker: Glitched item logic is shown in the tracker as yellow squares when it would be possible to reach
    checks outside of normal logic.

    In Logic: You are expected to use any available items to reach checks. This may force you into heavy RNG situations
    where you have to grind for specific items. You were warned.

    Defaults to off as item skips might be confusing in the tracker.
    """
    display_name = "Glitched Item Logic"
    option_off = 0
    option_tracker = 1
    option_in_logic = 2
    default = 0
    visibility = Visibility.none


class TrackerMode(Toggle):
    visibility = Visibility.none

######################
# Victory Conditions #
######################


class RequiredPopulationOption(OptionCounter):
    """
    This many citizens of each population must be reached to win the randomizer.
    If a population's required amount is 0, the population will not be required.
    Populations that are not available in the DLCs selected in 'Enabled DLCs' will be ignored.
    Ignore the numbers in front, they are there to make sure this is sorted properly.

    If you are using the options creator, remove all entries you don't want as it will otherwise save 1 instead of 0.
    """
    _populations = ["farmers", "workers", "artisans", "engineers", "investors", "jornaleros",
                    "obreros", "artistas", "explorers", "technicians", "shepherds", "elders", "scholars", "tourists"]
    _default_required_population = {
        f"{idx:02}-{population}": 5000 if population == "investors" else 4000 if population == "artistas"
        else 750 if population == "technicians" else 1000 if population == "scholars"
        else 1500 if population == "tourists" else 0
        for idx, population in enumerate(_populations)
    }

    display_name = "Required Population Amounts"
    valid_keys = _default_required_population.keys()
    default = _default_required_population
    min = 0


class RequiredSkyscrapersOption(OptionCounter):
    """
    This many buildings of each skyscraper type must be built to win the randomizer.
    If a building's required amount is 0, the building will not be required.
    Amounts greater than 1 will be treated as 1 for the Skyline Tower as it is a unique building.
    Has no effect unless The High Life DLC is enabled.
    Ignore the numbers in front, they are there to make sure this is sorted properly.

    If you are using the options creator, remove all entries you don't want as it will otherwise save 1 instead of 0.
    """
    _skyscrapers = ["engineer-level-1", "engineer-level-2", "engineer-level-3", "investor-level-1",
                    "investor-level-2", "investor-level-3", "investor-level-4", "investor-level-5", "skyline-tower"]
    _default_required_skyscrapers = {
        f"{idx:02}-{skyscraper}":
        15 if skyscraper == "investor-level-5" else 0
        for idx, skyscraper in enumerate(_skyscrapers)
    }

    display_name = "Required Skyscrapers"
    valid_keys = _default_required_skyscrapers.keys()
    default = _default_required_skyscrapers
    min = 0


class RequiredMonumentsOption(OptionList):
    """
    Each of the monuments in this list must be built to win the randomizer.
    Monuments that are not available in the DLCs selected in 'Enabled DLCs' will be ignored.
    Find the Skyline Tower under 'Required Skyscrapers' instead as it is also a residence.

    Valid keys: 'worlds-fair', 'research-institute', 'arctic-airship-hangar', 'the-iron-tower',
    'ow-rigid-airship-hangar', 'nw-rigid-airship-hangar', 'dam', 'grand-stadium'
    """
    display_name = "Required Monuments"
    valid_keys = ["worlds-fair", "research-institute", "arctic-airship-hangar", "the-iron-tower",
                  "ow-rigid-airship-hangar", "nw-rigid-airship-hangar", "dam", "grand-stadium"]
    default = []

###############
# Mod Support #
###############


class EnableMineSlotUnificationOption(Toggle):
    """
    Enables support for the mod 'Mine Slot Unification (Taludas)'.

    Removes the requirement for settling other islands from mines in the Old World.
    """
    display_name = "Enable Mine Slot Unification (Taludas)"

###########################
# Item & Location Options #
###########################


class A1800ExcludeLocations(ExcludeLocations):
    """
    Prevent these locations from having an important item.

    Available groups (case sensitive): Farmers, Workers, Artisans, Engineers, Investors, Tourists,
    Jornaleros, Obreros, Artistas, Explorers, Technicians, Shepherds, Elders, Scholars, Skyscrapers,
    Skyscrapers: Level 5, Enter: New World, Enter: The Arctic, Enter: Enbesa, Recipes, Restaurant Recipes,
    Cafe Recipes, Bar Recipes, The Iron Tower Recipes, Department Store Recipes, Furniture Store Recipes,
    Drug Store Recipes
    """
    default = frozenset({
        "(Build 1 OW: Cafe) THEN (Have 1 Elephant Enclosure (Zoo, Eastern Elephant or Elephant)) (OW: Cafe: Palmier Biscuit)",
        "(Build 1 OW: The Iron Tower) THEN (Hidden quest: Complete the set 'Polar Circle' in an OW: Zoo (Arctic Fox, Great Auk, Narwhal, Polar Bear, Ringed Seal, Walrus)) (OW: The Iron Tower: Age of Exploration)",
        "(Build 1 OW: The Iron Tower) THEN (Hidden quest: Socket a 'Lobsterman' in a Harbourmaster's Office in Enbesa) (OW: The Iron Tower: Homard Lit de Terroir)",
        "(Build 1 OW: Furniture Store) THEN (Complete the set 'Eastern Jungle' in an OW: Zoo (Eastern Elephant, Chital, Eastern Water Buffalo, Crocodile, Peacock, Tiger)) (OW: Furniture Store: Vanity Screens)",
        "(Build 1 OW: Drug Store) THEN (Complete the set 'Icebound' in an OW: Museum (Collection Of Lost Expedition Relics, Frozen Woolly Mammoth, Wolf Pup Mummy)) (OW: Drug Store: Face Cream)",
        "4000 Scholars (OW: Telephone Manufacturer)",
        "7000 Scholars (OW: Radio Tower)",
        "2000 Tourists (OW: Chemical Plant: Souvenirs)",
        "4000 Tourists (OW: The Iron Tower)",
        "6000 Artistas (OW: City Hospital)",
        "6000 Artistas (NW: Scooter Factory)",
        "6000 Artistas (NW: Laboratory: Medicine)",
        "6000 Artistas (NW: City Hospital)",
        "6000 Artistas (NW: Grand Stadium: Foundations)",
        "6000 Artistas (NW: Grand Stadium: Superstructure)",
        "6000 Artistas (NW: Grand Stadium)",
        "Build 25 OW: Investor Skyscraper: Level 5 (OW: Skyline Tower: Foundations)",
        "Build 40 OW: Investor Skyscraper: Level 5 (OW: Skyline Tower: Superstructure)",
        "Build 55 OW: Investor Skyscraper: Level 5 (OW: Skyline Tower: Glazing)",
        "Build 75 OW: Investor Skyscraper: Level 5 (OW: Skyline Tower)",
        "(Build 1 OW: Drug Store) THEN (Build 40 OW: Investor Skyscraper: Level 5) (OW: Drug Store: Detergent)",
    })


@dataclass
class A1800Options(PerGameCommonOptions):
    # Game Options (=> ungrouped)
    enabled_dlcs: EnabledDLCsOption
    enable_docklands_logic: EnableDocklandsLogicOption
    enforce_cape_trelawney: EnforceCapeTrelawneyOption
    enable_progressive_unlocks: EnableProgressiveUnlocksOption
    hint_mode: HintModeOption
    start_with_flagship: StartWithFlagshipOption
    start_with_trading_post: StartWithTradingPostOption
    enabled_npc_traders: EnabledNPCTradersOption
    required_street_for_settling: RequiredStreetForSettlingOption
    allow_hacienda_residences_upon_unlock: AllowHaciendaResidencesUponUnlockOption
    incident_difficulty: IncidentDifficultyOption
    free_goods_and_ships: FreeGoodsAndShipsOption
    glitched_gameplay_logic: GlitchedGameplayLogicOption
    glitched_npc_trader_logic: GlitchedNPCTraderLogicOption
    glitched_item_logic: GlitchedItemLogicOption
    tracker_mode: TrackerMode

    # Victory Conditions
    required_population: RequiredPopulationOption
    required_skyscrapers: RequiredSkyscrapersOption
    required_monuments: RequiredMonumentsOption

    # Mod Support
    enable_mine_slot_unification: EnableMineSlotUnificationOption

    # Item & Location Options
    exclude_locations: A1800ExcludeLocations


a1800_option_groups: list[OptionGroup] = [
    OptionGroup("Victory Conditions", [
        RequiredPopulationOption,
        RequiredSkyscrapersOption,
        RequiredMonumentsOption,
    ]),
    OptionGroup("Mod Support", [
        EnableMineSlotUnificationOption,
    ]),
    OptionGroup("Item & Location Options", [
        A1800ExcludeLocations,
    ])
]


a1800_option_presets: dict[str, dict[str, Any]] = {
    "Vanilla": {
        "enabled_dlcs": [],
        "enable_docklands_logic": False,
        "enforce_cape_trelawney": 0,
        "enable_progressive_unlocks": True,
        "hint_mode": 0,
        "start_with_flagship": False,
        "start_with_trading_post": True,
        "enabled_npc_traders": ["eli-bleakworth", "madame-kahina", "isabel-sarmento"],
        "required_street_for_settling": 0,
        "allow_hacienda_residences_upon_unlock": False,
        "incident_difficulty": 1,
        "free_goods_and_ships": 1,
        "glitched_gameplay_logic": 1,
        "glitched_npc_trader_logic": 1,
        "glitched_item_logic": 0,
        "required_population": {
            "00-farmers": 0,
            "01-workers": 0,
            "02-artisans": 0,
            "03-engineers": 0,
            "04-investors": 5000,
            "05-jornaleros": 0,
            "06-obreros": 1500,
            "07-artistas": 0,
            "08-explorers": 0,
            "09-technicians": 0,
            "10-shepherds": 0,
            "11-elders": 0,
            "12-scholars": 0,
            "13-tourists": 0,
        },
        "required_skyscrapers": {
            "00-engineer-level-1": 0,
            "01-engineer-level-2": 0,
            "02-engineer-level-3": 0,
            "03-investor-level-1": 0,
            "04-investor-level-2": 0,
            "05-investor-level-3": 0,
            "06-investor-level-4": 0,
            "07-investor-level-5": 0,
            "08-skyline-tower": 0,
        },
        "required_monuments": [],
        "enable_mine_slot_unification": False,
        "exclude_locations": [],
    },
    "Short": {
        "enabled_dlcs": [
            "sunken-treasures", "botanica", "seat-of-power", "bright-harvest", "seeds-of-change", "empire-of-the-skies"
        ],
        "enable_docklands_logic": False,
        "enforce_cape_trelawney": 0,
        "enable_progressive_unlocks": True,
        "hint_mode": 0,
        "start_with_flagship": True,
        "start_with_trading_post": True,
        "enabled_npc_traders": ["eli-bleakworth", "madame-kahina", "isabel-sarmento"],
        "required_street_for_settling": 0,
        "allow_hacienda_residences_upon_unlock": False,
        "incident_difficulty": 1,
        "free_goods_and_ships": 2,
        "glitched_gameplay_logic": 1,
        "glitched_npc_trader_logic": 1,
        "glitched_item_logic": 0,
        "required_population": {
            "00-farmers": 0,
            "01-workers": 0,
            "02-artisans": 0,
            "03-engineers": 0,
            "04-investors": 1,
            "05-jornaleros": 0,
            "06-obreros": 600,
            "07-artistas": 0,
            "08-explorers": 0,
            "09-technicians": 0,
            "10-shepherds": 0,
            "11-elders": 0,
            "12-scholars": 0,
            "13-tourists": 0,
        },
        "required_skyscrapers": {
            "00-engineer-level-1": 0,
            "01-engineer-level-2": 0,
            "02-engineer-level-3": 0,
            "03-investor-level-1": 0,
            "04-investor-level-2": 0,
            "05-investor-level-3": 0,
            "06-investor-level-4": 0,
            "07-investor-level-5": 0,
            "08-skyline-tower": 0,
        },
        "required_monuments": [],
        "enable_mine_slot_unification": False,
        "exclude_locations": [
            "Investors",
            "(1500 Obreros) AND (500 Engineers) (Alicanto)",
            "(1500 Obreros) AND (500 Engineers) (Alicanto (Armed))",
            "(1500 Obreros) AND (500 Engineers) (Dtundtuncan)",
            "(1500 Obreros) AND (500 Engineers) (Quetzalcoatl)",
            "(Build 1 AR: Arctic Airship Hangar) AND (1500 Obreros) AND (500 Engineers) (Manticore)",
            "(Build 1 AR: Arctic Airship Hangar) AND (1500 Obreros) AND (500 Engineers) (Manticore (Armed))",
            "(Build 1 AR: Arctic Airship Hangar) AND (1500 Obreros) AND (500 Engineers) (Pegasus)",
            "(Build 1 AR: Arctic Airship Hangar) AND (1500 Obreros) AND (500 Engineers) (Zephyr)",
            "1000 Obreros (NW: Zoo)",
            "1000 Obreros (NW: Tobacco Plantation)",
            "1000 Obreros (NW: Marquetry Workshop)",
            "1000 Obreros (NW: Cigar Factory)",
            "1500 Obreros (NW: Museum)",
            "1500 Obreros (NW: Anti-Armour Gun)",
            "1500 Obreros (NW: Sugar Refinery)",
            "1500 Obreros (NW: Cocoa Plantation)",
            "1500 Obreros (NW: Chocolate Factory)",
            "1500 Obreros (NW: Large Warehouse)",
            "1500 Obreros (NW: Large Trading Post)",
            "1500 Obreros (NW: Botanical Garden)",
        ],
    },
    "Default": {
        "enabled_dlcs": [
            "sunken-treasures", "botanica", "the-passage", "seat-of-power", "bright-harvest", "land-of-lions",
            "tourist-season", "the-high-life", "seeds-of-change", "empire-of-the-skies", "new-world-rising"
        ],
        "enable_docklands_logic": False,
        "enforce_cape_trelawney": 0,
        "enable_progressive_unlocks": True,
        "hint_mode": 0,
        "start_with_flagship": False,
        "start_with_trading_post": True,
        "enabled_npc_traders": ["eli-bleakworth", "madame-kahina", "isabel-sarmento"],
        "required_street_for_settling": 0,
        "allow_hacienda_residences_upon_unlock": False,
        "incident_difficulty": 1,
        "free_goods_and_ships": 1,
        "glitched_gameplay_logic": 1,
        "glitched_npc_trader_logic": 1,
        "glitched_item_logic": 0,
        "required_population": {
            "00-farmers": 0,
            "01-workers": 0,
            "02-artisans": 0,
            "03-engineers": 0,
            "04-investors": 5000,
            "05-jornaleros": 0,
            "06-obreros": 0,
            "07-artistas": 4000,
            "08-explorers": 0,
            "09-technicians": 750,
            "10-shepherds": 0,
            "11-elders": 0,
            "12-scholars": 1000,
            "13-tourists": 1500,
        },
        "required_skyscrapers": {
            "00-engineer-level-1": 0,
            "01-engineer-level-2": 0,
            "02-engineer-level-3": 0,
            "03-investor-level-1": 0,
            "04-investor-level-2": 0,
            "05-investor-level-3": 0,
            "06-investor-level-4": 0,
            "07-investor-level-5": 15,
            "08-skyline-tower": 0,
        },
        "required_monuments": [],
        "enable_mine_slot_unification": False,
        "exclude_locations": [
            "(Build 1 OW: Cafe) THEN (Have 1 Elephant Enclosure (Zoo, Eastern Elephant or Elephant)) (OW: Cafe: Palmier Biscuit)",
            "(Build 1 OW: The Iron Tower) THEN (Hidden quest: Complete the set 'Polar Circle' in an OW: Zoo (Arctic Fox, Great Auk, Narwhal, Polar Bear, Ringed Seal, Walrus)) (OW: The Iron Tower: Age of Exploration)",
            "(Build 1 OW: The Iron Tower) THEN (Hidden quest: Socket a 'Lobsterman' in a Harbourmaster's Office in Enbesa) (OW: The Iron Tower: Homard Lit de Terroir)",
            "(Build 1 OW: Furniture Store) THEN (Complete the set 'Eastern Jungle' in an OW: Zoo (Eastern Elephant, Chital, Eastern Water Buffalo, Crocodile, Peacock, Tiger)) (OW: Furniture Store: Vanity Screens)",
            "(Build 1 OW: Drug Store) THEN (Complete the set 'Icebound' in an OW: Museum (Collection Of Lost Expedition Relics, Frozen Woolly Mammoth, Wolf Pup Mummy)) (OW: Drug Store: Face Cream)",
            "4000 Scholars (OW: Telephone Manufacturer)",
            "7000 Scholars (OW: Radio Tower)",
            "2000 Tourists (OW: Chemical Plant: Souvenirs)",
            "4000 Tourists (OW: The Iron Tower)",
            "6000 Artistas (OW: City Hospital)",
            "6000 Artistas (NW: Scooter Factory)",
            "6000 Artistas (NW: Laboratory: Medicine)",
            "6000 Artistas (NW: City Hospital)",
            "6000 Artistas (NW: Grand Stadium: Foundations)",
            "6000 Artistas (NW: Grand Stadium: Superstructure)",
            "6000 Artistas (NW: Grand Stadium)",
            "Build 25 OW: Investor Skyscraper: Level 5 (OW: Skyline Tower: Foundations)",
            "Build 40 OW: Investor Skyscraper: Level 5 (OW: Skyline Tower: Superstructure)",
            "Build 55 OW: Investor Skyscraper: Level 5 (OW: Skyline Tower: Glazing)",
            "Build 75 OW: Investor Skyscraper: Level 5 (OW: Skyline Tower)",
            "(Build 1 OW: Drug Store) THEN (Build 40 OW: Investor Skyscraper: Level 5) (OW: Drug Store: Detergent)",
        ],
    },
    "Full": {
        "enabled_dlcs": [
            "sunken-treasures", "botanica", "the-passage", "seat-of-power", "bright-harvest", "land-of-lions",
            "docklands", "tourist-season", "the-high-life", "seeds-of-change", "empire-of-the-skies", "new-world-rising"
        ],
        "enable_docklands_logic": False,
        "enforce_cape_trelawney": 0,
        "enable_progressive_unlocks": True,
        "hint_mode": 0,
        "start_with_flagship": False,
        "start_with_trading_post": True,
        "enabled_npc_traders": ["eli-bleakworth", "madame-kahina", "isabel-sarmento"],
        "required_street_for_settling": 0,
        "allow_hacienda_residences_upon_unlock": False,
        "incident_difficulty": 1,
        "free_goods_and_ships": 1,
        "glitched_gameplay_logic": 1,
        "glitched_npc_trader_logic": 1,
        "glitched_item_logic": 0,
        "required_population": {
            "00-farmers": 0,
            "01-workers": 0,
            "02-artisans": 0,
            "03-engineers": 0,
            "04-investors": 5000,
            "05-jornaleros": 0,
            "06-obreros": 0,
            "07-artistas": 6000,
            "08-explorers": 0,
            "09-technicians": 750,
            "10-shepherds": 0,
            "11-elders": 0,
            "12-scholars": 7000,
            "13-tourists": 4000,
        },
        "required_skyscrapers": {
            "00-engineer-level-1": 0,
            "01-engineer-level-2": 0,
            "02-engineer-level-3": 15,
            "03-investor-level-1": 0,
            "04-investor-level-2": 0,
            "05-investor-level-3": 0,
            "06-investor-level-4": 0,
            "07-investor-level-5": 75,
            "08-skyline-tower": 1,
        },
        "required_monuments": [
            "worlds-fair", "research-institute", "arctic-airship-hangar", "the-iron-tower", "ow-rigid-airship-hangar",
            "nw-rigid-airship-hangar", "dam", "grand-stadium"
        ],
        "enable_mine_slot_unification": False,
        "exclude_locations": [
            "(Build 1 OW: Cafe) THEN (Have 1 Elephant Enclosure (Zoo, Eastern Elephant or Elephant)) (OW: Cafe: Palmier Biscuit)",
            "(Build 1 OW: The Iron Tower) THEN (Hidden quest: Complete the set 'Polar Circle' in an OW: Zoo (Arctic Fox, Great Auk, Narwhal, Polar Bear, Ringed Seal, Walrus)) (OW: The Iron Tower: Age of Exploration)",
            "(Build 1 OW: The Iron Tower) THEN (Hidden quest: Socket a 'Lobsterman' in a Harbourmaster's Office in Enbesa) (OW: The Iron Tower: Homard Lit de Terroir)",
            "(Build 1 OW: Furniture Store) THEN (Complete the set 'Eastern Jungle' in an OW: Zoo (Eastern Elephant, Chital, Eastern Water Buffalo, Crocodile, Peacock, Tiger)) (OW: Furniture Store: Vanity Screens)",
            "(Build 1 OW: Drug Store) THEN (Complete the set 'Icebound' in an OW: Museum (Collection Of Lost Expedition Relics, Frozen Woolly Mammoth, Wolf Pup Mummy)) (OW: Drug Store: Face Cream)",
        ],
    }
}
