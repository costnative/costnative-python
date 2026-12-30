from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object

if TYPE_CHECKING:
    from ..models.exchange_rate_policy import ExchangeRatePolicy


T = TypeVar("T", bound="ExchangeRatePolicyStatus")


@_attrs_define
class ExchangeRatePolicyStatus:
    """
    Attributes:
        is_included (bool): Whether the plan includes exchange rate policies. Without them no policy converts a figure.
        current (ExchangeRatePolicy | None): The policy in force today. Null when there is none and when the plan does
            not include them. The workspace's own currency settings then convert.
        history (list[ExchangeRatePolicy]): Every policy of the workspace, the latest first.
    """

    is_included: bool
    current: ExchangeRatePolicy | None
    history: list[ExchangeRatePolicy]

    def to_dict(self) -> dict[str, Any]:
        from ..models.exchange_rate_policy import ExchangeRatePolicy

        is_included = self.is_included

        current: dict[str, Any] | None
        if isinstance(self.current, (ExchangeRatePolicy, Mapping)):
            current = sent_object("current", self.current)

        else:
            current = self.current

        history = []
        for history_item_data in self.history:
            history_item = sent_object("history_item_data", history_item_data)

            history.append(history_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "isIncluded": is_included,
                "current": current,
                "history": history,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.exchange_rate_policy import ExchangeRatePolicy

        d = dict(src_dict)
        is_included = d.pop("isIncluded")

        def _parse_current(data: object) -> ExchangeRatePolicy | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                current_type_0 = ExchangeRatePolicy.from_dict(data)

                return current_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ExchangeRatePolicy | None, data)

        current = _parse_current(d.pop("current"))

        history = []
        _history = d.pop("history")
        for history_item_data in _history:
            history_item = ExchangeRatePolicy.from_dict(history_item_data)

            history.append(history_item)

        exchange_rate_policy_status = cls(
            is_included=is_included,
            current=current,
            history=history,
        )

        return exchange_rate_policy_status
