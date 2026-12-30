from __future__ import annotations

import decimal
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_decimal, sent_object
from ..models.cost_basis import CostBasis
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.budget_alert_request import BudgetAlertRequest
    from ..models.budget_line_request import BudgetLineRequest
    from ..models.budget_period_request import BudgetPeriodRequest
    from ..models.report_grouping_request import ReportGroupingRequest


T = TypeVar("T", bound="UpdateBudgetRequest")


@_attrs_define
class UpdateBudgetRequest:
    """
    Attributes:
        name (str | Unset): The budget's name. Left out, it stays as it is. From 1 to 200 characters, without `<script`.
        amount (decimal.Decimal | str | None | Unset): One amount for every period. Give this or `periods`, or both when
            every period has this amount. Null is taken only when the periods have different amounts, and changes nothing.
            Left out, the amounts stay as they are. More than 0, below 10^16 and with at most two decimals.
        periods (list[BudgetPeriodRequest] | Unset): An amount for each period, in place of the current ones, in order
            from the first and without a gap. The start date and the length of a period cannot change. Left out, they stay
            as they are. At most 1000, and none may start after 2100-12-31.
        segment_id (None | str | Unset): The segment whose cost the budget counts from now on, in place of what it
            counts now. Null makes a budget on a segment count all of the workspace's cost. Left out, that stays as it is.
            Refused beside a `cost_report_id`.
        cost_report_id (None | str | Unset): The cost report whose cost the budget counts from now on, in place of what
            it counts now. A cost report can have one cost budget and one usage budget. Null makes a budget on a cost report
            count all of the workspace's cost, which a usage budget refuses. Left out, that stays as it is.
        usage_unit (None | str | Unset): The unit a usage budget counts from now on. The amounts stay as they are. Left
            out, it stays as it is. Refused for a cost budget, whose null is taken. From 1 to 64 characters.
        cost_basis (CostBasis | str | None | Unset): Which cost the budget counts from now on: `billed`, `effective`,
            `list` or `contracted`. Left out, it stays as it is. Refused for a budget on a cost report and for a usage
            budget, whose null is taken.
        alerts (list[BudgetAlertRequest] | Unset): The alert thresholds, in place of the current ones. One that stays
            keeps its channels unless it names others, and alerts again in this period only when the change puts the spend
            back under it. Left out, they stay as they are.
        split_by (None | ReportGroupingRequest | Unset): The dimension the budget's lines divide its cost by. Another
            dimension than the current one removes the lines unless `lines` gives new ones. Null removes the split and every
            line. It is replaced whole, since its fields depend on each other, so send all of it. Left out, it stays as it
            is.
        lines (list[BudgetLineRequest] | Unset): The budget's lines, in place of the current ones. A line with the same
            value alerts again in this period only when the change puts its spend back under a threshold. An empty list
            removes them all and keeps the split. Left out, they stay as they are. At most 50, and at most 6000 amounts in
            all, which is the number of lines times the number of periods.
        is_open_ended (bool | Unset): Whether the last period's amount goes on for the periods after it. With `false`
            the budget ends with its last period. Left out, it stays as it is.
        send_weekly_summary (bool | Unset): Whether the notification channels of the budget's alerts and lines get a
            summary of where it stands every Monday from 08:00 in the workspace's time zone. Left out, it stays as it is.
        message_note (None | str | Unset): A note for the message a crossed threshold sends, on one line. Spaces around
            it are removed. Null removes it. Left out, it stays as it is. At most 300 characters.
        notify_user_id (None | str | Unset): The member the message of a crossed threshold names, and mentions in Slack
            when they linked their account. They have to be able to see the workspace. Null names nobody. Left out, it stays
            as it is.
    """

    name: str | Unset = UNSET
    amount: decimal.Decimal | str | None | Unset = UNSET
    periods: list[BudgetPeriodRequest] | Unset = UNSET
    segment_id: None | str | Unset = UNSET
    cost_report_id: None | str | Unset = UNSET
    usage_unit: None | str | Unset = UNSET
    cost_basis: CostBasis | str | None | Unset = UNSET
    alerts: list[BudgetAlertRequest] | Unset = UNSET
    split_by: None | ReportGroupingRequest | Unset = UNSET
    lines: list[BudgetLineRequest] | Unset = UNSET
    is_open_ended: bool | Unset = UNSET
    send_weekly_summary: bool | Unset = UNSET
    message_note: None | str | Unset = UNSET
    notify_user_id: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.report_grouping_request import ReportGroupingRequest

        name = self.name

        amount: None | str | Unset
        if isinstance(self.amount, Unset):
            amount = UNSET
        elif isinstance(self.amount, (decimal.Decimal, float, int)):
            amount = sent_decimal("amount", self.amount)

        else:
            amount = self.amount

        periods: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.periods, Unset):
            periods = []
            for periods_item_data in self.periods:
                periods_item = sent_object("periods_item_data", periods_item_data)

                periods.append(periods_item)

        segment_id: None | str | Unset
        if isinstance(self.segment_id, Unset):
            segment_id = UNSET
        else:
            segment_id = self.segment_id

        cost_report_id: None | str | Unset
        if isinstance(self.cost_report_id, Unset):
            cost_report_id = UNSET
        else:
            cost_report_id = self.cost_report_id

        usage_unit: None | str | Unset
        if isinstance(self.usage_unit, Unset):
            usage_unit = UNSET
        else:
            usage_unit = self.usage_unit

        cost_basis: None | str | Unset
        if isinstance(self.cost_basis, Unset):
            cost_basis = UNSET
        else:
            cost_basis = self.cost_basis

        alerts: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.alerts, Unset):
            alerts = []
            for alerts_item_data in self.alerts:
                alerts_item = sent_object("alerts_item_data", alerts_item_data)

                alerts.append(alerts_item)

        split_by: dict[str, Any] | None | Unset
        if isinstance(self.split_by, Unset):
            split_by = UNSET
        elif isinstance(self.split_by, (ReportGroupingRequest, Mapping)):
            split_by = sent_object("split_by", self.split_by)

        else:
            split_by = self.split_by

        lines: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.lines, Unset):
            lines = []
            for lines_item_data in self.lines:
                lines_item = sent_object("lines_item_data", lines_item_data)

                lines.append(lines_item)

        is_open_ended = self.is_open_ended

        send_weekly_summary = self.send_weekly_summary

        message_note: None | str | Unset
        if isinstance(self.message_note, Unset):
            message_note = UNSET
        else:
            message_note = self.message_note

        notify_user_id: None | str | Unset
        if isinstance(self.notify_user_id, Unset):
            notify_user_id = UNSET
        else:
            notify_user_id = self.notify_user_id

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if amount is not UNSET:
            field_dict["amount"] = amount
        if periods is not UNSET:
            field_dict["periods"] = periods
        if segment_id is not UNSET:
            field_dict["segmentId"] = segment_id
        if cost_report_id is not UNSET:
            field_dict["costReportId"] = cost_report_id
        if usage_unit is not UNSET:
            field_dict["usageUnit"] = usage_unit
        if cost_basis is not UNSET:
            field_dict["costBasis"] = cost_basis
        if alerts is not UNSET:
            field_dict["alerts"] = alerts
        if split_by is not UNSET:
            field_dict["splitBy"] = split_by
        if lines is not UNSET:
            field_dict["lines"] = lines
        if is_open_ended is not UNSET:
            field_dict["isOpenEnded"] = is_open_ended
        if send_weekly_summary is not UNSET:
            field_dict["sendWeeklySummary"] = send_weekly_summary
        if message_note is not UNSET:
            field_dict["messageNote"] = message_note
        if notify_user_id is not UNSET:
            field_dict["notifyUserId"] = notify_user_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.budget_alert_request import BudgetAlertRequest
        from ..models.budget_line_request import BudgetLineRequest
        from ..models.budget_period_request import BudgetPeriodRequest
        from ..models.report_grouping_request import ReportGroupingRequest

        d = dict(src_dict)
        name = d.pop("name", UNSET)

        def _parse_amount(data: object) -> decimal.Decimal | str | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(decimal.Decimal | str | None | Unset, data)

        amount = _parse_amount(d.pop("amount", UNSET))

        _periods = d.pop("periods", UNSET)
        periods: list[BudgetPeriodRequest] | Unset = UNSET
        if _periods is not UNSET:
            periods = []
            for periods_item_data in _periods:
                periods_item = BudgetPeriodRequest.from_dict(periods_item_data)

                periods.append(periods_item)

        def _parse_segment_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        segment_id = _parse_segment_id(d.pop("segmentId", UNSET))

        def _parse_cost_report_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cost_report_id = _parse_cost_report_id(d.pop("costReportId", UNSET))

        def _parse_usage_unit(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        usage_unit = _parse_usage_unit(d.pop("usageUnit", UNSET))

        def _parse_cost_basis(data: object) -> CostBasis | str | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(CostBasis | str | None | Unset, data)

        cost_basis = _parse_cost_basis(d.pop("costBasis", UNSET))

        _alerts = d.pop("alerts", UNSET)
        alerts: list[BudgetAlertRequest] | Unset = UNSET
        if _alerts is not UNSET:
            alerts = []
            for alerts_item_data in _alerts:
                alerts_item = BudgetAlertRequest.from_dict(alerts_item_data)

                alerts.append(alerts_item)

        def _parse_split_by(data: object) -> None | ReportGroupingRequest | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                split_by_type_0 = ReportGroupingRequest.from_dict(data)

                return split_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ReportGroupingRequest | Unset, data)

        split_by = _parse_split_by(d.pop("splitBy", UNSET))

        _lines = d.pop("lines", UNSET)
        lines: list[BudgetLineRequest] | Unset = UNSET
        if _lines is not UNSET:
            lines = []
            for lines_item_data in _lines:
                lines_item = BudgetLineRequest.from_dict(lines_item_data)

                lines.append(lines_item)

        is_open_ended = d.pop("isOpenEnded", UNSET)

        send_weekly_summary = d.pop("sendWeeklySummary", UNSET)

        def _parse_message_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        message_note = _parse_message_note(d.pop("messageNote", UNSET))

        def _parse_notify_user_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notify_user_id = _parse_notify_user_id(d.pop("notifyUserId", UNSET))

        update_budget_request = cls(
            name=name,
            amount=amount,
            periods=periods,
            segment_id=segment_id,
            cost_report_id=cost_report_id,
            usage_unit=usage_unit,
            cost_basis=cost_basis,
            alerts=alerts,
            split_by=split_by,
            lines=lines,
            is_open_ended=is_open_ended,
            send_weekly_summary=send_weekly_summary,
            message_note=message_note,
            notify_user_id=notify_user_id,
        )

        return update_budget_request
