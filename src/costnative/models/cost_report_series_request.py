from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object
from ..models.cost_basis import CostBasis
from ..models.cost_measure import CostMeasure
from ..models.report_series_type import ReportSeriesType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.unit_cost_label_condition_request import UnitCostLabelConditionRequest


T = TypeVar("T", bound="CostReportSeriesRequest")


@_attrs_define
class CostReportSeriesRequest:
    """
    Attributes:
        letter (str): The letter `formula` names the series by, from `B` to `F`, each used once.
        type_ (ReportSeriesType | str): What the series shows: `cost`, a `businessMetric` or a `budget`.
        filter_ (None | str | Unset): Which cost a `cost` series counts, as CQL such as `costs.provider = 'aws'` or as
            the cost filter document, in place of the report's own filter and saved filter. Left out, all of the workspace's
            cost does.
        measure (CostMeasure | str | None | Unset): What a `cost` series measures: `cost`, `usage`, `normalizedUsage` or
            `count`. Left out, it is `cost`.
        cost_basis (CostBasis | str | None | Unset): Which cost a `cost` series counts: `billed`, `effective`, `list` or
            `contracted`. Left out, it is the report's.
        shift_bins (int | None | Unset): How many of the report's bins back a `cost` series reads, each lined up with
            the bin that many later. Not in a `cumulative` bin. Left out, it is `0`. From 0 to 12.
        business_metric_id (None | str | Unset): The business metric a `businessMetric` series shows. Required for that
            kind. Not in an `hour` bin.
        label_filter (list[UnitCostLabelConditionRequest] | None | Unset): Which of a `businessMetric` series' values
            count: those whose label is one of the values listed for every key. Left out or null, all of them do. From 1 to
            5 keys.
        budget_id (None | str | Unset): The budget a `budget` series shows, spread over the report's bins. Required for
            that kind. Not in an `hour` or `cumulative` bin.
    """

    letter: str
    type_: ReportSeriesType | str
    filter_: None | str | Unset = UNSET
    measure: CostMeasure | str | None | Unset = UNSET
    cost_basis: CostBasis | str | None | Unset = UNSET
    shift_bins: int | None | Unset = UNSET
    business_metric_id: None | str | Unset = UNSET
    label_filter: list[UnitCostLabelConditionRequest] | None | Unset = UNSET
    budget_id: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        letter = self.letter

        type_ = self.type_

        filter_: None | str | Unset
        if isinstance(self.filter_, Unset):
            filter_ = UNSET
        else:
            filter_ = self.filter_

        measure: None | str | Unset
        if isinstance(self.measure, Unset):
            measure = UNSET
        else:
            measure = self.measure

        cost_basis: None | str | Unset
        if isinstance(self.cost_basis, Unset):
            cost_basis = UNSET
        else:
            cost_basis = self.cost_basis

        shift_bins: int | None | Unset
        if isinstance(self.shift_bins, Unset):
            shift_bins = UNSET
        else:
            shift_bins = self.shift_bins

        business_metric_id: None | str | Unset
        if isinstance(self.business_metric_id, Unset):
            business_metric_id = UNSET
        else:
            business_metric_id = self.business_metric_id

        label_filter: list[dict[str, Any]] | None | Unset
        if isinstance(self.label_filter, Unset):
            label_filter = UNSET
        elif isinstance(self.label_filter, list):
            label_filter = []
            for label_filter_type_0_item_data in self.label_filter:
                label_filter_type_0_item = sent_object(
                    "label_filter_type_0_item_data", label_filter_type_0_item_data
                )

                label_filter.append(label_filter_type_0_item)

        else:
            label_filter = self.label_filter

        budget_id: None | str | Unset
        if isinstance(self.budget_id, Unset):
            budget_id = UNSET
        else:
            budget_id = self.budget_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "letter": letter,
                "type": type_,
            }
        )
        if filter_ is not UNSET:
            field_dict["filter"] = filter_
        if measure is not UNSET:
            field_dict["measure"] = measure
        if cost_basis is not UNSET:
            field_dict["costBasis"] = cost_basis
        if shift_bins is not UNSET:
            field_dict["shiftBins"] = shift_bins
        if business_metric_id is not UNSET:
            field_dict["businessMetricId"] = business_metric_id
        if label_filter is not UNSET:
            field_dict["labelFilter"] = label_filter
        if budget_id is not UNSET:
            field_dict["budgetId"] = budget_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.unit_cost_label_condition_request import (
            UnitCostLabelConditionRequest,
        )

        d = dict(src_dict)
        letter = d.pop("letter")

        type_ = d.pop("type")

        def _parse_filter_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        filter_ = _parse_filter_(d.pop("filter", UNSET))

        def _parse_measure(data: object) -> CostMeasure | str | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(CostMeasure | str | None | Unset, data)

        measure = _parse_measure(d.pop("measure", UNSET))

        def _parse_cost_basis(data: object) -> CostBasis | str | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(CostBasis | str | None | Unset, data)

        cost_basis = _parse_cost_basis(d.pop("costBasis", UNSET))

        def _parse_shift_bins(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        shift_bins = _parse_shift_bins(d.pop("shiftBins", UNSET))

        def _parse_business_metric_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        business_metric_id = _parse_business_metric_id(d.pop("businessMetricId", UNSET))

        def _parse_label_filter(
            data: object,
        ) -> list[UnitCostLabelConditionRequest] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                label_filter_type_0 = []
                _label_filter_type_0 = data
                for label_filter_type_0_item_data in _label_filter_type_0:
                    label_filter_type_0_item = UnitCostLabelConditionRequest.from_dict(
                        label_filter_type_0_item_data
                    )

                    label_filter_type_0.append(label_filter_type_0_item)

                return label_filter_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UnitCostLabelConditionRequest] | None | Unset, data)

        label_filter = _parse_label_filter(d.pop("labelFilter", UNSET))

        def _parse_budget_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        budget_id = _parse_budget_id(d.pop("budgetId", UNSET))

        cost_report_series_request = cls(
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

        return cost_report_series_request
