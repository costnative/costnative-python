from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._values import sent_day, sent_instant, sent_object
from ..models.budget_interval_unit import BudgetIntervalUnit
from ..models.budget_measure import BudgetMeasure
from ..models.budget_status import BudgetStatus
from ..models.cost_basis import CostBasis
from ..models.spend_availability import SpendAvailability

if TYPE_CHECKING:
    from ..models.budget_alert import BudgetAlert
    from ..models.budget_line import BudgetLine
    from ..models.budget_period import BudgetPeriod
    from ..models.budget_version import BudgetVersion
    from ..models.currency_amount import CurrencyAmount
    from ..models.provider_unstated_cost import ProviderUnstatedCost
    from ..models.report_grouping import ReportGrouping


T = TypeVar("T", bound="Budget")


@_attrs_define
class Budget:
    """
    Attributes:
        id (str): The budget's ID.
        workspace_id (str): The workspace the budget is in.
        name (str): The budget's name.
        amount (None | str): The amount of every period. Null when the periods have different amounts.
        currency (str): The currency of the amounts, as an ISO 4217 code such as `EUR`. The amounts of a usage budget
            are quantities in `usageUnit` instead.
        measure (BudgetMeasure | str): What the budget counts: `cost` in `currency`, or `usage`, a quantity in
            `usageUnit`. It applies to every amount, spend and projection of the budget.
        usage_unit (None | str): The unit a usage budget counts, such as `Tokens`. Null for a cost budget.
        start_date (datetime.date): The first day of the first period.
        interval_count (int): How many of `interval_unit` each period lasts, so a quarter is 3 months.
        interval_unit (BudgetIntervalUnit | str): The unit a period's length is counted in: `day`, `week`, `month` or
            `year`.
        periods (list[BudgetPeriod]): The periods that have an amount of their own, in order. When `is_open_ended` is
            `true`, every later period has the last one's amount.
        status (BudgetStatus | str): Where the current period stands: `onTrack`, `atRisk` when the spend is ahead of
            `budgeted_to_date`, `over` once it passes the period's whole amount, `notStarted` before the first period,
            `ended` after the last one, or `unknown` when there is no spend to compare.
        current_period (BudgetPeriod | None): The period that holds today in the workspace's calendar. Null before the
            budget starts and after it has ended.
        segment_id (None | str): The segment whose cost the budget counts. Null when it counts a cost report or the
            whole workspace.
        cost_report_id (None | str): The cost report whose cost the budget counts. Null when it counts a segment or the
            whole workspace.
        current_spend (None | str): The spend so far in the current period. Null when no period holds today, and unless
            `spend_availability` is `computed`.
        budgeted_to_date (None | str): The part of the current period's amount that falls on its days through today.
            Null when the spend is, and when no period holds today.
        projected_spend (None | str): What the current period will have cost by its end if the spend goes on at the pace
            so far. It is not the forecast an alert on `forecast` is held against, which the budget's grid answers. Null
            when the spend is, and when no period holds today.
        used_percent (float | None): The spend so far in percent of the current period's whole amount. Null when the
            spend is, and when no period holds today.
        spend_availability (SpendAvailability | str): Whether the spend is known. Only `computed` comes with a spend,
            while a period holds today. `unavailable` means the budget's cost report or segment is gone or, in the answer to
            a create or a change, that the spend could not be read there, `outsidePlan` that the period is older than the
            cost history of your plan, `noUsage` that a usage budget found nothing in its unit, and `restricted` that the
            token may not read costs (`viewCosts`).
        unconverted (list[CurrencyAmount]): The cost in other billing currencies that no exchange rate converts, by
            currency. No other figure counts it.
        history_start_date (datetime.date | None): The first day the plan lets you read, when the current period began
            before it. The spend counts from that day. Null when the whole period was read.
        alerts (list[BudgetAlert]): The alert thresholds, those on the spend first, then those on the forecast, each
            lowest first.
        created_at (datetime.datetime): When the budget was created.
        updated_at (datetime.datetime | None): When the budget last changed. Null before the first change.
        split_by (None | ReportGrouping): The dimension the budget's lines divide its cost by. Null when it is not
            split.
        is_open_ended (bool): Whether the last period's amount goes on for the periods after it. With `false` the budget
            ends with its last period.
        send_weekly_summary (bool): Whether the notification channels of the budget's alerts and lines get a summary of
            where it stands every Monday.
        message_note (None | str): The note in the message a crossed threshold sends. Null when there is none.
        notify_user_id (None | str): The member the message of a crossed threshold names. Null when it names nobody.
        lines (list[BudgetLine]): The budget's lines, each for one value of `split_by`, sorted by that value. What they
            leave of a period's amount is the budget for everything else.
        versions (list[BudgetVersion]): The saved versions of the budget's amounts, oldest first.
        cost_basis (CostBasis | str | None): Which cost the budget counts: `billed`, `effective`, `list` or
            `contracted`. Null for a budget on a cost report, which counts the report's own choice, and for a usage budget.
        providers_without_cost_basis (list[ProviderUnstatedCost] | None): The providers whose bills state no list or
            contracted cost, each with the effective cost in the current period that `current_spend` leaves out for it.
            Empty when it leaves nothing out, as for `billed` and `effective`. Null when it was not read: in a list of
            budgets, and when the token may not read costs (`viewCosts`).
    """

    id: str
    workspace_id: str
    name: str
    amount: None | str
    currency: str
    measure: BudgetMeasure | str
    usage_unit: None | str
    start_date: datetime.date
    interval_count: int
    interval_unit: BudgetIntervalUnit | str
    periods: list[BudgetPeriod]
    status: BudgetStatus | str
    current_period: BudgetPeriod | None
    segment_id: None | str
    cost_report_id: None | str
    current_spend: None | str
    budgeted_to_date: None | str
    projected_spend: None | str
    used_percent: float | None
    spend_availability: SpendAvailability | str
    unconverted: list[CurrencyAmount]
    history_start_date: datetime.date | None
    alerts: list[BudgetAlert]
    created_at: datetime.datetime
    updated_at: datetime.datetime | None
    split_by: None | ReportGrouping
    is_open_ended: bool
    send_weekly_summary: bool
    message_note: None | str
    notify_user_id: None | str
    lines: list[BudgetLine]
    versions: list[BudgetVersion]
    cost_basis: CostBasis | str | None
    providers_without_cost_basis: list[ProviderUnstatedCost] | None

    etag: str | None = _attrs_field(init=False, default=None, eq=False, repr=False)
    """The version this answer holds, for ``if_match``. ``None`` on one read from a list."""

    def to_dict(self) -> dict[str, Any]:
        from ..models.budget_period import BudgetPeriod
        from ..models.report_grouping import ReportGrouping

        id = self.id

        workspace_id = self.workspace_id

        name = self.name

        amount: None | str
        amount = self.amount

        currency = self.currency

        measure = self.measure

        usage_unit: None | str
        usage_unit = self.usage_unit

        start_date = sent_day("start_date", self.start_date)

        interval_count = self.interval_count

        interval_unit = self.interval_unit

        periods = []
        for periods_item_data in self.periods:
            periods_item = sent_object("periods_item_data", periods_item_data)

            periods.append(periods_item)

        status = self.status

        current_period: dict[str, Any] | None
        if isinstance(self.current_period, (BudgetPeriod, Mapping)):
            current_period = sent_object("current_period", self.current_period)

        else:
            current_period = self.current_period

        segment_id: None | str
        segment_id = self.segment_id

        cost_report_id: None | str
        cost_report_id = self.cost_report_id

        current_spend: None | str
        current_spend = self.current_spend

        budgeted_to_date: None | str
        budgeted_to_date = self.budgeted_to_date

        projected_spend: None | str
        projected_spend = self.projected_spend

        used_percent: float | None
        used_percent = self.used_percent

        spend_availability = self.spend_availability

        unconverted = []
        for unconverted_item_data in self.unconverted:
            unconverted_item = sent_object(
                "unconverted_item_data", unconverted_item_data
            )

            unconverted.append(unconverted_item)

        history_start_date: None | str
        if isinstance(self.history_start_date, datetime.date):
            history_start_date = sent_day("history_start_date", self.history_start_date)

        else:
            history_start_date = self.history_start_date

        alerts = []
        for alerts_item_data in self.alerts:
            alerts_item = sent_object("alerts_item_data", alerts_item_data)

            alerts.append(alerts_item)

        created_at = sent_instant("created_at", self.created_at)

        updated_at: None | str
        if isinstance(self.updated_at, datetime.datetime):
            updated_at = sent_instant("updated_at", self.updated_at)

        else:
            updated_at = self.updated_at

        split_by: dict[str, Any] | None
        if isinstance(self.split_by, (ReportGrouping, Mapping)):
            split_by = sent_object("split_by", self.split_by)

        else:
            split_by = self.split_by

        is_open_ended = self.is_open_ended

        send_weekly_summary = self.send_weekly_summary

        message_note: None | str
        message_note = self.message_note

        notify_user_id: None | str
        notify_user_id = self.notify_user_id

        lines = []
        for lines_item_data in self.lines:
            lines_item = sent_object("lines_item_data", lines_item_data)

            lines.append(lines_item)

        versions = []
        for versions_item_data in self.versions:
            versions_item = sent_object("versions_item_data", versions_item_data)

            versions.append(versions_item)

        cost_basis: None | str
        cost_basis = self.cost_basis

        providers_without_cost_basis: list[dict[str, Any]] | None
        if isinstance(self.providers_without_cost_basis, list):
            providers_without_cost_basis = []
            for (
                providers_without_cost_basis_type_0_item_data
            ) in self.providers_without_cost_basis:
                providers_without_cost_basis_type_0_item = sent_object(
                    "providers_without_cost_basis_type_0_item_data",
                    providers_without_cost_basis_type_0_item_data,
                )

                providers_without_cost_basis.append(
                    providers_without_cost_basis_type_0_item
                )

        else:
            providers_without_cost_basis = self.providers_without_cost_basis

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "workspaceId": workspace_id,
                "name": name,
                "amount": amount,
                "currency": currency,
                "measure": measure,
                "usageUnit": usage_unit,
                "startDate": start_date,
                "intervalCount": interval_count,
                "intervalUnit": interval_unit,
                "periods": periods,
                "status": status,
                "currentPeriod": current_period,
                "segmentId": segment_id,
                "costReportId": cost_report_id,
                "currentSpend": current_spend,
                "budgetedToDate": budgeted_to_date,
                "projectedSpend": projected_spend,
                "usedPercent": used_percent,
                "spendAvailability": spend_availability,
                "unconverted": unconverted,
                "historyStartDate": history_start_date,
                "alerts": alerts,
                "createdAt": created_at,
                "updatedAt": updated_at,
                "splitBy": split_by,
                "isOpenEnded": is_open_ended,
                "sendWeeklySummary": send_weekly_summary,
                "messageNote": message_note,
                "notifyUserId": notify_user_id,
                "lines": lines,
                "versions": versions,
                "costBasis": cost_basis,
                "providersWithoutCostBasis": providers_without_cost_basis,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.budget_alert import BudgetAlert
        from ..models.budget_line import BudgetLine
        from ..models.budget_period import BudgetPeriod
        from ..models.budget_version import BudgetVersion
        from ..models.currency_amount import CurrencyAmount
        from ..models.provider_unstated_cost import ProviderUnstatedCost
        from ..models.report_grouping import ReportGrouping

        d = dict(src_dict)
        id = d.pop("id")

        workspace_id = d.pop("workspaceId")

        name = d.pop("name")

        def _parse_amount(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        amount = _parse_amount(d.pop("amount"))

        currency = d.pop("currency")

        measure = d.pop("measure")

        def _parse_usage_unit(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        usage_unit = _parse_usage_unit(d.pop("usageUnit"))

        start_date = datetime.date.fromisoformat(d.pop("startDate"))

        interval_count = d.pop("intervalCount")

        interval_unit = d.pop("intervalUnit")

        periods = []
        _periods = d.pop("periods")
        for periods_item_data in _periods:
            periods_item = BudgetPeriod.from_dict(periods_item_data)

            periods.append(periods_item)

        status = d.pop("status")

        def _parse_current_period(data: object) -> BudgetPeriod | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                current_period_type_0 = BudgetPeriod.from_dict(data)

                return current_period_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BudgetPeriod | None, data)

        current_period = _parse_current_period(d.pop("currentPeriod"))

        def _parse_segment_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        segment_id = _parse_segment_id(d.pop("segmentId"))

        def _parse_cost_report_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        cost_report_id = _parse_cost_report_id(d.pop("costReportId"))

        def _parse_current_spend(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        current_spend = _parse_current_spend(d.pop("currentSpend"))

        def _parse_budgeted_to_date(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        budgeted_to_date = _parse_budgeted_to_date(d.pop("budgetedToDate"))

        def _parse_projected_spend(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        projected_spend = _parse_projected_spend(d.pop("projectedSpend"))

        def _parse_used_percent(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        used_percent = _parse_used_percent(d.pop("usedPercent"))

        spend_availability = d.pop("spendAvailability")

        unconverted = []
        _unconverted = d.pop("unconverted")
        for unconverted_item_data in _unconverted:
            unconverted_item = CurrencyAmount.from_dict(unconverted_item_data)

            unconverted.append(unconverted_item)

        def _parse_history_start_date(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                history_start_date_type_0 = datetime.date.fromisoformat(data)

                return history_start_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        history_start_date = _parse_history_start_date(d.pop("historyStartDate"))

        alerts = []
        _alerts = d.pop("alerts")
        for alerts_item_data in _alerts:
            alerts_item = BudgetAlert.from_dict(alerts_item_data)

            alerts.append(alerts_item)

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))

        def _parse_updated_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = datetime.datetime.fromisoformat(data)

                return updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        updated_at = _parse_updated_at(d.pop("updatedAt"))

        def _parse_split_by(data: object) -> None | ReportGrouping:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                split_by_type_0 = ReportGrouping.from_dict(data)

                return split_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ReportGrouping, data)

        split_by = _parse_split_by(d.pop("splitBy"))

        is_open_ended = d.pop("isOpenEnded")

        send_weekly_summary = d.pop("sendWeeklySummary")

        def _parse_message_note(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        message_note = _parse_message_note(d.pop("messageNote"))

        def _parse_notify_user_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        notify_user_id = _parse_notify_user_id(d.pop("notifyUserId"))

        lines = []
        _lines = d.pop("lines")
        for lines_item_data in _lines:
            lines_item = BudgetLine.from_dict(lines_item_data)

            lines.append(lines_item)

        versions = []
        _versions = d.pop("versions")
        for versions_item_data in _versions:
            versions_item = BudgetVersion.from_dict(versions_item_data)

            versions.append(versions_item)

        def _parse_cost_basis(data: object) -> CostBasis | str | None:
            if data is None:
                return data
            return cast(CostBasis | str | None, data)

        cost_basis = _parse_cost_basis(d.pop("costBasis"))

        def _parse_providers_without_cost_basis(
            data: object,
        ) -> list[ProviderUnstatedCost] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                providers_without_cost_basis_type_0 = []
                _providers_without_cost_basis_type_0 = data
                for (
                    providers_without_cost_basis_type_0_item_data
                ) in _providers_without_cost_basis_type_0:
                    providers_without_cost_basis_type_0_item = (
                        ProviderUnstatedCost.from_dict(
                            providers_without_cost_basis_type_0_item_data
                        )
                    )

                    providers_without_cost_basis_type_0.append(
                        providers_without_cost_basis_type_0_item
                    )

                return providers_without_cost_basis_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ProviderUnstatedCost] | None, data)

        providers_without_cost_basis = _parse_providers_without_cost_basis(
            d.pop("providersWithoutCostBasis")
        )

        budget = cls(
            id=id,
            workspace_id=workspace_id,
            name=name,
            amount=amount,
            currency=currency,
            measure=measure,
            usage_unit=usage_unit,
            start_date=start_date,
            interval_count=interval_count,
            interval_unit=interval_unit,
            periods=periods,
            status=status,
            current_period=current_period,
            segment_id=segment_id,
            cost_report_id=cost_report_id,
            current_spend=current_spend,
            budgeted_to_date=budgeted_to_date,
            projected_spend=projected_spend,
            used_percent=used_percent,
            spend_availability=spend_availability,
            unconverted=unconverted,
            history_start_date=history_start_date,
            alerts=alerts,
            created_at=created_at,
            updated_at=updated_at,
            split_by=split_by,
            is_open_ended=is_open_ended,
            send_weekly_summary=send_weekly_summary,
            message_note=message_note,
            notify_user_id=notify_user_id,
            lines=lines,
            versions=versions,
            cost_basis=cost_basis,
            providers_without_cost_basis=providers_without_cost_basis,
        )

        return budget
