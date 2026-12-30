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
    from ..models.cost_report_settings_request import CostReportSettingsRequest
    from ..models.report_grouping_request import ReportGroupingRequest


T = TypeVar("T", bound="CreateCostReportRequest")


@_attrs_define
class CreateCostReportRequest:
    """
    Attributes:
        workspace_id (str): The workspace to create the cost report in.
        name (str): The cost report's name. At most 200 characters.
        folder_id (None | str | Unset): The folder to keep the cost report in. Left out, it is in no folder.
        filter_ (None | str | Unset): Which cost counts, as CQL such as `costs.provider = 'aws'` or as the cost filter
            document. Left out, all of the workspace's cost does.
        group_by (list[ReportGroupingRequest] | None | Unset): The dimensions the cost is split by, in order. Left out,
            it is split by `serviceName`, and an empty list shows one total. At most 4.
        date_range (DateRange | str | None | Unset): The window as a named range, such as `last30Days`, or `custom` for
            the days of `start_date` and `end_date`. Left out, it is the workspace's default window.
        start_date (datetime.date | None | Unset): The first day of a custom window. Required with `custom`, refused
            with a named window.
        end_date (datetime.date | None | Unset): The last day of a custom window, itself included. Required with
            `custom`, refused with a named window. Not before `start_date`, and at most 2100-12-31.
        chart_type (ChartType | str | Unset): How the report is drawn, such as `line`, `stackedBar` or `table`.
            `waterfall` needs a comparison. Left out, it is `stackedBar`. Default: 'stackedBar'.
        chart_axis (ChartAxis | str | Unset): Whether the chart runs along time (`date`) or draws one bar per group
            (`group`). `group` needs a `bar` or `stackedBar` chart, a grouping and any bin but `cumulative`. Left out, it is
            `date`. Default: 'date'.
        chart_values (ChartValues | str | Unset): What the chart draws: `amount`, or `percentOfTotal` for each group's
            share of its bin's total. A chart that cannot draw shares draws amounts. Left out, it is `amount`. Default:
            'amount'.
        granularity (Granularity | str | None | Unset): How the cost is split over time, such as `day` or `month`.
            `hour` needs a window of at most 31 days within the last 62, and so does the window compared with. It has no
            forecast, so a forecast that is only the workspace's default is turned off. Left out, it is the workspace's
            default, or `day` where a count, a unit cost, the group axis or a drawn calculation rules out a running total,
            and where the window rules out `hour`. A formula, a shifted series or a budget series needs a bin other than
            `cumulative`.
        settings (CostReportSettingsRequest | None | Unset): What the report counts and shows beside its window and
            groups. A setting left out takes the workspace's default.
        saved_filter_id (None | str | Unset): The saved filter the report is read through, on top of its own filter and
            its folders'. A later change to the saved filter changes the report too.
        calculations (list[CostReportCalculationRequest] | None | Unset): The workspace's calculations the report shows
            over its own cost, in the order of its headline figures. Each is listed once. At most one is drawn on the chart,
            and none beside a unit cost, a formula or a series on the right axis, or in a `cumulative` bin. The right axis
            takes every series but a budget or a `cost` series that measures `cost`, both beside a report that measures
            `cost`. At most 5.
    """

    workspace_id: str
    name: str
    folder_id: None | str | Unset = UNSET
    filter_: None | str | Unset = UNSET
    group_by: list[ReportGroupingRequest] | None | Unset = UNSET
    date_range: DateRange | str | None | Unset = UNSET
    start_date: datetime.date | None | Unset = UNSET
    end_date: datetime.date | None | Unset = UNSET
    chart_type: ChartType | str | Unset = "stackedBar"
    chart_axis: ChartAxis | str | Unset = "date"
    chart_values: ChartValues | str | Unset = "amount"
    granularity: Granularity | str | None | Unset = UNSET
    settings: CostReportSettingsRequest | None | Unset = UNSET
    saved_filter_id: None | str | Unset = UNSET
    calculations: list[CostReportCalculationRequest] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.cost_report_settings_request import CostReportSettingsRequest

        workspace_id = self.workspace_id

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

        group_by: list[dict[str, Any]] | None | Unset
        if isinstance(self.group_by, Unset):
            group_by = UNSET
        elif isinstance(self.group_by, list):
            group_by = []
            for group_by_type_0_item_data in self.group_by:
                group_by_type_0_item = sent_object(
                    "group_by_type_0_item_data", group_by_type_0_item_data
                )

                group_by.append(group_by_type_0_item)

        else:
            group_by = self.group_by

        date_range: None | str | Unset
        if isinstance(self.date_range, Unset):
            date_range = UNSET
        else:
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

        granularity: None | str | Unset
        if isinstance(self.granularity, Unset):
            granularity = UNSET
        else:
            granularity = self.granularity

        settings: dict[str, Any] | None | Unset
        if isinstance(self.settings, Unset):
            settings = UNSET
        elif isinstance(self.settings, (CostReportSettingsRequest, Mapping)):
            settings = sent_object("settings", self.settings)

        else:
            settings = self.settings

        saved_filter_id: None | str | Unset
        if isinstance(self.saved_filter_id, Unset):
            saved_filter_id = UNSET
        else:
            saved_filter_id = self.saved_filter_id

        calculations: list[dict[str, Any]] | None | Unset
        if isinstance(self.calculations, Unset):
            calculations = UNSET
        elif isinstance(self.calculations, list):
            calculations = []
            for calculations_type_0_item_data in self.calculations:
                calculations_type_0_item = sent_object(
                    "calculations_type_0_item_data", calculations_type_0_item_data
                )

                calculations.append(calculations_type_0_item)

        else:
            calculations = self.calculations

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "workspaceId": workspace_id,
                "name": name,
            }
        )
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
        from ..models.cost_report_settings_request import CostReportSettingsRequest
        from ..models.report_grouping_request import ReportGroupingRequest

        d = dict(src_dict)
        workspace_id = d.pop("workspaceId")

        name = d.pop("name")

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

        def _parse_group_by(data: object) -> list[ReportGroupingRequest] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                group_by_type_0 = []
                _group_by_type_0 = data
                for group_by_type_0_item_data in _group_by_type_0:
                    group_by_type_0_item = ReportGroupingRequest.from_dict(
                        group_by_type_0_item_data
                    )

                    group_by_type_0.append(group_by_type_0_item)

                return group_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ReportGroupingRequest] | None | Unset, data)

        group_by = _parse_group_by(d.pop("groupBy", UNSET))

        def _parse_date_range(data: object) -> DateRange | str | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(DateRange | str | None | Unset, data)

        date_range = _parse_date_range(d.pop("dateRange", UNSET))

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

        def _parse_granularity(data: object) -> Granularity | str | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Granularity | str | None | Unset, data)

        granularity = _parse_granularity(d.pop("granularity", UNSET))

        def _parse_settings(data: object) -> CostReportSettingsRequest | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                settings_type_0 = CostReportSettingsRequest.from_dict(data)

                return settings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CostReportSettingsRequest | None | Unset, data)

        settings = _parse_settings(d.pop("settings", UNSET))

        def _parse_saved_filter_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        saved_filter_id = _parse_saved_filter_id(d.pop("savedFilterId", UNSET))

        def _parse_calculations(
            data: object,
        ) -> list[CostReportCalculationRequest] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                calculations_type_0 = []
                _calculations_type_0 = data
                for calculations_type_0_item_data in _calculations_type_0:
                    calculations_type_0_item = CostReportCalculationRequest.from_dict(
                        calculations_type_0_item_data
                    )

                    calculations_type_0.append(calculations_type_0_item)

                return calculations_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[CostReportCalculationRequest] | None | Unset, data)

        calculations = _parse_calculations(d.pop("calculations", UNSET))

        create_cost_report_request = cls(
            workspace_id=workspace_id,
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

        return create_cost_report_request
