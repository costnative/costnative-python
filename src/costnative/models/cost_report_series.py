from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object
from ..models.cost_basis import CostBasis
from ..models.cost_measure import CostMeasure
from ..models.report_series_type import ReportSeriesType

if TYPE_CHECKING:
    from ..models.unit_cost_label_condition import UnitCostLabelCondition


T = TypeVar("T", bound="CostReportSeries")


@_attrs_define
class CostReportSeries:
    """
    Attributes:
        letter (str): The letter `formula` names the series by, from `B` to `F`.
        type_ (ReportSeriesType | str): What the series shows: `cost`, a `businessMetric` or a `budget`.
        filter_ (None | str): Which cost a `cost` series counts, as the cost filter document. Null when all of the
            workspace's cost does, and for the other kinds.
        measure (CostMeasure | str | None): What a `cost` series measures: `cost`, `usage`, `normalizedUsage` or
            `count`. Null for the other kinds.
        cost_basis (CostBasis | str | None): Which cost a `cost` series counts: `billed`, `effective`, `list` or
            `contracted`. Null when it is the report's.
        shift_bins (int): How many of the report's bins back a `cost` series reads. The other kinds answer `0`.
        business_metric_id (None | str): The business metric a `businessMetric` series shows. Null for the other kinds.
        label_filter (list[UnitCostLabelCondition] | None): Which of a `businessMetric` series' values count: those
            whose label is one of the values listed for every key. Null when all of them do, and for the other kinds.
        budget_id (None | str): The budget a `budget` series shows. Null for the other kinds.
    """

    letter: str
    type_: ReportSeriesType | str
    filter_: None | str
    measure: CostMeasure | str | None
    cost_basis: CostBasis | str | None
    shift_bins: int
    business_metric_id: None | str
    label_filter: list[UnitCostLabelCondition] | None
    budget_id: None | str

    def to_dict(self) -> dict[str, Any]:
        letter = self.letter

        type_ = self.type_

        filter_: None | str
        filter_ = self.filter_

        measure: None | str
        measure = self.measure

        cost_basis: None | str
        cost_basis = self.cost_basis

        shift_bins = self.shift_bins

        business_metric_id: None | str
        business_metric_id = self.business_metric_id

        label_filter: list[dict[str, Any]] | None
        if isinstance(self.label_filter, list):
            label_filter = []
            for label_filter_type_0_item_data in self.label_filter:
                label_filter_type_0_item = sent_object(
                    "label_filter_type_0_item_data", label_filter_type_0_item_data
                )

                label_filter.append(label_filter_type_0_item)

        else:
            label_filter = self.label_filter

        budget_id: None | str
        budget_id = self.budget_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "letter": letter,
                "type": type_,
                "filter": filter_,
                "measure": measure,
                "costBasis": cost_basis,
                "shiftBins": shift_bins,
                "businessMetricId": business_metric_id,
                "labelFilter": label_filter,
                "budgetId": budget_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.unit_cost_label_condition import UnitCostLabelCondition

        d = dict(src_dict)
        letter = d.pop("letter")

        type_ = d.pop("type")

        def _parse_filter_(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        filter_ = _parse_filter_(d.pop("filter"))

        def _parse_measure(data: object) -> CostMeasure | str | None:
            if data is None:
                return data
            return cast(CostMeasure | str | None, data)

        measure = _parse_measure(d.pop("measure"))

        def _parse_cost_basis(data: object) -> CostBasis | str | None:
            if data is None:
                return data
            return cast(CostBasis | str | None, data)

        cost_basis = _parse_cost_basis(d.pop("costBasis"))

        shift_bins = d.pop("shiftBins")

        def _parse_business_metric_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        business_metric_id = _parse_business_metric_id(d.pop("businessMetricId"))

        def _parse_label_filter(data: object) -> list[UnitCostLabelCondition] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                label_filter_type_0 = []
                _label_filter_type_0 = data
                for label_filter_type_0_item_data in _label_filter_type_0:
                    label_filter_type_0_item = UnitCostLabelCondition.from_dict(
                        label_filter_type_0_item_data
                    )

                    label_filter_type_0.append(label_filter_type_0_item)

                return label_filter_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UnitCostLabelCondition] | None, data)

        label_filter = _parse_label_filter(d.pop("labelFilter"))

        def _parse_budget_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        budget_id = _parse_budget_id(d.pop("budgetId"))

        cost_report_series = cls(
            letter=letter,
            type_=type_,
            filter_=filter_,
            measure=measure,
            cost_basis=cost_basis,
            shift_bins=shift_bins,
            business_metric_id=business_metric_id,
            label_filter=label_filter,
            budget_id=budget_id,
        )

        return cost_report_series
