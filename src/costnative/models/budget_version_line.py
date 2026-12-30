from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object

if TYPE_CHECKING:
    from ..models.budget_line_amount import BudgetLineAmount


T = TypeVar("T", bound="BudgetVersionLine")


@_attrs_define
class BudgetVersionLine:
    """
    Attributes:
        value (str): The value of the split the line is for, such as a service's name.
        amount (None | str): The line's amount for every period. Null when the periods have different amounts.
        amounts (list[BudgetLineAmount]): The line's amount for each period in the version's `periods`.
    """

    value: str
    amount: None | str
    amounts: list[BudgetLineAmount]

    def to_dict(self) -> dict[str, Any]:
        value = self.value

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

        budget_version_line = cls(
            value=value,
            amount=amount,
            amounts=amounts,
        )

        return budget_version_line
