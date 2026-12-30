from __future__ import annotations

import datetime
import decimal
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_day, sent_decimal, sent_object
from ..models.budget_interval_unit import BudgetIntervalUnit
from ..models.budget_measure import BudgetMeasure
from ..models.cost_basis import CostBasis
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.budget_alert_request import BudgetAlertRequest
    from ..models.budget_line_request import BudgetLineRequest
    from ..models.budget_period_request import BudgetPeriodRequest
    from ..models.report_grouping_request import ReportGroupingRequest


T = TypeVar("T", bound="CreateBudgetRequest")


@_attrs_define
class CreateBudgetRequest:
    """
    Attributes:
        workspace_id (str): The workspace to create the budget in.
        name (str): The budget's name. From 1 to 200 characters, and it cannot contain `<script`.
        currency (None | str | Unset): The currency of the amounts, as an ISO 4217 code such as `USD`. A usage budget's
            amounts are quantities, which no currency applies to. Left out, it is the currency the workspace shows its cost
            in. Cost that no exchange rate converts to it does not count, and the budget's `unconverted` names that cost.
        measure (BudgetMeasure | str | Unset): What the amounts count: `cost` in `currency`, or `usage`, a quantity of
            `usageUnit` in the cost report `cost_report_id` names. It cannot change later. Left out, it is `cost`. Default:
            'cost'.
        usage_unit (None | str | Unset): The unit a usage budget counts, spelled as on the provider's bill, such as
            `Tokens` or `GPU-Hours`. Usage in any other unit does not count. Required for `usage`, refused for `cost`. At
            most 64 characters.
        cost_basis (CostBasis | str | None | Unset): Which cost the budget counts: `billed`, `effective`, `list` or
            `contracted`. Left out, it is `effective`. Refused for a budget on a cost report, which counts the report's own
            choice, and for a usage budget.
        start_date (datetime.date | None | Unset): The first day of the first period, on or before 2100-12-31. A day so
            far back that the budget would pass 1000 periods by today is refused. Left out, it is today in the workspace's
            calendar, so a monthly budget made on the 27th runs from the 27th to the 26th. For calendar months, give the
            first of a month.
        interval_count (int | Unset): How many of `interval_unit` each period lasts, so a quarter is 3 months. Left out,
            it is `1`. From 1 to 366. Default: 1.
        interval_unit (BudgetIntervalUnit | str | Unset): The unit a period's length is counted in: `day`, `week`,
            `month` or `year`. Left out, it is `month`. Default: 'month'.
        amount (decimal.Decimal | str | None | Unset): One amount for every period, from the first through the one after
            today's. Give this or `periods`, or both when every period has this amount. More than 0, below 10^16 and with at
            most two decimals.
        periods (list[BudgetPeriodRequest] | None | Unset): An amount for each period, in order from the first and
            without a gap. Give this or `amount`, or both when every period has that amount. At most 1000, and none may
            start after 2100-12-31.
        alerts (list[BudgetAlertRequest] | None | Unset): The alert thresholds. A percent can stand once for the spend
            and once for the forecast. Left out, the budget alerts at 50, 80 and 100 percent of the amount spent. An empty
            list is refused.
        segment_id (None | str | Unset): The segment whose cost the budget counts. Left out, and without a
            `cost_report_id`, it counts all of the workspace's cost.
        cost_report_id (None | str | Unset): The cost report whose cost the budget counts, with the report's filter and
            settings. Give this or `segment_id`, not both. A cost report can have one cost budget and one usage budget.
            Required for a usage budget.
        split_by (None | ReportGroupingRequest | Unset): The dimension the budget's lines divide its cost by. Required
            with `lines`, and refused for a usage budget.
        lines (list[BudgetLineRequest] | None | Unset): The budget's lines, each for one value of `split_by`. Together
            they cannot be more than a period's amount, and what they leave is the budget for everything else. At most 50,
            and at most 6000 amounts in all, which is the number of lines times the number of periods.
        is_open_ended (bool | Unset): Whether the last period's amount goes on for the periods after it. With `false`
            the budget ends with its last period. Left out, it is `true`. Default: True.
        send_weekly_summary (bool | Unset): Whether the notification channels of the budget's alerts and lines get a
            summary of where it stands every Monday from 08:00 in the workspace's time zone. A channel gets one message for
            all its budgets. Left out, it is `false`. Default: False.
        message_note (None | str | Unset): A note for the message a crossed threshold sends, on one line. Spaces around
            it are removed. Everyone who reads the channel sees it. Left out, there is none. At most 300 characters.
        notify_user_id (None | str | Unset): The member the message of a crossed threshold names, and mentions in Slack
            when they linked their account. They have to be able to see the workspace. Left out, it names nobody.
    """

    workspace_id: str
    name: str
    currency: None | str | Unset = UNSET
    measure: BudgetMeasure | str | Unset = "cost"
    usage_unit: None | str | Unset = UNSET
    cost_basis: CostBasis | str | None | Unset = UNSET
    start_date: datetime.date | None | Unset = UNSET
    interval_count: int | Unset = 1
    interval_unit: BudgetIntervalUnit | str | Unset = "month"
    amount: decimal.Decimal | str | None | Unset = UNSET
    periods: list[BudgetPeriodRequest] | None | Unset = UNSET
    alerts: list[BudgetAlertRequest] | None | Unset = UNSET
    segment_id: None | str | Unset = UNSET
    cost_report_id: None | str | Unset = UNSET
    split_by: None | ReportGroupingRequest | Unset = UNSET
    lines: list[BudgetLineRequest] | None | Unset = UNSET
    is_open_ended: bool | Unset = True
    send_weekly_summary: bool | Unset = False
    message_note: None | str | Unset = UNSET
    notify_user_id: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.report_grouping_request import ReportGroupingRequest

        workspace_id = self.workspace_id

        name = self.name

        currency: None | str | Unset
        if isinstance(self.currency, Unset):
            currency = UNSET
        else:
            currency = self.currency

        measure = self.measure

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

        start_date: None | str | Unset
        if isinstance(self.start_date, Unset):
            start_date = UNSET
        elif isinstance(self.start_date, datetime.date):
            start_date = sent_day("start_date", self.start_date)

        else:
            start_date = self.start_date

        interval_count = self.interval_count

        interval_unit = self.interval_unit

        amount: None | str | Unset
        if isinstance(self.amount, Unset):
            amount = UNSET
        elif isinstance(self.amount, (decimal.Decimal, float, int)):
            amount = sent_decimal("amount", self.amount)

        else:
            amount = self.amount

        periods: list[dict[str, Any]] | None | Unset
        if isinstance(self.periods, Unset):
            periods = UNSET
        elif isinstance(self.periods, list):
            periods = []
            for periods_type_0_item_data in self.periods:
                periods_type_0_item = sent_object(
                    "periods_type_0_item_data", periods_type_0_item_data
                )

                periods.append(periods_type_0_item)

        else:
            periods = self.periods

        alerts: list[dict[str, Any]] | None | Unset
        if isinstance(self.alerts, Unset):
            alerts = UNSET
        elif isinstance(self.alerts, list):
            alerts = []
            for alerts_type_0_item_data in self.alerts:
                alerts_type_0_item = sent_object(
                    "alerts_type_0_item_data", alerts_type_0_item_data
                )

                alerts.append(alerts_type_0_item)

        else:
            alerts = self.alerts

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

        split_by: dict[str, Any] | None | Unset
        if isinstance(self.split_by, Unset):
            split_by = UNSET
        elif isinstance(self.split_by, (ReportGroupingRequest, Mapping)):
            split_by = sent_object("split_by", self.split_by)

        else:
            split_by = self.split_by

        lines: list[dict[str, Any]] | None | Unset
        if isinstance(self.lines, Unset):
            lines = UNSET
        elif isinstance(self.lines, list):
            lines = []
            for lines_type_0_item_data in self.lines:
                lines_type_0_item = sent_object(
                    "lines_type_0_item_data", lines_type_0_item_data
                )

                lines.append(lines_type_0_item)

        else:
            lines = self.lines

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

        field_dict.update(
            {
                "workspaceId": workspace_id,
                "name": name,
            }
        )
        if currency is not UNSET:
            field_dict["currency"] = currency
        if measure is not UNSET:
            field_dict["measure"] = measure
        if usage_unit is not UNSET:
            field_dict["usageUnit"] = usage_unit
        if cost_basis is not UNSET:
            field_dict["costBasis"] = cost_basis
        if start_date is not UNSET:
            field_dict["startDate"] = start_date
        if interval_count is not UNSET:
            field_dict["intervalCount"] = interval_count
        if interval_unit is not UNSET:
            field_dict["intervalUnit"] = interval_unit
        if amount is not UNSET:
            field_dict["amount"] = amount
        if periods is not UNSET:
            field_dict["periods"] = periods
        if alerts is not UNSET:
            field_dict["alerts"] = alerts
        if segment_id is not UNSET:
            field_dict["segmentId"] = segment_id
        if cost_report_id is not UNSET:
            field_dict["costReportId"] = cost_report_id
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
        workspace_id = d.pop("workspaceId")

        name = d.pop("name")

        def _parse_currency(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        currency = _parse_currency(d.pop("currency", UNSET))

        measure = d.pop("measure", UNSET)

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

        def _parse_start_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                start_date_type_0 = datetime.date.fromisoformat(data)

                return start_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        start_date = _parse_start_date(d.pop("startDate", UNSET))

        interval_count = d.pop("intervalCount", UNSET)

        interval_unit = d.pop("intervalUnit", UNSET)

        def _parse_amount(data: object) -> decimal.Decimal | str | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(decimal.Decimal | str | None | Unset, data)

        amount = _parse_amount(d.pop("amount", UNSET))

        def _parse_periods(data: object) -> list[BudgetPeriodRequest] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                periods_type_0 = []
                _periods_type_0 = data
                for periods_type_0_item_data in _periods_type_0:
                    periods_type_0_item = BudgetPeriodRequest.from_dict(
                        periods_type_0_item_data
                    )

                    periods_type_0.append(periods_type_0_item)

                return periods_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[BudgetPeriodRequest] | None | Unset, data)

        periods = _parse_periods(d.pop("periods", UNSET))

        def _parse_alerts(data: object) -> list[BudgetAlertRequest] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                alerts_type_0 = []
                _alerts_type_0 = data
                for alerts_type_0_item_data in _alerts_type_0:
                    alerts_type_0_item = BudgetAlertRequest.from_dict(
                        alerts_type_0_item_data
                    )

                    alerts_type_0.append(alerts_type_0_item)

                return alerts_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[BudgetAlertRequest] | None | Unset, data)

        alerts = _parse_alerts(d.pop("alerts", UNSET))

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

        def _parse_lines(data: object) -> list[BudgetLineRequest] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                lines_type_0 = []
                _lines_type_0 = data
                for lines_type_0_item_data in _lines_type_0:
                    lines_type_0_item = BudgetLineRequest.from_dict(
                        lines_type_0_item_data
                    )

                    lines_type_0.append(lines_type_0_item)

                return lines_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[BudgetLineRequest] | None | Unset, data)

        lines = _parse_lines(d.pop("lines", UNSET))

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

        create_budget_request = cls(
            workspace_id=workspace_id,
            name=name,
            currency=currency,
            measure=measure,
            usage_unit=usage_unit,
            cost_basis=cost_basis,
            start_date=start_date,
            interval_count=interval_count,
            interval_unit=interval_unit,
            amount=amount,
            periods=periods,
            alerts=alerts,
            segment_id=segment_id,
            cost_report_id=cost_report_id,
            split_by=split_by,
            lines=lines,
            is_open_ended=is_open_ended,
            send_weekly_summary=send_weekly_summary,
            message_note=message_note,
            notify_user_id=notify_user_id,
        )

        return create_budget_request
