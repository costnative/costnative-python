from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.change_direction import ChangeDirection
from ..models.cost_alert_comparison_mode import CostAlertComparisonMode
from ..models.cost_alert_measure import CostAlertMeasure
from ..models.cost_alert_to_date import CostAlertToDate
from ..models.day_of_week import DayOfWeek

T = TypeVar("T", bound="CostAlertCondition")


@_attrs_define
class CostAlertCondition:
    """
    Attributes:
        rolling_days (int | None): How many days the window covers, up to the last one checked. Null when
            `period_to_date` names the window.
        period_to_date (CostAlertToDate | str | None): The period whose days so far are the window: `week`, `month` or
            `quarter`. Null when `rolling_days` gives the window.
        days_of_week (list[DayOfWeek | str] | None): The days of the week that count, such as `saturday` and `sunday`,
            in order from `monday`. Null when every day counts.
        comparison_mode (CostAlertComparisonMode | str): What the figure is compared with: `none` when it is held
            against the threshold as it is, `shiftDays` for the same number of days earlier, `sameDayLastMonth` for as many
            days up to the same day of the month before, `previousPeriod` for the same days of the period before, or
            `filter` for the cost of a second filter.
        shift_days (int | None): How many days earlier the window compared with lies. Null unless `comparison_mode` is
            `shiftDays`.
        comparison_filter (None | str): The second filter, as the cost filter document. Null unless `comparison_mode` is
            `filter`.
        direction (ChangeDirection | str): Which way the figure has to move: it `increases`, `decreases` or `both`. With
            `comparison_mode` `none`, `increases` means at or above the threshold and `decreases` means below it.
        measure (CostAlertMeasure | str): What is measured: `cost`, `unitCost`, `grossMargin`, `commitmentCoverage` or
            `usage`.
        usage_unit (None | str): The unit a condition on `usage` counts, spelled as on the provider's bill. Null unless
            `measure` is `usage`.
    """

    rolling_days: int | None
    period_to_date: CostAlertToDate | str | None
    days_of_week: list[DayOfWeek | str] | None
    comparison_mode: CostAlertComparisonMode | str
    shift_days: int | None
    comparison_filter: None | str
    direction: ChangeDirection | str
    measure: CostAlertMeasure | str
    usage_unit: None | str

    def to_dict(self) -> dict[str, Any]:
        rolling_days: int | None
        rolling_days = self.rolling_days

        period_to_date: None | str
        period_to_date = self.period_to_date

        days_of_week: list[str] | None
        if isinstance(self.days_of_week, list):
            days_of_week = self.days_of_week

        else:
            days_of_week = self.days_of_week

        comparison_mode = self.comparison_mode

        shift_days: int | None
        shift_days = self.shift_days

        comparison_filter: None | str
        comparison_filter = self.comparison_filter

        direction = self.direction

        measure = self.measure

        usage_unit: None | str
        usage_unit = self.usage_unit

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "rollingDays": rolling_days,
                "periodToDate": period_to_date,
                "daysOfWeek": days_of_week,
                "comparisonMode": comparison_mode,
                "shiftDays": shift_days,
                "comparisonFilter": comparison_filter,
                "direction": direction,
                "measure": measure,
                "usageUnit": usage_unit,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_rolling_days(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        rolling_days = _parse_rolling_days(d.pop("rollingDays"))

        def _parse_period_to_date(data: object) -> CostAlertToDate | str | None:
            if data is None:
                return data
            return cast(CostAlertToDate | str | None, data)

        period_to_date = _parse_period_to_date(d.pop("periodToDate"))

        def _parse_days_of_week(data: object) -> list[DayOfWeek | str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                days_of_week_type_0 = cast(list[DayOfWeek | str], data)

                return days_of_week_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[DayOfWeek | str] | None, data)

        days_of_week = _parse_days_of_week(d.pop("daysOfWeek"))

        comparison_mode = d.pop("comparisonMode")

        def _parse_shift_days(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        shift_days = _parse_shift_days(d.pop("shiftDays"))

        def _parse_comparison_filter(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        comparison_filter = _parse_comparison_filter(d.pop("comparisonFilter"))

        direction = d.pop("direction")

        measure = d.pop("measure")

        def _parse_usage_unit(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        usage_unit = _parse_usage_unit(d.pop("usageUnit"))

        cost_alert_condition = cls(
            rolling_days=rolling_days,
            period_to_date=period_to_date,
            days_of_week=days_of_week,
            comparison_mode=comparison_mode,
            shift_days=shift_days,
            comparison_filter=comparison_filter,
            direction=direction,
            measure=measure,
            usage_unit=usage_unit,
        )

        return cost_alert_condition
