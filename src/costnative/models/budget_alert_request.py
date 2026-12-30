from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.budget_alert_basis import BudgetAlertBasis
from ..types import UNSET, Unset

T = TypeVar("T", bound="BudgetAlertRequest")


@_attrs_define
class BudgetAlertRequest:
    """
    Attributes:
        threshold_percent (float): The percent of the period's amount that sets the alert off. A whole number from 1 to
            200.
        basis (BudgetAlertBasis | str | Unset): What is compared with the threshold: `actual`, the spend so far, or
            `forecast`, the spend forecast for the end of the period, which a usage budget refuses. Left out, it is
            `actual`.
        channel_ids (list[str] | None | Unset): The notification channels this threshold is sent to. An empty list means
            none. Left out, a new budget's threshold has none, one the budget already has keeps its own, and one added later
            takes the channels when all the others share the same. At most 20.
    """

    threshold_percent: float
    basis: BudgetAlertBasis | str | Unset = UNSET
    channel_ids: list[str] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        threshold_percent = self.threshold_percent

        basis = self.basis

        channel_ids: list[str] | None | Unset
        if isinstance(self.channel_ids, Unset):
            channel_ids = UNSET
        elif isinstance(self.channel_ids, list):
            channel_ids = self.channel_ids

        else:
            channel_ids = self.channel_ids

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "thresholdPercent": threshold_percent,
            }
        )
        if basis is not UNSET:
            field_dict["basis"] = basis
        if channel_ids is not UNSET:
            field_dict["channelIds"] = channel_ids

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        threshold_percent = d.pop("thresholdPercent")

        basis = d.pop("basis", UNSET)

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

        budget_alert_request = cls(
            threshold_percent=threshold_percent,
            basis=basis,
            channel_ids=channel_ids,
        )

        return budget_alert_request
