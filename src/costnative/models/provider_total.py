from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_instant
from ..models.provider_total_status import ProviderTotalStatus

T = TypeVar("T", bound="ProviderTotal")


@_attrs_define
class ProviderTotal:
    """
    Attributes:
        status (ProviderTotalStatus | str): Whether the two totals agree: `agrees`, `differs`, `noData` when neither
            side has cost, `notCompared` yet, or `noProviderTotal` when none is read for this connection.
        reason (None | str): Why there is no comparison, in one sentence for a person to read. Null when there is one.
        provider_amount (None | str): The provider's own total for the month. Null without a comparison in one currency,
            and when amounts are withheld.
        tracked_amount (None | str): The total of the month's collected cost. Null without a comparison in one currency,
            and when amounts are withheld.
        difference (None | str): The tracked amount less the provider's. Null without a comparison in one currency, and
            when amounts are withheld.
        tolerance (None | str): How far the two totals may differ and still agree. Null without a comparison in one
            currency, and when amounts are withheld.
        currency (None | str): The currency of the amounts, as an ISO 4217 code. Null without a comparison, and when the
            totals are not in one currency.
        compared_at (datetime.datetime | None): When the month was last compared. Null when it has not been.
    """

    status: ProviderTotalStatus | str
    reason: None | str
    provider_amount: None | str
    tracked_amount: None | str
    difference: None | str
    tolerance: None | str
    currency: None | str
    compared_at: datetime.datetime | None

    def to_dict(self) -> dict[str, Any]:
        status = self.status

        reason: None | str
        reason = self.reason

        provider_amount: None | str
        provider_amount = self.provider_amount

        tracked_amount: None | str
        tracked_amount = self.tracked_amount

        difference: None | str
        difference = self.difference

        tolerance: None | str
        tolerance = self.tolerance

        currency: None | str
        currency = self.currency

        compared_at: None | str
        if isinstance(self.compared_at, datetime.datetime):
            compared_at = sent_instant("compared_at", self.compared_at)

        else:
            compared_at = self.compared_at

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "status": status,
                "reason": reason,
                "providerAmount": provider_amount,
                "trackedAmount": tracked_amount,
                "difference": difference,
                "tolerance": tolerance,
                "currency": currency,
                "comparedAt": compared_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        status = d.pop("status")

        def _parse_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        reason = _parse_reason(d.pop("reason"))

        def _parse_provider_amount(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        provider_amount = _parse_provider_amount(d.pop("providerAmount"))

        def _parse_tracked_amount(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        tracked_amount = _parse_tracked_amount(d.pop("trackedAmount"))

        def _parse_difference(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        difference = _parse_difference(d.pop("difference"))

        def _parse_tolerance(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        tolerance = _parse_tolerance(d.pop("tolerance"))

        def _parse_currency(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        currency = _parse_currency(d.pop("currency"))

        def _parse_compared_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                compared_at_type_0 = datetime.datetime.fromisoformat(data)

                return compared_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        compared_at = _parse_compared_at(d.pop("comparedAt"))

        provider_total = cls(
            status=status,
            reason=reason,
            provider_amount=provider_amount,
            tracked_amount=tracked_amount,
            difference=difference,
            tolerance=tolerance,
            currency=currency,
            compared_at=compared_at,
        )

        return provider_total
