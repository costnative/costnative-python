from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_instant
from ..models.budget_alert_basis import BudgetAlertBasis

T = TypeVar("T", bound="BudgetAlert")


@_attrs_define
class BudgetAlert:
    """
    Attributes:
        threshold_percent (float): The percent of the period's amount that sets the alert off, a whole number.
        basis (BudgetAlertBasis | str): What is compared with the threshold: `actual`, the spend so far, or `forecast`,
            the spend forecast for the end of the period.
        channel_ids (list[str]): The notification channels this threshold is sent to, in the order of their IDs.
        has_fired (bool | None): Whether the threshold was crossed in the current period. Null when the token may not
            read costs (`viewCosts`).
        fired_at (datetime.datetime | None): When the threshold was crossed. Null when it was not, and when the token
            may not read costs (`viewCosts`).
    """

    threshold_percent: float
    basis: BudgetAlertBasis | str
    channel_ids: list[str]
    has_fired: bool | None
    fired_at: datetime.datetime | None

    def to_dict(self) -> dict[str, Any]:
        threshold_percent = self.threshold_percent

        basis = self.basis

        channel_ids = self.channel_ids

        has_fired: bool | None
        has_fired = self.has_fired

        fired_at: None | str
        if isinstance(self.fired_at, datetime.datetime):
            fired_at = sent_instant("fired_at", self.fired_at)

        else:
            fired_at = self.fired_at

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "thresholdPercent": threshold_percent,
                "basis": basis,
                "channelIds": channel_ids,
                "hasFired": has_fired,
                "firedAt": fired_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        threshold_percent = d.pop("thresholdPercent")

        basis = d.pop("basis")

        channel_ids = cast(list[str], d.pop("channelIds"))

        def _parse_has_fired(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        has_fired = _parse_has_fired(d.pop("hasFired"))

        def _parse_fired_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                fired_at_type_0 = datetime.datetime.fromisoformat(data)

                return fired_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        fired_at = _parse_fired_at(d.pop("firedAt"))

        budget_alert = cls(
            threshold_percent=threshold_percent,
            basis=basis,
            channel_ids=channel_ids,
            has_fired=has_fired,
            fired_at=fired_at,
        )

        return budget_alert
