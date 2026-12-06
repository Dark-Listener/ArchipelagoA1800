from dataclasses import dataclass, field
from typing import Optional, TYPE_CHECKING

from BaseClasses import Item, ItemClassification as IC

from .data import A1800EventItem, A1800Unlock, DLC, Region, START_REGION, TriggerConditionType, UnlockType

if TYPE_CHECKING:
    from . import A1800World


@dataclass
class A1800ItemData:
    name: str
    ICification: IC
    dlc: set[DLC]
    guid: Optional[int] = None
    unlock_guids: list[int] = field(default_factory=lambda: [])
    hints: list[tuple[str, Region]] = field(default_factory=lambda: [])
    ap_code: Optional[int] = None
    is_early: bool = False
    is_starting_item: bool = False
    is_progressive: bool = False
    is_event: bool = False
    event_locations: list[str] = field(default_factory=lambda: [])


class A1800Item(Item):
    game: str = "Anno 1800"
    data: A1800ItemData

    def __init__(self, player: int, data: A1800ItemData):
        super().__init__(data.name, data.ICification, None if data.is_event else data.ap_code, player)
        self.data = data


def _to_item_data(world: "A1800World", obj: A1800EventItem | A1800Unlock) -> Optional[A1800ItemData]:
    if isinstance(obj, A1800Unlock):
        is_starting_item: bool = not obj.is_early \
            and (UnlockType.META in obj.type_
                 or (obj.condition.type_ == TriggerConditionType.SESSION_ENTER
                     and obj.condition.session.region == START_REGION
                     and not world.A1800_DATA.find_session(obj.condition.session).requirements))
        is_progressive = world.A1800_DATA.get_parsed_options(
        ).enable_progressive_unlocks and bool(obj.progressive_ap_item_name) and bool(obj.progressive_ap_code)
        return A1800ItemData(
            obj.progressive_ap_item_name if is_progressive else obj.ap_item_name,
            IC.progression if obj.is_progression else (IC.useful if obj.is_useful else IC.filler),
            obj.dlc,
            obj.ap_item_guid,
            obj.unlock_guids,
            obj.hints,
            obj.progressive_ap_code if is_progressive else obj.ap_code,
            obj.is_early,
            is_starting_item,
            is_progressive,
            False)
    elif obj.is_progression:
        event_locations = [event_location.ap_location_name for event_location_name in obj.locations for event_location
                           in world.A1800_DATA.find_event_locations(event_location_name, obj.name, obj.region)]
        is_starting_item: bool = any(map(lambda ap_location_name: any(
            starting_goods in ap_location_name for starting_goods in [
                "Starting Goods", "Enable Glitched Gameplay Logic", "Enable Glitched NPC Trader Logic", "Enable Glitched Item Logic"
            ]), event_locations))
        return A1800ItemData(
            obj.ap_item_name,
            IC.progression,
            obj.dlc,
            is_starting_item=is_starting_item,
            is_event=True,
            event_locations=event_locations
        )
    else:
        return None


def create_item(world: "A1800World", item: str | A1800ItemData) -> Item:
    if isinstance(item, A1800ItemData):
        data = item
    else:
        ap_item = world.A1800_DATA.find_ap_item(item)
        assert ap_item, f"Couldn't find item for string {item}"
        data = _to_item_data(world, ap_item)
        assert data, f"Couldn't create item data for item {ap_item}"
    return A1800Item(world.player, data)


class Items:
    start_item_data_list: list[A1800ItemData]
    _unlock_item_data_list: list[A1800ItemData]
    _event_item_data_list: list[A1800ItemData]
    _item_data_list: list[A1800ItemData]

    def __init__(self, world: "A1800World") -> None:
        all_unlock_item_data = [item_data for item in world.A1800_DATA.get_unlock_locations()
                                if (item_data := _to_item_data(world, item))]
        self._unlock_item_data_list = [
            item_data for item_data in all_unlock_item_data if not item_data.is_starting_item]
        self.start_item_data_list = [item_data for item_data in all_unlock_item_data if item_data.is_starting_item]

        self._event_item_data_list = [item_data for item in world.A1800_DATA.get_event_items()
                                      if (item_data := _to_item_data(world, item))]
        self.start_item_data_list += [item_data for item_data in self._event_item_data_list if item_data.is_starting_item]

        self._item_data_list = [
            *self._unlock_item_data_list,
            *self._event_item_data_list,
        ]

    def create_and_push_start_items(self, world: "A1800World") -> None:
        for item in self.start_item_data_list:
            world.multiworld.push_precollected(create_item(world, item))

    def create_itempool(self, world: "A1800World") -> list[Item]:
        itempool: list[Item] = []

        for data in self._item_data_list:
            if data.is_event:
                for location_name in data.event_locations:
                    item = create_item(world, data)
                    world.multiworld.get_location(location_name, world.player).place_locked_item(item)
            else:
                item = create_item(world, data)
                itempool.append(item)

            if data.is_early:
                world.multiworld.local_early_items[world.player][data.name] = 1

        return itempool
