from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_day, sent_object
from ..models.commitment_discount_placement import CommitmentDiscountPlacement
from ..models.cost_basis import CostBasis
from ..models.cost_measure import CostMeasure
from ..models.date_range import DateRange
from ..models.granularity import Granularity
from ..models.idle_capacity_spread import IdleCapacitySpread
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.billed_through_connection import BilledThroughConnection
    from ..models.currency_conversion_summary import CurrencyConversionSummary
    from ..models.provider_unstated_cost import ProviderUnstatedCost
    from ..models.report_grouping import ReportGrouping


T = TypeVar("T", bound="CostDataMeta")


@_attrs_define
class CostDataMeta:
    """
    Attributes:
        workspace_id (None | str): The workspace the read names, itself or by a workspace token. Null when it covers
            every workspace the token reads.
        cost_basis (CostBasis | str): Which cost `cost` and `total_cost` count: `billed`, `effective`, `list` or
            `contracted`. Unless the request names one, it is the workspace's report default, and effective cost without a
            workspace.
        include_credits (bool): Whether credits count toward the figures.
        include_refunds (bool): Whether refunds and corrections count toward the figures.
        include_tax (bool): Whether tax counts toward the figures.
        providers_without_cost_basis (list[ProviderUnstatedCost]): The providers whose bills state no `list` or
            `contracted` cost, each with the effective cost that every other figure leaves out. Empty when the read counts
            billed or effective cost.
        start_date (datetime.date): The first day of the window.
        end_date (datetime.date): The last day of the window, itself included.
        date_range (DateRange | str | None): The window as a named range, such as `last30Days`. Null when the request
            sent dates.
        time_zone (str): The IANA time zone whose day a named range ends on, such as `Europe/Berlin`: the workspace's,
            or `UTC` when the read names no workspace.
        granularity (Granularity | str): How the cost is split over time, such as `day` or `month`.
        group_by (list[ReportGrouping]): The dimensions the cost is split by, in the order they were asked for. Empty
            for an ungrouped read.
        measure (CostMeasure | str): What is measured: `cost`, `usage`, `normalizedUsage` or `count`. For anything but
            `cost`, each row's `quantity` holds it.
        count_of (None | ReportGrouping): The dimension whose distinct values a `count` counts. Null when it counts
            resources, and for any other measure.
        total_row_count (int): How many rows the read has, over all its pages.
        total_cost (None | str): The cost over the window on `cost_basis`, in `currency`. It never counts an estimate.
            Null when the window holds more than one currency and the workspace converts none.
        currency (None | str): The currency of the total and the rows, as an ISO 4217 code. A row of cost no exchange
            rate converts keeps its billing currency. Null when the window holds more than one currency and the workspace
            converts none.
        currency_conversion (CurrencyConversionSummary): How the amounts were converted, and the cost no exchange rate
            converts.
        commitment_discount_placement (CommitmentDiscountPlacement | str): Where effective cost counts commitment
            discounts: `asApplied` on the usage the provider applied each one to, or `spread` across each day's eligible AWS
            usage. Billed cost is always as applied.
        has_cost_adjustments (bool): Whether effective cost counts a cost adjustment of the organization, which it does
            when one covers a connection and a day of the read. Billed, list and contracted cost never count one.
        idle_capacity_spread (IdleCapacitySpread | str): How the figures show a Kubernetes cluster's idle capacity:
            `off` as a line of its own, `byCluster` and `byNode` shared each day among what ran on the cluster or the node,
            in proportion to its cost. A cluster's total stays the same. By the hour it is always `off`.
        history_start_date (datetime.date | None): The first day the plan lets you read, when the window began before
            it. Null when the whole window was read.
        connections_without_hours (list[str]): The connections with no hourly cost in a window read by the hour. Their
            cost is missing from every hour, not zero. Empty for every other bin.
        data_through_date (datetime.date | None): The latest day every connection billed by the day has delivered cost
            for. A later day may still change. Null until one has delivered.
        settled_through_date (datetime.date): The last day whose cost has settled. A later day still misses part of its
            cost, so less on it is no drop in spend.
        connections_billed_by_month (list[BilledThroughConnection]): The connections billed by the month, each with the
            last day it is billed through. A later day holds no cost of theirs yet, which is no drop in spend.
        has_sample_data (bool): Whether some or all of the cost is the made-up sample data a new organization starts
            with.
        data_version (str): A mark of the data this page was read from, the same on every page until the data changes,
            and with estimates until midnight UTC. Sent back as `data_version`, it has a later page refused with 409 rather
            than read from changed data.
        total_estimated_cost (None | str | Unset): The estimates for the days connections billed by the month have not
            billed yet, on top of `total_cost`. Left out unless asked for with `includeEstimates=true`, and when
            `total_cost` is null.
    """

    workspace_id: None | str
    cost_basis: CostBasis | str
    include_credits: bool
    include_refunds: bool
    include_tax: bool
    providers_without_cost_basis: list[ProviderUnstatedCost]
    start_date: datetime.date
    end_date: datetime.date
    date_range: DateRange | str | None
    time_zone: str
    granularity: Granularity | str
    group_by: list[ReportGrouping]
    measure: CostMeasure | str
    count_of: None | ReportGrouping
    total_row_count: int
    total_cost: None | str
    currency: None | str
    currency_conversion: CurrencyConversionSummary
    commitment_discount_placement: CommitmentDiscountPlacement | str
    has_cost_adjustments: bool
    idle_capacity_spread: IdleCapacitySpread | str
    history_start_date: datetime.date | None
    connections_without_hours: list[str]
    data_through_date: datetime.date | None
    settled_through_date: datetime.date
    connections_billed_by_month: list[BilledThroughConnection]
    has_sample_data: bool
    data_version: str
    total_estimated_cost: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.report_grouping import ReportGrouping

        workspace_id: None | str
        workspace_id = self.workspace_id

        cost_basis = self.cost_basis

        include_credits = self.include_credits

        include_refunds = self.include_refunds

        include_tax = self.include_tax

        providers_without_cost_basis = []
        for providers_without_cost_basis_item_data in self.providers_without_cost_basis:
            providers_without_cost_basis_item = sent_object(
                "providers_without_cost_basis_item_data",
                providers_without_cost_basis_item_data,
            )

            providers_without_cost_basis.append(providers_without_cost_basis_item)

        start_date = sent_day("start_date", self.start_date)

        end_date = sent_day("end_date", self.end_date)

        date_range: None | str
        date_range = self.date_range

        time_zone = self.time_zone

        granularity = self.granularity

        group_by = []
        for group_by_item_data in self.group_by:
            group_by_item = sent_object("group_by_item_data", group_by_item_data)

            group_by.append(group_by_item)

        measure = self.measure

        count_of: dict[str, Any] | None
        if isinstance(self.count_of, (ReportGrouping, Mapping)):
            count_of = sent_object("count_of", self.count_of)

        else:
            count_of = self.count_of

        total_row_count = self.total_row_count

        total_cost: None | str
        total_cost = self.total_cost

        currency: None | str
        currency = self.currency

        currency_conversion = sent_object(
            "currency_conversion", self.currency_conversion
        )

        commitment_discount_placement = self.commitment_discount_placement

        has_cost_adjustments = self.has_cost_adjustments

        idle_capacity_spread = self.idle_capacity_spread

        history_start_date: None | str
        if isinstance(self.history_start_date, datetime.date):
            history_start_date = sent_day("history_start_date", self.history_start_date)

        else:
            history_start_date = self.history_start_date

        connections_without_hours = self.connections_without_hours

        data_through_date: None | str
        if isinstance(self.data_through_date, datetime.date):
            data_through_date = sent_day("data_through_date", self.data_through_date)

        else:
            data_through_date = self.data_through_date

        settled_through_date = sent_day(
            "settled_through_date", self.settled_through_date
        )

        connections_billed_by_month = []
        for connections_billed_by_month_item_data in self.connections_billed_by_month:
            connections_billed_by_month_item = sent_object(
                "connections_billed_by_month_item_data",
                connections_billed_by_month_item_data,
            )

            connections_billed_by_month.append(connections_billed_by_month_item)

        has_sample_data = self.has_sample_data

        data_version = self.data_version

        total_estimated_cost: None | str | Unset
        if isinstance(self.total_estimated_cost, Unset):
            total_estimated_cost = UNSET
        else:
            total_estimated_cost = self.total_estimated_cost

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "workspaceId": workspace_id,
                "costBasis": cost_basis,
                "includeCredits": include_credits,
                "includeRefunds": include_refunds,
                "includeTax": include_tax,
                "providersWithoutCostBasis": providers_without_cost_basis,
                "startDate": start_date,
                "endDate": end_date,
                "dateRange": date_range,
                "timeZone": time_zone,
                "granularity": granularity,
                "groupBy": group_by,
                "measure": measure,
                "countOf": count_of,
                "totalRowCount": total_row_count,
                "totalCost": total_cost,
                "currency": currency,
                "currencyConversion": currency_conversion,
                "commitmentDiscountPlacement": commitment_discount_placement,
                "hasCostAdjustments": has_cost_adjustments,
                "idleCapacitySpread": idle_capacity_spread,
                "historyStartDate": history_start_date,
                "connectionsWithoutHours": connections_without_hours,
                "dataThroughDate": data_through_date,
                "settledThroughDate": settled_through_date,
                "connectionsBilledByMonth": connections_billed_by_month,
                "hasSampleData": has_sample_data,
                "dataVersion": data_version,
            }
        )
        if total_estimated_cost is not UNSET:
            field_dict["totalEstimatedCost"] = total_estimated_cost

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.billed_through_connection import BilledThroughConnection
        from ..models.currency_conversion_summary import CurrencyConversionSummary
        from ..models.provider_unstated_cost import ProviderUnstatedCost
        from ..models.report_grouping import ReportGrouping

        d = dict(src_dict)

        def _parse_workspace_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        workspace_id = _parse_workspace_id(d.pop("workspaceId"))

        cost_basis = d.pop("costBasis")

        include_credits = d.pop("includeCredits")

        include_refunds = d.pop("includeRefunds")

        include_tax = d.pop("includeTax")

        providers_without_cost_basis = []
        _providers_without_cost_basis = d.pop("providersWithoutCostBasis")
        for providers_without_cost_basis_item_data in _providers_without_cost_basis:
            providers_without_cost_basis_item = ProviderUnstatedCost.from_dict(
                providers_without_cost_basis_item_data
            )

            providers_without_cost_basis.append(providers_without_cost_basis_item)

        start_date = datetime.date.fromisoformat(d.pop("startDate"))

        end_date = datetime.date.fromisoformat(d.pop("endDate"))

        def _parse_date_range(data: object) -> DateRange | str | None:
            if data is None:
                return data
            return cast(DateRange | str | None, data)

        date_range = _parse_date_range(d.pop("dateRange"))

        time_zone = d.pop("timeZone")

        granularity = d.pop("granularity")

        group_by = []
        _group_by = d.pop("groupBy")
        for group_by_item_data in _group_by:
            group_by_item = ReportGrouping.from_dict(group_by_item_data)

            group_by.append(group_by_item)

        measure = d.pop("measure")

        def _parse_count_of(data: object) -> None | ReportGrouping:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                count_of_type_0 = ReportGrouping.from_dict(data)

                return count_of_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ReportGrouping, data)

        count_of = _parse_count_of(d.pop("countOf"))

        total_row_count = d.pop("totalRowCount")

        def _parse_total_cost(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        total_cost = _parse_total_cost(d.pop("totalCost"))

        def _parse_currency(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        currency = _parse_currency(d.pop("currency"))

        currency_conversion = CurrencyConversionSummary.from_dict(
            d.pop("currencyConversion")
        )

        commitment_discount_placement = d.pop("commitmentDiscountPlacement")

        has_cost_adjustments = d.pop("hasCostAdjustments")

        idle_capacity_spread = d.pop("idleCapacitySpread")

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

        connections_without_hours = cast(list[str], d.pop("connectionsWithoutHours"))

        def _parse_data_through_date(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                data_through_date_type_0 = datetime.date.fromisoformat(data)

                return data_through_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        data_through_date = _parse_data_through_date(d.pop("dataThroughDate"))

        settled_through_date = datetime.date.fromisoformat(d.pop("settledThroughDate"))

        connections_billed_by_month = []
        _connections_billed_by_month = d.pop("connectionsBilledByMonth")
        for connections_billed_by_month_item_data in _connections_billed_by_month:
            connections_billed_by_month_item = BilledThroughConnection.from_dict(
                connections_billed_by_month_item_data
            )

            connections_billed_by_month.append(connections_billed_by_month_item)

        has_sample_data = d.pop("hasSampleData")

        data_version = d.pop("dataVersion")

        def _parse_total_estimated_cost(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        total_estimated_cost = _parse_total_estimated_cost(
            d.pop("totalEstimatedCost", UNSET)
        )

        cost_data_meta = cls(
            workspace_id=workspace_id,
            cost_basis=cost_basis,
            include_credits=include_credits,
            include_refunds=include_refunds,
            include_tax=include_tax,
            providers_without_cost_basis=providers_without_cost_basis,
            start_date=start_date,
            end_date=end_date,
            date_range=date_range,
            time_zone=time_zone,
            granularity=granularity,
            group_by=group_by,
            measure=measure,
            count_of=count_of,
            total_row_count=total_row_count,
            total_cost=total_cost,
            currency=currency,
            currency_conversion=currency_conversion,
            commitment_discount_placement=commitment_discount_placement,
            has_cost_adjustments=has_cost_adjustments,
            idle_capacity_spread=idle_capacity_spread,
            history_start_date=history_start_date,
            connections_without_hours=connections_without_hours,
            data_through_date=data_through_date,
            settled_through_date=settled_through_date,
            connections_billed_by_month=connections_billed_by_month,
            has_sample_data=has_sample_data,
            data_version=data_version,
            total_estimated_cost=total_estimated_cost,
        )

        return cost_data_meta
