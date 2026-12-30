from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_day, sent_instant, sent_object
from ..models.cost_alert_firing_status import CostAlertFiringStatus
from ..models.cost_alert_type import CostAlertType

if TYPE_CHECKING:
    from ..models.cost_alert_firing_condition import CostAlertFiringCondition
    from ..models.cost_alert_threshold import CostAlertThreshold


T = TypeVar("T", bound="CostAlertFiring")


@_attrs_define
class CostAlertFiring:
    """
    Attributes:
        id (str): The firing's ID.
        fired_at (datetime.datetime): When the alert was set off.
        type_ (CostAlertType | str): What the alert watched at that time: `cost`, `tagCoverage` or `anomaly`.
        condition (CostAlertFiringCondition | None): What of a `cost` alert's condition was recorded when it was set
            off. Null for every other type.
        currency (None | str): The currency of the firing's amounts, as an ISO 4217 code. Null when they are
            percentages, for `tagCoverage` and a condition on `grossMargin` or `commitmentCoverage`, and when they are
            quantities, for a condition on `usage`.
        unit (None | str): The unit of the business metric a unit cost is per, such as a request, or the unit the values
            of a condition on `usage` count, such as `Tokens`. Null when the alert measured neither, and for old firings
            that did not record it.
        scale (int | None): How many of `unit` a unit cost is for, such as `1000`. Null when the alert measured no unit
            cost.
        threshold (CostAlertThreshold): The alert's threshold at that time. One of its fields has a value.
        actual_value (str): What was measured: an amount in `currency`, for `scale` of `unit` where it is a unit cost, a
            quantity of `unit` for a condition on `usage`, or else a percent.
        comparison_value (None | str): What it was compared with, such as the cost of the period before or the usual
            daily cost. Null when the alert compares with nothing.
        affected_connection_ids (list[str] | None): The connections the alert was limited to at that time. Null when it
            covered all of the workspace's.
        status (CostAlertFiringStatus | str): Where the firing stands: `open`, `acknowledged` once someone has seen to
            it, or `resolved` once it is over.
        acknowledged_by_user_id (None | str): The member who acknowledged it. Null when nobody has, and when an API
            token that is no member's did.
        acknowledged_at (datetime.datetime | None): When it was acknowledged. Null when it was not.
        resolved_at (datetime.datetime | None): When it was over, because the figure came back within the threshold or
            the alert was archived or changed. Null until then.
        group_value (None | str): The value of the alert's grouping that set it off. Null when the alert checks one
            figure.
        measured_through_date (datetime.date | None): The last day that was measured. Null for a tag coverage alert and
            for old firings that did not record it.
        is_still_arriving (bool): Whether that day's cost was still arriving, so that the figures may have grown since.
        expected_until_date (datetime.date | None): The last day of the note that says to expect this cost. Null when
            there is none.
        is_message_held_back (bool): Whether the notification channels were not told, because a note says to expect the
            cost. `false` again once they were told that it went on for longer.
    """

    id: str
    fired_at: datetime.datetime
    type_: CostAlertType | str
    condition: CostAlertFiringCondition | None
    currency: None | str
    unit: None | str
    scale: int | None
    threshold: CostAlertThreshold
    actual_value: str
    comparison_value: None | str
    affected_connection_ids: list[str] | None
    status: CostAlertFiringStatus | str
    acknowledged_by_user_id: None | str
    acknowledged_at: datetime.datetime | None
    resolved_at: datetime.datetime | None
    group_value: None | str
    measured_through_date: datetime.date | None
    is_still_arriving: bool
    expected_until_date: datetime.date | None
    is_message_held_back: bool

    def to_dict(self) -> dict[str, Any]:
        from ..models.cost_alert_firing_condition import CostAlertFiringCondition

        id = self.id

        fired_at = sent_instant("fired_at", self.fired_at)

        type_ = self.type_

        condition: dict[str, Any] | None
        if isinstance(self.condition, (CostAlertFiringCondition, Mapping)):
            condition = sent_object("condition", self.condition)

        else:
            condition = self.condition

        currency: None | str
        currency = self.currency

        unit: None | str
        unit = self.unit

        scale: int | None
        scale = self.scale

        threshold = sent_object("threshold", self.threshold)

        actual_value = self.actual_value

        comparison_value: None | str
        comparison_value = self.comparison_value

        affected_connection_ids: list[str] | None
        if isinstance(self.affected_connection_ids, list):
            affected_connection_ids = self.affected_connection_ids

        else:
            affected_connection_ids = self.affected_connection_ids

        status = self.status

        acknowledged_by_user_id: None | str
        acknowledged_by_user_id = self.acknowledged_by_user_id

        acknowledged_at: None | str
        if isinstance(self.acknowledged_at, datetime.datetime):
            acknowledged_at = sent_instant("acknowledged_at", self.acknowledged_at)

        else:
            acknowledged_at = self.acknowledged_at

        resolved_at: None | str
        if isinstance(self.resolved_at, datetime.datetime):
            resolved_at = sent_instant("resolved_at", self.resolved_at)

        else:
            resolved_at = self.resolved_at

        group_value: None | str
        group_value = self.group_value

        measured_through_date: None | str
        if isinstance(self.measured_through_date, datetime.date):
            measured_through_date = sent_day(
                "measured_through_date", self.measured_through_date
            )

        else:
            measured_through_date = self.measured_through_date

        is_still_arriving = self.is_still_arriving

        expected_until_date: None | str
        if isinstance(self.expected_until_date, datetime.date):
            expected_until_date = sent_day(
                "expected_until_date", self.expected_until_date
            )

        else:
            expected_until_date = self.expected_until_date

        is_message_held_back = self.is_message_held_back

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "firedAt": fired_at,
                "type": type_,
                "condition": condition,
                "currency": currency,
                "unit": unit,
                "scale": scale,
                "threshold": threshold,
                "actualValue": actual_value,
                "comparisonValue": comparison_value,
                "affectedConnectionIds": affected_connection_ids,
                "status": status,
                "acknowledgedByUserId": acknowledged_by_user_id,
                "acknowledgedAt": acknowledged_at,
                "resolvedAt": resolved_at,
                "groupValue": group_value,
                "measuredThroughDate": measured_through_date,
                "isStillArriving": is_still_arriving,
                "expectedUntilDate": expected_until_date,
                "isMessageHeldBack": is_message_held_back,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.cost_alert_firing_condition import CostAlertFiringCondition
        from ..models.cost_alert_threshold import CostAlertThreshold

        d = dict(src_dict)
        id = d.pop("id")

        fired_at = datetime.datetime.fromisoformat(d.pop("firedAt"))

        type_ = d.pop("type")

        def _parse_condition(data: object) -> CostAlertFiringCondition | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                condition_type_0 = CostAlertFiringCondition.from_dict(data)

                return condition_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CostAlertFiringCondition | None, data)

        condition = _parse_condition(d.pop("condition"))

        def _parse_currency(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        currency = _parse_currency(d.pop("currency"))

        def _parse_unit(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        unit = _parse_unit(d.pop("unit"))

        def _parse_scale(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        scale = _parse_scale(d.pop("scale"))

        threshold = CostAlertThreshold.from_dict(d.pop("threshold"))

        actual_value = d.pop("actualValue")

        def _parse_comparison_value(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        comparison_value = _parse_comparison_value(d.pop("comparisonValue"))

        def _parse_affected_connection_ids(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                affected_connection_ids_type_0 = cast(list[str], data)

                return affected_connection_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        affected_connection_ids = _parse_affected_connection_ids(
            d.pop("affectedConnectionIds")
        )

        status = d.pop("status")

        def _parse_acknowledged_by_user_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        acknowledged_by_user_id = _parse_acknowledged_by_user_id(
            d.pop("acknowledgedByUserId")
        )

        def _parse_acknowledged_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                acknowledged_at_type_0 = datetime.datetime.fromisoformat(data)

                return acknowledged_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        acknowledged_at = _parse_acknowledged_at(d.pop("acknowledgedAt"))

        def _parse_resolved_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                resolved_at_type_0 = datetime.datetime.fromisoformat(data)

                return resolved_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        resolved_at = _parse_resolved_at(d.pop("resolvedAt"))

        def _parse_group_value(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        group_value = _parse_group_value(d.pop("groupValue"))

        def _parse_measured_through_date(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                measured_through_date_type_0 = datetime.date.fromisoformat(data)

                return measured_through_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        measured_through_date = _parse_measured_through_date(
            d.pop("measuredThroughDate")
        )

        is_still_arriving = d.pop("isStillArriving")

        def _parse_expected_until_date(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expected_until_date_type_0 = datetime.date.fromisoformat(data)

                return expected_until_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        expected_until_date = _parse_expected_until_date(d.pop("expectedUntilDate"))

        is_message_held_back = d.pop("isMessageHeldBack")

        cost_alert_firing = cls(
            id=id,
            fired_at=fired_at,
            type_=type_,
            condition=condition,
            currency=currency,
            unit=unit,
            scale=scale,
            threshold=threshold,
            actual_value=actual_value,
            comparison_value=comparison_value,
            affected_connection_ids=affected_connection_ids,
            status=status,
            acknowledged_by_user_id=acknowledged_by_user_id,
            acknowledged_at=acknowledged_at,
            resolved_at=resolved_at,
            group_value=group_value,
            measured_through_date=measured_through_date,
            is_still_arriving=is_still_arriving,
            expected_until_date=expected_until_date,
            is_message_held_back=is_message_held_back,
        )

        return cost_alert_firing
