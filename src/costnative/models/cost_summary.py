from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_day, sent_object
from ..models.commitment_discount_placement import CommitmentDiscountPlacement
from ..models.cost_basis import CostBasis
from ..models.date_range import DateRange
from ..models.idle_capacity_spread import IdleCapacitySpread
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.billed_through_connection import BilledThroughConnection
    from ..models.connection_cost import ConnectionCost
    from ..models.currency_conversion_summary import CurrencyConversionSummary
    from ..models.provider_unstated_cost import ProviderUnstatedCost
    from ..models.service_cost import ServiceCost


T = TypeVar("T", bound="CostSummary")


@_attrs_define
class CostSummary:
    """
    Attributes:
        workspace_id (None | str): The workspace the read names, itself or by a workspace token. Null when it covers
            every workspace the token reads.
        start_date (datetime.date): The first day of the window.
        end_date (datetime.date): The last day of the window, itself included.
        date_range (DateRange | str | None): The window as a named range, such as `last30Days`. Null when the request
            sent dates.
        time_zone (str): The IANA time zone whose day a named range ends on, such as `Europe/Berlin`: the workspace's,
            or `UTC` when the read names no workspace.
        total_cost (None | str): The cost over the window on `cost_basis`, in `currency`. It never counts an estimate.
            Null when the window holds more than one currency and the workspace converts none.
        total_list_cost (None | str): The list cost over the window, in `currency`. Null when `total_cost` is.
        total_effective_cost (None | str): The effective cost over the window, in `currency`. Null when `total_cost` is.
        currency (None | str): The currency of the amounts, as an ISO 4217 code. Null when the window holds more than
            one currency and the workspace converts none.
        cost_basis (CostBasis | str): Which cost `total_cost` counts: `billed`, `effective`, `list` or `contracted`.
        include_credits (bool): Whether credits count toward the figures.
        include_refunds (bool): Whether refunds and corrections count toward the figures.
        include_tax (bool): Whether tax counts toward the figures.
        providers_without_cost_basis (list[ProviderUnstatedCost]): The providers whose bills state no `list` or
            `contracted` cost, each with the effective cost that every other figure leaves out. Empty when the read counts
            billed or effective cost.
        previous_cost (None | str): The cost of the earlier window over the days compared, in `currency`. Null when
            nothing is compared, and when `total_cost` is null.
        compared_cost (None | str): The cost of this window over the days compared, in `currency`: `total_cost`, or its
            part through `compared_through_date` when that cuts the window short. `change` is this less `previous_cost`.
            Null when `previous_cost` is.
        previous_start_date (datetime.date | None): The first day of the earlier window. Null when nothing is compared.
        previous_end_date (datetime.date | None): The last day of the earlier window that is compared, itself included.
            Null when nothing is compared.
        change (None | str): The cost less the cost of the earlier window it is compared with: the same days of the
            month, quarter or week before for a `date_range` that runs to today, as many whole months before for one that
            runs to the end of a month, quarter or year, and otherwise the days right before the window. Positive is a rise.
            When `compared_through_date` cuts the window short, only as many days of the earlier one count. Null when
            nothing is compared.
        change_percent (float | None): The change in percent of the cost it is compared with. Null when that is zero or
            nothing is compared.
        currency_conversion (CurrencyConversionSummary): How the amounts were converted, and the cost no exchange rate
            converts.
        commitment_discount_placement (CommitmentDiscountPlacement | str): Where effective cost counts commitment
            discounts: `asApplied` on the usage the provider applied each one to, or `spread` across each day's eligible AWS
            usage. Billed cost is always as applied.
        has_cost_adjustments (bool): Whether effective cost counts a cost adjustment of the organization, which it does
            when one covers a connection and a day of the read. Billed, list and contracted cost never count one.
        idle_capacity_spread (IdleCapacitySpread | str): How the figures show a Kubernetes cluster's idle capacity:
            `off` as a line of its own, `byCluster` and `byNode` shared each day among what ran on the cluster or the node,
            in proportion to its cost. A cluster's total stays the same.
        top_services (list[ServiceCost]): The services with the largest cost, the largest first. At most 10.
        connections (list[ConnectionCost]): The cost of each connection, the largest first.
        history_start_date (datetime.date | None): The first day the plan lets you read, when the window began before
            it. Null when the whole window was read.
        data_through_date (datetime.date | None): The latest day every connection billed by the day has delivered cost
            for. A later day may still change. Null until one has delivered.
        settled_through_date (datetime.date): The last day whose cost has settled. A later day still misses part of its
            cost, so less on it is no drop in spend.
        connections_billed_by_month (list[BilledThroughConnection]): The connections billed by the month, each with the
            last day it is billed through. A later day holds no cost of theirs yet, which is no drop in spend.
        has_sample_data (bool): Whether some or all of the cost is the made-up sample data a new organization starts
            with.
        compared_through_date (datetime.date | None): The last day the change covers, when the window holds later days
            whose cost is still arriving. Null when the whole windows are compared.
        total_estimated_cost (None | str | Unset): The estimates for the days connections billed by the month have not
            billed yet, on top of `total_cost`. Left out unless asked for with `includeEstimates=true`, and when
            `total_cost` is null.
    """

    workspace_id: None | str
    start_date: datetime.date
    end_date: datetime.date
    date_range: DateRange | str | None
    time_zone: str
    total_cost: None | str
    total_list_cost: None | str
    total_effective_cost: None | str
    currency: None | str
    cost_basis: CostBasis | str
    include_credits: bool
    include_refunds: bool
    include_tax: bool
    providers_without_cost_basis: list[ProviderUnstatedCost]
    previous_cost: None | str
    compared_cost: None | str
    previous_start_date: datetime.date | None
    previous_end_date: datetime.date | None
    change: None | str
    change_percent: float | None
    currency_conversion: CurrencyConversionSummary
    commitment_discount_placement: CommitmentDiscountPlacement | str
    has_cost_adjustments: bool
    idle_capacity_spread: IdleCapacitySpread | str
    top_services: list[ServiceCost]
    connections: list[ConnectionCost]
    history_start_date: datetime.date | None
    data_through_date: datetime.date | None
    settled_through_date: datetime.date
    connections_billed_by_month: list[BilledThroughConnection]
    has_sample_data: bool
    compared_through_date: datetime.date | None
    total_estimated_cost: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        workspace_id: None | str
        workspace_id = self.workspace_id

        start_date = sent_day("start_date", self.start_date)

        end_date = sent_day("end_date", self.end_date)

        date_range: None | str
        date_range = self.date_range

        time_zone = self.time_zone

        total_cost: None | str
        total_cost = self.total_cost

        total_list_cost: None | str
        total_list_cost = self.total_list_cost

        total_effective_cost: None | str
        total_effective_cost = self.total_effective_cost

        currency: None | str
        currency = self.currency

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

        previous_cost: None | str
        previous_cost = self.previous_cost

        compared_cost: None | str
        compared_cost = self.compared_cost

        previous_start_date: None | str
        if isinstance(self.previous_start_date, datetime.date):
            previous_start_date = sent_day(
                "previous_start_date", self.previous_start_date
            )

        else:
            previous_start_date = self.previous_start_date

        previous_end_date: None | str
        if isinstance(self.previous_end_date, datetime.date):
            previous_end_date = sent_day("previous_end_date", self.previous_end_date)

        else:
            previous_end_date = self.previous_end_date

        change: None | str
        change = self.change

        change_percent: float | None
        change_percent = self.change_percent

        currency_conversion = sent_object(
            "currency_conversion", self.currency_conversion
        )

        commitment_discount_placement = self.commitment_discount_placement

        has_cost_adjustments = self.has_cost_adjustments

        idle_capacity_spread = self.idle_capacity_spread

        top_services = []
        for top_services_item_data in self.top_services:
            top_services_item = sent_object(
                "top_services_item_data", top_services_item_data
            )

            top_services.append(top_services_item)

        connections = []
        for connections_item_data in self.connections:
            connections_item = sent_object(
                "connections_item_data", connections_item_data
            )

            connections.append(connections_item)

        history_start_date: None | str
        if isinstance(self.history_start_date, datetime.date):
            history_start_date = sent_day("history_start_date", self.history_start_date)

        else:
            history_start_date = self.history_start_date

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

        compared_through_date: None | str
        if isinstance(self.compared_through_date, datetime.date):
            compared_through_date = sent_day(
                "compared_through_date", self.compared_through_date
            )

        else:
            compared_through_date = self.compared_through_date

        total_estimated_cost: None | str | Unset
        if isinstance(self.total_estimated_cost, Unset):
            total_estimated_cost = UNSET
        else:
            total_estimated_cost = self.total_estimated_cost

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "workspaceId": workspace_id,
                "startDate": start_date,
                "endDate": end_date,
                "dateRange": date_range,
                "timeZone": time_zone,
                "totalCost": total_cost,
                "totalListCost": total_list_cost,
                "totalEffectiveCost": total_effective_cost,
                "currency": currency,
                "costBasis": cost_basis,
                "includeCredits": include_credits,
                "includeRefunds": include_refunds,
                "includeTax": include_tax,
                "providersWithoutCostBasis": providers_without_cost_basis,
                "previousCost": previous_cost,
                "comparedCost": compared_cost,
                "previousStartDate": previous_start_date,
                "previousEndDate": previous_end_date,
                "change": change,
                "changePercent": change_percent,
                "currencyConversion": currency_conversion,
                "commitmentDiscountPlacement": commitment_discount_placement,
                "hasCostAdjustments": has_cost_adjustments,
                "idleCapacitySpread": idle_capacity_spread,
                "topServices": top_services,
                "connections": connections,
                "historyStartDate": history_start_date,
                "dataThroughDate": data_through_date,
                "settledThroughDate": settled_through_date,
                "connectionsBilledByMonth": connections_billed_by_month,
                "hasSampleData": has_sample_data,
                "comparedThroughDate": compared_through_date,
            }
        )
        if total_estimated_cost is not UNSET:
            field_dict["totalEstimatedCost"] = total_estimated_cost

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.billed_through_connection import BilledThroughConnection
        from ..models.connection_cost import ConnectionCost
        from ..models.currency_conversion_summary import CurrencyConversionSummary
        from ..models.provider_unstated_cost import ProviderUnstatedCost
        from ..models.service_cost import ServiceCost

        d = dict(src_dict)

        def _parse_workspace_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        workspace_id = _parse_workspace_id(d.pop("workspaceId"))

        start_date = datetime.date.fromisoformat(d.pop("startDate"))

        end_date = datetime.date.fromisoformat(d.pop("endDate"))

        def _parse_date_range(data: object) -> DateRange | str | None:
            if data is None:
                return data
            return cast(DateRange | str | None, data)

        date_range = _parse_date_range(d.pop("dateRange"))

        time_zone = d.pop("timeZone")

        def _parse_total_cost(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        total_cost = _parse_total_cost(d.pop("totalCost"))

        def _parse_total_list_cost(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        total_list_cost = _parse_total_list_cost(d.pop("totalListCost"))

        def _parse_total_effective_cost(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        total_effective_cost = _parse_total_effective_cost(d.pop("totalEffectiveCost"))

        def _parse_currency(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        currency = _parse_currency(d.pop("currency"))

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

        def _parse_previous_cost(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        previous_cost = _parse_previous_cost(d.pop("previousCost"))

        def _parse_compared_cost(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        compared_cost = _parse_compared_cost(d.pop("comparedCost"))

        def _parse_previous_start_date(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                previous_start_date_type_0 = datetime.date.fromisoformat(data)

                return previous_start_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        previous_start_date = _parse_previous_start_date(d.pop("previousStartDate"))

        def _parse_previous_end_date(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                previous_end_date_type_0 = datetime.date.fromisoformat(data)

                return previous_end_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        previous_end_date = _parse_previous_end_date(d.pop("previousEndDate"))

        def _parse_change(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        change = _parse_change(d.pop("change"))

        def _parse_change_percent(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        change_percent = _parse_change_percent(d.pop("changePercent"))

        currency_conversion = CurrencyConversionSummary.from_dict(
            d.pop("currencyConversion")
        )

        commitment_discount_placement = d.pop("commitmentDiscountPlacement")

        has_cost_adjustments = d.pop("hasCostAdjustments")

        idle_capacity_spread = d.pop("idleCapacitySpread")

        top_services = []
        _top_services = d.pop("topServices")
        for top_services_item_data in _top_services:
            top_services_item = ServiceCost.from_dict(top_services_item_data)

            top_services.append(top_services_item)

        connections = []
        _connections = d.pop("connections")
        for connections_item_data in _connections:
            connections_item = ConnectionCost.from_dict(connections_item_data)

            connections.append(connections_item)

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

        def _parse_compared_through_date(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                compared_through_date_type_0 = datetime.date.fromisoformat(data)

                return compared_through_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        compared_through_date = _parse_compared_through_date(
            d.pop("comparedThroughDate")
        )

        def _parse_total_estimated_cost(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        total_estimated_cost = _parse_total_estimated_cost(
            d.pop("totalEstimatedCost", UNSET)
        )

        cost_summary = cls(
            workspace_id=workspace_id,
            start_date=start_date,
            end_date=end_date,
            date_range=date_range,
            time_zone=time_zone,
            total_cost=total_cost,
            total_list_cost=total_list_cost,
            total_effective_cost=total_effective_cost,
            currency=currency,
            cost_basis=cost_basis,
            include_credits=include_credits,
            include_refunds=include_refunds,
            include_tax=include_tax,
            providers_without_cost_basis=providers_without_cost_basis,
            previous_cost=previous_cost,
            compared_cost=compared_cost,
            previous_start_date=previous_start_date,
            previous_end_date=previous_end_date,
            change=change,
            change_percent=change_percent,
            currency_conversion=currency_conversion,
            commitment_discount_placement=commitment_discount_placement,
            has_cost_adjustments=has_cost_adjustments,
            idle_capacity_spread=idle_capacity_spread,
            top_services=top_services,
            connections=connections,
            history_start_date=history_start_date,
            data_through_date=data_through_date,
            settled_through_date=settled_through_date,
            connections_billed_by_month=connections_billed_by_month,
            has_sample_data=has_sample_data,
            compared_through_date=compared_through_date,
            total_estimated_cost=total_estimated_cost,
        )

        return cost_summary
