from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.change_direction import ChangeDirection
from ..models.cost_alert_comparison_mode import CostAlertComparisonMode
from ..models.cost_alert_measure import CostAlertMeasure
from ..models.cost_alert_to_date import CostAlertToDate
from ..models.day_of_week import DayOfWeek
from ..types import UNSET, Unset

T = TypeVar("T", bound="CostAlertConditionRequest")


@_attrs_define
class CostAlertConditionRequest:
    """
    Attributes:
        comparison_mode (CostAlertComparisonMode | str): What the figure is compared with: `none` to hold it against the
            threshold as it is, `shiftDays` for the same number of days earlier and `sameDayLastMonth` for as many days up
            to the same day of the month before, which both need `rolling_days`, `previousPeriod` for the same days of the
            period before, which needs `period_to_date`, or `filter` for the cost of a second filter.
        direction (ChangeDirection | str): Which way the figure has to move: it `increases`, `decreases` or `both`. With
            `comparison_mode` `none`, `increases` means at or above the threshold, `decreases` means below it, and `both` is
            refused.
        measure (CostAlertMeasure | str): What is measured: `cost`, `unitCost` or `grossMargin`, which need the alert's
            `unitCost`, `commitmentCoverage`, which takes only `comparison_mode` `none`, or `usage`, a quantity of
            `usage_unit`.
        rolling_days (int | None | Unset): How many days the window covers, up to the last one checked. Give this or
            `period_to_date`, not both. From 1 to 90.
        period_to_date (CostAlertToDate | str | None | Unset): The period whose days so far are the window: `week`,
            `month` or `quarter`. Give this or `rolling_days`, not both.
        days_of_week (list[DayOfWeek | str] | None | Unset): The days of the week that count, such as `saturday` and
            `sunday`. They need a condition on cost and `rolling_days` of at least 7. Left out or null, every day counts,
            and naming all seven is refused. From 1 to 6.
        shift_days (int | None | Unset): How many days earlier the window compared with lies. Required with `shiftDays`,
            refused otherwise. From 1 to 365.
        comparison_filter (None | str | Unset): The second filter, as CQL or as the cost filter document. It has to
            differ from the alert's own. Required with `filter`, refused otherwise.
        usage_unit (None | str | Unset): The unit a condition on `usage` counts, spelled as on the provider's bill, such
            as `Tokens`. Usage in any other unit does not count. Required for `usage`, refused for every other measure. From
            1 to 50 characters.
    """

    comparison_mode: CostAlertComparisonMode | str
    direction: ChangeDirection | str
    measure: CostAlertMeasure | str
    rolling_days: int | None | Unset = UNSET
    period_to_date: CostAlertToDate | str | None | Unset = UNSET
    days_of_week: list[DayOfWeek | str] | None | Unset = UNSET
    shift_days: int | None | Unset = UNSET
    comparison_filter: None | str | Unset = UNSET
    usage_unit: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        comparison_mode = self.comparison_mode

        direction = self.direction

        measure = self.measure

        rolling_days: int | None | Unset
        if isinstance(self.rolling_days, Unset):
            rolling_days = UNSET
        else:
            rolling_days = self.rolling_days

        period_to_date: None | str | Unset
        if isinstance(self.period_to_date, Unset):
            period_to_date = UNSET
        else:
            period_to_date = self.period_to_date

        days_of_week: list[str] | None | Unset
        if isinstance(self.days_of_week, Unset):
            days_of_week = UNSET
        elif isinstance(self.days_of_week, list):
            days_of_week = self.days_of_week

        else:
            days_of_week = self.days_of_week

        shift_days: int | None | Unset
        if isinstance(self.shift_days, Unset):
            shift_days = UNSET
        else:
            shift_days = self.shift_days

        comparison_filter: None | str | Unset
        if isinstance(self.comparison_filter, Unset):
            comparison_filter = UNSET
        else:
            comparison_filter = self.comparison_filter

        usage_unit: None | str | Unset
        if isinstance(self.usage_unit, Unset):
            usage_unit = UNSET
        else:
            usage_unit = self.usage_unit

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "comparisonMode": comparison_mode,
                "direction": direction,
                "measure": measure,
            }
        )
        if rolling_days is not UNSET:
            field_dict["rollingDays"] = rolling_days
        if period_to_date is not UNSET:
            field_dict["periodToDate"] = period_to_date
        if days_of_week is not UNSET:
            field_dict["daysOfWeek"] = days_of_week
        if shift_days is not UNSET:
            field_dict["shiftDays"] = shift_days
        if comparison_filter is not UNSET:
            field_dict["comparisonFilter"] = comparison_filter
        if usage_unit is not UNSET:
            field_dict["usageUnit"] = usage_unit

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        comparison_mode = d.pop("comparisonMode")

        direction = d.pop("direction")

        measure = d.pop("measure")

        def _parse_rolling_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        rolling_days = _parse_rolling_days(d.pop("rollingDays", UNSET))

        def _parse_period_to_date(data: object) -> CostAlertToDate | str | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(CostAlertToDate | str | None | Unset, data)

        period_to_date = _parse_period_to_date(d.pop("periodToDate", UNSET))

        def _parse_days_of_week(data: object) -> list[DayOfWeek | str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                days_of_week_type_0 = cast(list[DayOfWeek | str], data)

                return days_of_week_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[DayOfWeek | str] | None | Unset, data)

        days_of_week = _parse_days_of_week(d.pop("daysOfWeek", UNSET))

        def _parse_shift_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        shift_days = _parse_shift_days(d.pop("shiftDays", UNSET))

        def _parse_comparison_filter(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        comparison_filter = _parse_comparison_filter(d.pop("comparisonFilter", UNSET))

        def _parse_usage_unit(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        usage_unit = _parse_usage_unit(d.pop("usageUnit", UNSET))

        cost_alert_condition_request = cls(
            comparison_mode=comparison_mode,
            direction=direction,
            measure=measure,
            rolling_days=rolling_days,
            period_to_date=period_to_date,
            days_of_week=days_of_week,
            shift_days=shift_days,
            comparison_filter=comparison_filter,
            usage_unit=usage_unit,
        )

        return cost_alert_condition_request
