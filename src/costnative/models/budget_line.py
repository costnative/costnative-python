from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object

if TYPE_CHECKING:
    from ..models.budget_line_amount import BudgetLineAmount


T = TypeVar("T", bound="BudgetLine")


@_attrs_define
class BudgetLine:
    """
    Attributes:
        value (str): The value of the split the line is for, such as a service's name.
        team_id (None | str): The team that answers for the line. Null when there is none.
        channel_ids (list[str]): The notification channels the line's own alerts are sent to, in the order of their IDs.
        amount (None | str): The line's amount for every period. Null when the periods have different amounts.
        amounts (list[BudgetLineAmount]): The line's amount for each period in the budget's `periods`.
    """

    value: str
    team_id: None | str
    channel_ids: list[str]
    amount: None | str
    amounts: list[BudgetLineAmount]

    def to_dict(self) -> dict[str, Any]:
        value = self.value

        team_id: None | str
        team_id = self.team_id

        channel_ids = self.channel_ids

        amount: None | str
        amount = self.amount

        amounts = []
        for amounts_item_data in self.amounts:
            amounts_item = sent_object("amounts_item_data", amounts_item_data)

            amounts.append(amounts_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "value": value,
                "teamId": team_id,
                "channelIds": channel_ids,
                "amount": amount,
                "amounts": amounts,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.budget_line_amount import BudgetLineAmount

        d = dict(src_dict)
        value = d.pop("value")

        def _parse_team_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        team_id = _parse_team_id(d.pop("teamId"))

        channel_ids = cast(list[str], d.pop("channelIds"))

        def _parse_amount(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        amount = _parse_amount(d.pop("amount"))

        amounts = []
        _amounts = d.pop("amounts")
        for amounts_item_data in _amounts:
            amounts_item = BudgetLineAmount.from_dict(amounts_item_data)

            amounts.append(amounts_item)

        budget_line = cls(
            value=value,
            team_id=team_id,
            channel_ids=channel_ids,
            amount=amount,
            amounts=amounts,
        )

        return budget_line
