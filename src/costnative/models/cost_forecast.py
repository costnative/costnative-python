from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_instant, sent_object
from ..models.cost_basis import CostBasis
from ..models.cost_forecast_method import CostForecastMethod

if TYPE_CHECKING:
    from ..models.currency_amount import CurrencyAmount
    from ..models.forecast_accuracy import ForecastAccuracy
    from ..models.forecast_excluded_day import ForecastExcludedDay
    from ..models.forecast_month import ForecastMonth
    from ..models.provider_unstated_cost import ProviderUnstatedCost


T = TypeVar("T", bound="CostForecast")


@_attrs_define
class CostForecast:
    """
    Attributes:
        workspace_id (str): The workspace whose cost is forecast.
        cost_basis (CostBasis | str): Which cost is forecast: `billed`, `effective`, `list` or `contracted`.
        include_credits (bool): Whether credits count.
        include_refunds (bool): Whether refunds and corrections count.
        include_tax (bool): Whether tax counts.
        providers_without_cost_basis (list[ProviderUnstatedCost]): The providers whose bills state no `list` or
            `contracted` cost, each with the effective cost of the current month that every other figure leaves out. Empty
            when billed or effective cost is forecast.
        current_month_cost (None | str): The cost of the current month so far, in the currency the workspace shows. Null
            when the month holds more than one currency and the workspace converts none.
        is_available (bool): Whether there is a forecast. When there is none, such as for too short a history, every
            forecast figure is `null` and `months` is empty.
        current_month_forecast_cost (None | str): What the current month is expected to cost: the cost so far and the
            forecast for the days to come. Null without a forecast.
        method (CostForecastMethod | str | None): How the forecast is made. Null without a forecast.
        currency (None | str): The currency of the amounts, as an ISO 4217 code. Null when `current_month_cost` is, and
            answered without a forecast too.
        model_fit_percent (float | None): How well the forecast's model fits the days it was fitted on, from 0 to 100.
            It does not say how often the forecast is right. Null without a forecast.
        generated_at (datetime.datetime | None): When the forecast was calculated, which is the time of the request.
            Null without a forecast.
        months (list[ForecastMonth]): The forecast of each month, the current one first. Empty without a forecast.
        unconverted (list[CurrencyAmount]): The current month's cost in other billing currencies that no exchange rate
            converts, by currency. No other figure counts it.
        accuracy (ForecastAccuracy | None): How close the forecast came in past months. Null unless asked for with
            `includeAccuracy=true`.
        excluded_days (list[ForecastExcludedDay]): The current month's days of unusual cost that count in
            `current_month_cost` but not in the forecast for the days to come, newest first. At most 3.
    """

    workspace_id: str
    cost_basis: CostBasis | str
    include_credits: bool
    include_refunds: bool
    include_tax: bool
    providers_without_cost_basis: list[ProviderUnstatedCost]
    current_month_cost: None | str
    is_available: bool
    current_month_forecast_cost: None | str
    method: CostForecastMethod | str | None
    currency: None | str
    model_fit_percent: float | None
    generated_at: datetime.datetime | None
    months: list[ForecastMonth]
    unconverted: list[CurrencyAmount]
    accuracy: ForecastAccuracy | None
    excluded_days: list[ForecastExcludedDay]

    def to_dict(self) -> dict[str, Any]:
        from ..models.forecast_accuracy import ForecastAccuracy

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

        current_month_cost: None | str
        current_month_cost = self.current_month_cost

        is_available = self.is_available

        current_month_forecast_cost: None | str
        current_month_forecast_cost = self.current_month_forecast_cost

        method: None | str
        method = self.method

        currency: None | str
        currency = self.currency

        model_fit_percent: float | None
        model_fit_percent = self.model_fit_percent

        generated_at: None | str
        if isinstance(self.generated_at, datetime.datetime):
            generated_at = sent_instant("generated_at", self.generated_at)

        else:
            generated_at = self.generated_at

        months = []
        for months_item_data in self.months:
            months_item = sent_object("months_item_data", months_item_data)

            months.append(months_item)

        unconverted = []
        for unconverted_item_data in self.unconverted:
            unconverted_item = sent_object(
                "unconverted_item_data", unconverted_item_data
            )

            unconverted.append(unconverted_item)

        accuracy: dict[str, Any] | None
        if isinstance(self.accuracy, (ForecastAccuracy, Mapping)):
            accuracy = sent_object("accuracy", self.accuracy)

        else:
            accuracy = self.accuracy

        excluded_days = []
        for excluded_days_item_data in self.excluded_days:
            excluded_days_item = sent_object(
                "excluded_days_item_data", excluded_days_item_data
            )

            excluded_days.append(excluded_days_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "workspaceId": workspace_id,
                "costBasis": cost_basis,
                "includeCredits": include_credits,
                "includeRefunds": include_refunds,
                "includeTax": include_tax,
                "providersWithoutCostBasis": providers_without_cost_basis,
                "currentMonthCost": current_month_cost,
                "isAvailable": is_available,
                "currentMonthForecastCost": current_month_forecast_cost,
                "method": method,
                "currency": currency,
                "modelFitPercent": model_fit_percent,
                "generatedAt": generated_at,
                "months": months,
                "unconverted": unconverted,
                "accuracy": accuracy,
                "excludedDays": excluded_days,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.currency_amount import CurrencyAmount
        from ..models.forecast_accuracy import ForecastAccuracy
        from ..models.forecast_excluded_day import ForecastExcludedDay
        from ..models.forecast_month import ForecastMonth
        from ..models.provider_unstated_cost import ProviderUnstatedCost

        d = dict(src_dict)
        workspace_id = d.pop("workspaceId")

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

        def _parse_current_month_cost(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        current_month_cost = _parse_current_month_cost(d.pop("currentMonthCost"))

        is_available = d.pop("isAvailable")

        def _parse_current_month_forecast_cost(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        current_month_forecast_cost = _parse_current_month_forecast_cost(
            d.pop("currentMonthForecastCost")
        )

        def _parse_method(data: object) -> CostForecastMethod | str | None:
            if data is None:
                return data
            return cast(CostForecastMethod | str | None, data)

        method = _parse_method(d.pop("method"))

        def _parse_currency(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        currency = _parse_currency(d.pop("currency"))

        def _parse_model_fit_percent(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        model_fit_percent = _parse_model_fit_percent(d.pop("modelFitPercent"))

        def _parse_generated_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                generated_at_type_0 = datetime.datetime.fromisoformat(data)

                return generated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        generated_at = _parse_generated_at(d.pop("generatedAt"))

        months = []
        _months = d.pop("months")
        for months_item_data in _months:
            months_item = ForecastMonth.from_dict(months_item_data)

            months.append(months_item)

        unconverted = []
        _unconverted = d.pop("unconverted")
        for unconverted_item_data in _unconverted:
            unconverted_item = CurrencyAmount.from_dict(unconverted_item_data)

            unconverted.append(unconverted_item)

        def _parse_accuracy(data: object) -> ForecastAccuracy | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                accuracy_type_0 = ForecastAccuracy.from_dict(data)

                return accuracy_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ForecastAccuracy | None, data)

        accuracy = _parse_accuracy(d.pop("accuracy"))

        excluded_days = []
        _excluded_days = d.pop("excludedDays")
        for excluded_days_item_data in _excluded_days:
            excluded_days_item = ForecastExcludedDay.from_dict(excluded_days_item_data)

            excluded_days.append(excluded_days_item)

        cost_forecast = cls(
            workspace_id=workspace_id,
            cost_basis=cost_basis,
            include_credits=include_credits,
            include_refunds=include_refunds,
            include_tax=include_tax,
            providers_without_cost_basis=providers_without_cost_basis,
            current_month_cost=current_month_cost,
            is_available=is_available,
            current_month_forecast_cost=current_month_forecast_cost,
            method=method,
            currency=currency,
            model_fit_percent=model_fit_percent,
            generated_at=generated_at,
            months=months,
            unconverted=unconverted,
            accuracy=accuracy,
            excluded_days=excluded_days,
        )

        return cost_forecast
