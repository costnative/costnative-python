from __future__ import annotations

import decimal
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_decimal, sent_object
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.budget_line_amount_request import BudgetLineAmountRequest


T = TypeVar("T", bound="BudgetLineRequest")


@_attrs_define
class BudgetLineRequest:
    """
    Attributes:
        value (str): The value of the split the line is for, such as a service's name. Each value can stand in one line.
            At most 512 characters.
        team_id (None | str | Unset): The team that answers for the line. Left out, there is none.
        channel_ids (list[str] | None | Unset): The notification channels the line's own alerts are sent to. Left out,
            there are none. At most 20.
        amount (decimal.Decimal | str | None | Unset): One amount for every period. Give this or `amounts`. Both are
            taken only when every one of `amounts` is this amount. 0 or more, below 10^16 and with at most two decimals.
        amounts (list[BudgetLineAmountRequest] | None | Unset): An amount for each of the budget's periods. Give this or
            `amount`. Both are taken only when every one of these is that amount.
    """

    value: str
    team_id: None | str | Unset = UNSET
    channel_ids: list[str] | None | Unset = UNSET
    amount: decimal.Decimal | str | None | Unset = UNSET
    amounts: list[BudgetLineAmountRequest] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        value = self.value

        team_id: None | str | Unset
        if isinstance(self.team_id, Unset):
            team_id = UNSET
        else:
            team_id = self.team_id

        channel_ids: list[str] | None | Unset
        if isinstance(self.channel_ids, Unset):
            channel_ids = UNSET
        elif isinstance(self.channel_ids, list):
            channel_ids = self.channel_ids

        else:
            channel_ids = self.channel_ids

        amount: None | str | Unset
        if isinstance(self.amount, Unset):
            amount = UNSET
        elif isinstance(self.amount, (decimal.Decimal, float, int)):
            amount = sent_decimal("amount", self.amount)

        else:
            amount = self.amount

        amounts: list[dict[str, Any]] | None | Unset
        if isinstance(self.amounts, Unset):
            amounts = UNSET
        elif isinstance(self.amounts, list):
            amounts = []
            for amounts_type_0_item_data in self.amounts:
                amounts_type_0_item = sent_object(
                    "amounts_type_0_item_data", amounts_type_0_item_data
                )

                amounts.append(amounts_type_0_item)

        else:
            amounts = self.amounts

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "value": value,
            }
        )
        if team_id is not UNSET:
            field_dict["teamId"] = team_id
        if channel_ids is not UNSET:
            field_dict["channelIds"] = channel_ids
        if amount is not UNSET:
            field_dict["amount"] = amount
        if amounts is not UNSET:
            field_dict["amounts"] = amounts

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.budget_line_amount_request import BudgetLineAmountRequest

        d = dict(src_dict)
        value = d.pop("value")

        def _parse_team_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        team_id = _parse_team_id(d.pop("teamId", UNSET))

        def _parse_channel_ids(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                channel_ids_type_0 = cast(list[str], data)

                return channel_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        channel_ids = _parse_channel_ids(d.pop("channelIds", UNSET))

        def _parse_amount(data: object) -> decimal.Decimal | str | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(decimal.Decimal | str | None | Unset, data)

        amount = _parse_amount(d.pop("amount", UNSET))

        def _parse_amounts(
            data: object,
        ) -> list[BudgetLineAmountRequest] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                amounts_type_0 = []
                _amounts_type_0 = data
                for amounts_type_0_item_data in _amounts_type_0:
                    amounts_type_0_item = BudgetLineAmountRequest.from_dict(
                        amounts_type_0_item_data
                    )

                    amounts_type_0.append(amounts_type_0_item)

                return amounts_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[BudgetLineAmountRequest] | None | Unset, data)

        amounts = _parse_amounts(d.pop("amounts", UNSET))

        budget_line_request = cls(
            value=value,
            team_id=team_id,
            channel_ids=channel_ids,
            amount=amount,
            amounts=amounts,
        )

        return budget_line_request
