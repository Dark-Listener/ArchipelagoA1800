from enum import Enum
from functools import reduce
from typing import TYPE_CHECKING

from ._Enums import DLC, NO_REGION, Region


if TYPE_CHECKING:
    from ..Options import A1800Options


class ParsedOptions:
    class EnforceCapeTrelawney(Enum):
        OFF = 0
        BY_ARTISANS = 1
        BY_ENGINEERS = 2
        BY_INVESTORS = 3

    class HintMode(Enum):
        OFF = 0
        LOCAL = 1
        GLOBAL = 2

    class NPCTraders(Enum):
        ELI_BLEAKWORTH = 0
        MADAME_KAHINA = 1
        ISABEL_SARMENTO = 2
        ANNE_HARLOW = 3
        JEAN_LA_FORTUNE = 4

    def _to_trader(self, name: str) -> NPCTraders:
        match(name):
            case "eli-bleakworth":
                return self.NPCTraders.ELI_BLEAKWORTH
            case "madame-kahina":
                return self.NPCTraders.MADAME_KAHINA
            case "isabel-sarmento":
                return self.NPCTraders.ISABEL_SARMENTO
            case "anne-harlow":
                return self.NPCTraders.ANNE_HARLOW
            case "jean-la-fortune":
                return self.NPCTraders.JEAN_LA_FORTUNE
            case _:
                assert False

    class IncidentDifficulty(Enum):
        EASY = 0
        NORMAL = 1
        CHALLENGING = 2
        BRUTAL = 3

    class FreeGoodsAndShips(Enum):
        MINIMAL = 0
        IN_LOGIC = 1
        IN_LOGIC_GENEROUS = 2
        VANILLA = 3
        GENEROUS = 4

    class GlitchedLogic(Enum):
        OFF = 0
        TRACKER = 1
        IN_LOGIC = 2

    def __init__(self, options: "A1800Options"):
        ### Game Options ###
        self.full_accessibility = options.accessibility == "full"

        self.enabled_dlcs = DLC.VANILLA
        if options.enabled_dlcs.value:
            self.enabled_dlcs |= reduce(DLC.__or__, (
                dlc for dlc in DLC.__members__.values()
                if (dlc.name or "").replace("_", "-").lower() in set(options.enabled_dlcs)
            ))

        self.enable_docklands_logic = bool(options.enable_docklands_logic)

        self.enforce_cape_trelawney = ParsedOptions.EnforceCapeTrelawney(int(options.enforce_cape_trelawney.value))

        self.enable_progressive_unlocks = bool(options.enable_progressive_unlocks)

        self.hint_mode = ParsedOptions.HintMode(int(options.hint_mode.value))

        self.start_with_flagship = bool(options.start_with_flagship)
        self.start_with_trading_post = bool(options.start_with_trading_post)

        self.enabled_npc_traders = [self._to_trader(trader) for trader in set(options.enabled_npc_traders)]

        self.paved_street_for_settling = options.required_street_for_settling.value & 1
        self.hacienda_street_for_settling = options.required_street_for_settling.value & 2

        self.allow_hacienda_residences_upon_unlock = bool(options.allow_hacienda_residences_upon_unlock)

        self.incident_difficulty = ParsedOptions.IncidentDifficulty(int(options.incident_difficulty.value))

        self.free_goods_and_ships = ParsedOptions.FreeGoodsAndShips(int(options.free_goods_and_ships.value))

        self.glitched_gameplay_logic = ParsedOptions.GlitchedLogic(int(options.glitched_gameplay_logic))

        self.glitched_npc_trader_logic = ParsedOptions.GlitchedLogic(int(options.glitched_npc_trader_logic))

        self.glitched_item_logic = ParsedOptions.GlitchedLogic(int(options.glitched_item_logic))

        self.tracker_mode = bool(options.tracker_mode)

        ### Victory Conditions ###
        self.required_population = {
            name.split("-")[1].title(): int(amount)
            for name, amount in options.required_population.value.items() if int(amount) > 0
        }

        self.required_skyscrapers = {
            name.split('-', 1)[1].replace("-", " ").title() if "skyline-tower" in name else
            f"{name.split('-')[1].title()} Skyscraper: Level {name.split('-')[3]}": 1 if "skyline-tower" in name else int(amount)
            for name, amount in options.required_skyscrapers.value.items() if int(amount) > 0
        }

        self.required_monuments: list[tuple[str, Region]] = []
        for name in dict.fromkeys(options.required_monuments.value).keys():
            proper_name = name.replace("-", " ").title().replace("Worlds", "World's")
            if proper_name.startswith("Ow "):
                region = Region.OW
            elif proper_name.startswith("Nw "):
                region = Region.NW
            elif proper_name.startswith("Ar "):
                region = Region.AR
            elif proper_name.startswith("En "):
                region = Region.EN
            else:
                region = NO_REGION
                proper_name = "   " + proper_name
            proper_name = proper_name[3:]
            self.required_monuments.append((proper_name, region))

        ### Mod Support ###
        self.enable_mine_slot_unification = bool(options.enable_mine_slot_unification)
