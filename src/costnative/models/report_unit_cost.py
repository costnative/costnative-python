from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object
from ..models.unit_cost_method import UnitCostMethod
from ..models.unit_cost_target_status import UnitCostTargetStatus

if TYPE_CHECKING:
    from ..models.report_unit_cost_point import ReportUnitCostPoint


T = TypeVar("T", bound="ReportUnitCost")


@_attrs_define
class ReportUnitCost:
    """
    Attributes:
        business_metric_id (str): The business metric's ID.
        business_metric_name (str): The business metric's name.
        unit (str): The unit the business metric is counted in.
        method (UnitCostMethod | str): What each `value` is: `perUnit`, the cost or usage for each unit of the metric,
            `grossMargin`, the metric as revenue less the cost, in percent of the revenue, or `metricValue`, the metric
            itself.
        scale (int): How many of the metric's units a `perUnit` figure is for. Any other calculation answers `1`.
        currency (None | str): The currency of a unit cost or a gross margin, as an ISO 4217 code. Null when the report
            does not measure cost, for `metricValue`, and when the window holds more than one currency and the workspace
            converts none.
        total (None | str): The figure for the whole window, worked out from the totals of the bins that have one, a
            gross margin in percent. Null when no bin has one, for `metricValue`, and for a gross margin when the metric's
            unit is not the currency of the report's cost.
        metric_change_percent (float | None): The business metric's change in percent over the days
            `summary.changePercent` compares. Null when the report compares with nothing, or the metric had no amount
            before.
        target_min (None | str): The low end of the target band: a cost or usage per `scale` units, or a gross margin in
            percent. Null when this end is open.
        target_max (None | str): The high end of the target band: a cost or usage per `scale` units, or a gross margin
            in percent. Null when this end is open.
        name (None | str): The name the report gives the line in place of the computed one. Null when it shows the
            computed one.
        target_status (None | UnitCostTargetStatus | str): Where `total` sits against the target band: `within`, `above`
            or `below`. Null without a band or a total.
        series (list[ReportUnitCostPoint]): The figure in each bin.
    """

    business_metric_id: str
    business_metric_name: str
    unit: str
    method: UnitCostMethod | str
    scale: int
    currency: None | str
    total: None | str
    metric_change_percent: float | None
    target_min: None | str
    target_max: None | str
    name: None | str
    target_status: None | UnitCostTargetStatus | str
    series: list[ReportUnitCostPoint]

    def to_dict(self) -> dict[str, Any]:
        business_metric_id = self.business_metric_id

        business_metric_name = self.business_metric_name

        unit = self.unit

        method = self.method

        scale = self.scale

        currency: None | str
        currency = self.currency

        total: None | str
        total = self.total

        metric_change_percent: float | None
        metric_change_percent = self.metric_change_percent

        target_min: None | str
        target_min = self.target_min

        target_max: None | str
        target_max = self.target_max

        name: None | str
        name = self.name

        target_status: None | str
        target_status = self.target_status

        series = []
        for series_item_data in self.series:
            series_item = sent_object("series_item_data", series_item_data)

            series.append(series_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "businessMetricId": business_metric_id,
                "businessMetricName": business_metric_name,
                "unit": unit,
                "method": method,
                "scale": scale,
                "currency": currency,
                "total": total,
                "metricChangePercent": metric_change_percent,
                "targetMin": target_min,
                "targetMax": target_max,
                "name": name,
                "targetStatus": target_status,
                "series": series,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.report_unit_cost_point import ReportUnitCostPoint

        d = dict(src_dict)
        business_metric_id = d.pop("businessMetricId")

        business_metric_name = d.pop("businessMetricName")

        unit = d.pop("unit")

        method = d.pop("method")

        scale = d.pop("scale")

        def _parse_currency(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        currency = _parse_currency(d.pop("currency"))

        def _parse_total(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        total = _parse_total(d.pop("total"))

        def _parse_metric_change_percent(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        metric_change_percent = _parse_metric_change_percent(
            d.pop("metricChangePercent")
        )

        def _parse_target_min(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        target_min = _parse_target_min(d.pop("targetMin"))

        def _parse_target_max(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        target_max = _parse_target_max(d.pop("targetMax"))

        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))

        def _parse_target_status(data: object) -> None | UnitCostTargetStatus | str:
            if data is None:
                return data
            return cast(None | UnitCostTargetStatus | str, data)

        target_status = _parse_target_status(d.pop("targetStatus"))

        series = []
        _series = d.pop("series")
        for series_item_data in _series:
            series_item = ReportUnitCostPoint.from_dict(series_item_data)

            series.append(series_item)

        report_unit_cost = cls(
            business_metric_id=business_metric_id,
            business_metric_name=business_metric_name,
            unit=unit,
            method=method,
            scale=scale,
            currency=currency,
            total=total,
            metric_change_percent=metric_change_percent,
            target_min=target_min,
            target_max=target_max,
            name=name,
            target_status=target_status,
            series=series,
        )

        return report_unit_cost
