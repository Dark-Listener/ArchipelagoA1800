from operator import __eq__
from typing import Self

from ._Enums import TriggerActionType
from ._TriggerAction import TriggerAction
from ._TriggerCondition import TriggerCondition


class Trigger:
    guid: int
    condition: TriggerCondition
    actions: list[TriggerAction]
    auto_register: bool
    auto_self_unlock: bool

    def __init__(self, guid: int, condition: TriggerCondition, actions: TriggerAction | list[TriggerAction], *, auto_register: bool = True, auto_self_unlock: bool = True) -> None:
        self.condition = condition
        self.auto_register = auto_register
        self.auto_self_unlock = auto_self_unlock
        self.guid = guid

        if isinstance(actions, TriggerAction):
            self.actions = [actions]
        else:
            self.actions = actions

    @classmethod
    def from_list(cls, guid: int, triggers: list[Self]) -> Self:
        if any(trigger.guid for trigger in triggers):
            raise ValueError("Triggers in list already have guids")
        identical_condition = len({trigger.condition.get_sort_key() for trigger in triggers}) == 1
        if not identical_condition:
            raise ValueError("Triggers in list did not have identical conditions")

        unlock_actions = [
            action for trigger in triggers for action in trigger.actions if action.type_ == TriggerActionType.UNLOCK]
        remaining_actions = [
            action for trigger in triggers for action in trigger.actions if action.type_ != TriggerActionType.UNLOCK]

        actions: list[TriggerAction] = []
        if unlock_actions:
            actions += [TriggerAction.UNLOCK(
                [guid for action in unlock_actions for guid in action.unlock_guids],
                [guid for action in unlock_actions for guid in action.unhide_guids])]
        actions += remaining_actions

        if not actions:
            raise ValueError("Triggers in list have no actions")

        return cls(guid, triggers[0].condition, actions)
