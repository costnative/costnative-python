from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_day, sent_object
from ..models.chart_axis import ChartAxis
from ..models.chart_type import ChartType
from ..models.chart_values import ChartValues
from ..models.date_range import DateRange
from ..models.granularity import Granularity
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.cost_report_calculation_request import CostReportCalculationRequest
    from ..models.report_grouping_request import ReportGroupingRequest
    from ..models.update_cost_report_settings_request import (
        UpdateCostReportSettingsRequest,
    )


T = TypeVar("T", bound="UpdateCostReportRequest")


@_attrs_define
class UpdateCostReportRequest:
    """
    Attributes:
        name (str | Unset): The cost report's name. Left out, it stays as it is. From 1 to 200 characters.
        folder_id (None | str | Unset): The folder to keep the cost report in. Null takes it out of its folder. Left
            out, it stays as it is.
        filter_ (None | str | Unset): Which cost counts, as CQL such as `costs.provider = 'aws'` or as the cost filter
            document. Null removes it. Left out, it stays as it is.
        group_by (list[ReportGroupingRequest] | Unset): The dimensions the cost is split by, in order. An empty list
            shows one total. Left out, they stay as they are. At most 4.
        date_range (DateRange | str | Unset): The window as a named range, such as `last30Days`, or `custom` for the
            days of `start_date` and `end_date`. A named range removes those days. Left out, it stays as it is.
        start_date (datetime.date | None | Unset): The first day of a custom window. A day is refused while the window
            is a named range, and null while it is `custom`. Left out, it stays as it is.
        end_date (datetime.date | None | Unset): The last day of a custom window, itself included. A day is refused
            while the window is a named range, and null while it is `custom`. Not before `start_date`, and at most
            2100-12-31. Left out, it stays as it is.
        chart_type (ChartType | str | Unset): How the report is drawn, such as `line`, `stackedBar` or `table`.
            `waterfall` needs a comparison. Left out, it stays as it is.
        chart_axis (ChartAxis | str | Unset): Whether the chart runs along time (`date`) or draws one bar per group
            (`group`). `group` needs a `bar` or `stackedBar` chart, a grouping and any bin but `cumulative`. Left out, it
            stays as it is, or becomes `date` where the changed report cannot draw `group`.
        chart_values (ChartValues | str | Unset): What the chart draws: `amount`, or `percentOfTotal` for each group's
            share of its bin's total. A chart that cannot draw shares draws amounts. Left out, it stays as it is.
        granularity (Granularity | str | Unset): How the cost is split over time, such as `day` or `month`. `hour` needs
            a window of at most 31 days within the last 62, and so does the window compared with, and it turns off a
            forecast the request does not name. Left out, it stays as it is, or `cumulative` becomes `day` where a count, a
            unit cost, the group axis or a drawn calculation rules out a running total. A formula, a shifted series or a
            budget series needs a bin other than `cumulative`.
        settings (UpdateCostReportSettingsRequest | Unset): The settings to change. One left out stays as it is.
        saved_filter_id (None | str | Unset): The saved filter the report is read through, on top of its own filter and
            its folders'. A later change to the saved filter changes the report too. Null removes it. Left out, it stays as
            it is.
        calculations (list[CostReportCalculationRequest] | Unset): The workspace's calculations the report shows over
            its own cost, in the order of its headline figures. Each is listed once. At most one is drawn on the chart, and
            none beside a unit cost, a formula or a series on the right axis, or in a `cumulative` bin. The right axis takes
            every series but a budget or a `cost` series that measures `cost`, both beside a report that measures `cost`. An
            empty list removes them all. Left out, they stay as they are. At most 5.
    """

    name: str | Unset = UNSET
    folder_id: None | str | Unset = UNSET
    filter_: None | str | Unset = UNSET
    group_by: list[ReportGroupingRequest] | Unset = UNSET
    date_range: DateRange | str | Unset = UNSET
    start_date: datetime.date | None | Unset = UNSET
    end_date: datetime.date | None | Unset = UNSET
    chart_type: ChartType | str | Unset = UNSET
    chart_axis: ChartAxis | str | Unset = UNSET
    chart_values: ChartValues | str | Unset = UNSET
    granularity: Granularity | str | Unset = UNSET
    settings: UpdateCostReportSettingsRequest | Unset = UNSET
    saved_filter_id: None | str | Unset = UNSET
    calculations: list[CostReportCalculationRequest] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        folder_id: None | str | Unset
        if isinstance(self.folder_id, Unset):
            folder_id = UNSET
        else:
            folder_id = self.folder_id

        filter_: None | str | Unset
        if isinstance(self.filter_, Unset):
            filter_ = UNSET
        else:
            filter_ = self.filter_

        group_by: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.group_by, Unset):
            group_by = []
            for group_by_item_data in self.group_by:
                group_by_item = sent_object("group_by_item_data", group_by_item_data)

                group_by.append(group_by_item)

        date_range = self.date_range

        start_date: None | str | Unset
        if isinstance(self.start_date, Unset):
            start_date = UNSET
        elif isinstance(self.start_date, datetime.date):
            start_date = sent_day("start_date", self.start_date)

        else:
            start_date = self.start_date

        end_date: None | str | Unset
        if isinstance(self.end_date, Unset):
            end_date = UNSET
        elif isinstance(self.end_date, datetime.date):
            end_date = sent_day("end_date", self.end_date)

        else:
            end_date = self.end_date

        chart_type = self.chart_type

        chart_axis = self.chart_axis

        chart_values = self.chart_values

        granularity = self.granularity

        settings: dict[str, Any] | Unset = UNSET
        if not isinstance(self.settings, Unset):
            settings = sent_object("settings", self.settings)

        saved_filter_id: None | str | Unset
        if isinstance(self.saved_filter_id, Unset):
            saved_filter_id = UNSET
        else:
            saved_filter_id = self.saved_filter_id

        calculations: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.calculations, Unset):
            calculations = []
            for calculations_item_data in self.calculations:
                calculations_item = sent_object(
                    "calculations_item_data", calculations_item_data
                )

                calculations.append(calculations_item)

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if folder_id is not UNSET:
            field_dict["folderId"] = folder_id
        if filter_ is not UNSET:
            field_dict["filter"] = filter_
        if group_by is not UNSET:
            field_dict["groupBy"] = group_by
        if date_range is not UNSET:
            field_dict["dateRange"] = date_range
        if start_date is not UNSET:
            field_dict["startDate"] = start_date
        if end_date is not UNSET:
            field_dict["endDate"] = end_date
        if chart_type is not UNSET:
            field_dict["chartType"] = chart_type
        if chart_axis is not UNSET:
            field_dict["chartAxis"] = chart_axis
        if chart_values is not UNSET:
            field_dict["chartValues"] = chart_values
        if granularity is not UNSET:
            field_dict["granularity"] = granularity
        if settings is not UNSET:
            field_dict["settings"] = settings
        if saved_filter_id is not UNSET:
            field_dict["savedFilterId"] = saved_filter_id
        if calculations is not UNSET:
            field_dict["calculations"] = calculations

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.cost_report_calculation_request import (
            CostReportCalculationRequest,
        )
        from ..models.report_grouping_request import ReportGroupingRequest
        from ..models.update_cost_report_settings_request import (
            UpdateCostReportSettingsRequest,
        )

        d = dict(src_dict)
        name = d.pop("name", UNSET)

        def _parse_folder_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        folder_id = _parse_folder_id(d.pop("folderId", UNSET))

        def _parse_filter_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        filter_ = _parse_filter_(d.pop("filter", UNSET))

        _group_by = d.pop("groupBy", UNSET)
        group_by: list[ReportGroupingRequest] | Unset = UNSET
        if _group_by is not UNSET:
            group_by = []
            for group_by_item_data in _group_by:
                group_by_item = ReportGroupingRequest.from_dict(group_by_item_data)

                group_by.append(group_by_item)

        date_range = d.pop("dateRange", UNSET)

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

        def _parse_end_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                end_date_type_0 = datetime.date.fromisoformat(data)

                return end_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        end_date = _parse_end_date(d.pop("endDate", UNSET))

        chart_type = d.pop("chartType", UNSET)

        chart_axis = d.pop("chartAxis", UNSET)

        chart_values = d.pop("chartValues", UNSET)

        granularity = d.pop("granularity", UNSET)

        _settings = d.pop("settings", UNSET)
        settings: UpdateCostReportSettingsRequest | Unset
        if isinstance(_settings, Unset):
            settings = UNSET
        else:
            settings = UpdateCostReportSettingsRequest.from_dict(_settings)

        def _parse_saved_filter_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        saved_filter_id = _parse_saved_filter_id(d.pop("savedFilterId", UNSET))

        _calculations = d.pop("calculations", UNSET)
        calculations: list[CostReportCalculationRequest] | Unset = UNSET
        if _calculations is not UNSET:
            calculations = []
            for calculations_item_data in _calculations:
                calculations_item = CostReportCalculationRequest.from_dict(
                    calculations_item_data
                )

                calculations.append(calculations_item)

        update_cost_report_request = cls(
            name=name,
            folder_id=folder_id,
            filter_=filter_,
            group_by=group_by,
            date_range=date_range,
            start_date=start_date,
            end_date=end_date,
            chart_type=chart_type,
            chart_axis=chart_axis,
            chart_values=chart_values,
            granularity=granularity,
            settings=settings,
            saved_filter_id=saved_filter_id,
            calculations=calculations,
        )

        return update_cost_report_request
