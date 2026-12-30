from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._values import sent_day, sent_instant, sent_object
from ..models.chart_axis import ChartAxis
from ..models.chart_type import ChartType
from ..models.chart_values import ChartValues
from ..models.date_range import DateRange
from ..models.granularity import Granularity

if TYPE_CHECKING:
    from ..models.cost_report_calculation import CostReportCalculation
    from ..models.cost_report_settings import CostReportSettings
    from ..models.report_grouping import ReportGrouping


T = TypeVar("T", bound="CostReport")


@_attrs_define
class CostReport:
    """
    Attributes:
        id (str): The cost report's ID.
        workspace_id (str): The workspace the cost report is in.
        name (str): The cost report's name.
        folder_id (None | str): The folder that holds the cost report. Null when it is in no folder.
        filter_ (None | str): Which cost counts, as the cost filter document. Null when all of the workspace's cost
            does.
        saved_filter_id (None | str): The saved filter the report is read through, on top of its own filter. Null when
            there is none.
        group_by (list[ReportGrouping]): The dimensions the cost is split by, in order. Empty for a report that shows
            one total.
        date_range (DateRange | str): The window as a named range, such as `last30Days`, or `custom` for the days of
            `start_date` and `end_date`.
        start_date (datetime.date | None): The first day of a custom window. Null for a named window.
        end_date (datetime.date | None): The last day of a custom window, itself included. Null for a named window.
        chart_type (ChartType | str): How the report is drawn, such as `line`, `stackedBar` or `table`.
        chart_axis (ChartAxis | str): Whether the chart runs along time (`date`) or draws one bar per group (`group`).
        chart_values (ChartValues | str): What the chart draws: `amount`, or `percentOfTotal` for each group's share of
            its bin's total.
        granularity (Granularity | str): How the cost is split over time, such as `day` or `month`.
        settings (CostReportSettings): What the report counts and shows beside its window and groups.
        created_at (datetime.datetime): When the cost report was created.
        updated_at (datetime.datetime | None): When the cost report last changed. Null before the first change.
        is_built_in (bool): Whether it is All costs, the report every workspace starts with. It cannot be deleted and
            keeps its name, folder and filter.
        is_restricted (bool): Whether only those the cost report is shared with, the organization's Owners and its
            service tokens can open it.
        calculations (list[CostReportCalculation]): The workspace's calculations the report shows over its own cost, in
            the order of its headline figures. Empty when it shows none.
    """

    id: str
    workspace_id: str
    name: str
    folder_id: None | str
    filter_: None | str
    saved_filter_id: None | str
    group_by: list[ReportGrouping]
    date_range: DateRange | str
    start_date: datetime.date | None
    end_date: datetime.date | None
    chart_type: ChartType | str
    chart_axis: ChartAxis | str
    chart_values: ChartValues | str
    granularity: Granularity | str
    settings: CostReportSettings
    created_at: datetime.datetime
    updated_at: datetime.datetime | None
    is_built_in: bool
    is_restricted: bool
    calculations: list[CostReportCalculation]

    etag: str | None = _attrs_field(init=False, default=None, eq=False, repr=False)
    """The version this answer holds, for ``if_match``. ``None`` on one read from a list."""

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        workspace_id = self.workspace_id

        name = self.name

        folder_id: None | str
        folder_id = self.folder_id

        filter_: None | str
        filter_ = self.filter_

        saved_filter_id: None | str
        saved_filter_id = self.saved_filter_id

        group_by = []
        for group_by_item_data in self.group_by:
            group_by_item = sent_object("group_by_item_data", group_by_item_data)

            group_by.append(group_by_item)

        date_range = self.date_range

        start_date: None | str
        if isinstance(self.start_date, datetime.date):
            start_date = sent_day("start_date", self.start_date)

        else:
            start_date = self.start_date

        end_date: None | str
        if isinstance(self.end_date, datetime.date):
            end_date = sent_day("end_date", self.end_date)

        else:
            end_date = self.end_date

        chart_type = self.chart_type

        chart_axis = self.chart_axis

        chart_values = self.chart_values

        granularity = self.granularity

        settings = sent_object("settings", self.settings)

        created_at = sent_instant("created_at", self.created_at)

        updated_at: None | str
        if isinstance(self.updated_at, datetime.datetime):
            updated_at = sent_instant("updated_at", self.updated_at)

        else:
            updated_at = self.updated_at

        is_built_in = self.is_built_in

        is_restricted = self.is_restricted

        calculations = []
        for calculations_item_data in self.calculations:
            calculations_item = sent_object(
                "calculations_item_data", calculations_item_data
            )

            calculations.append(calculations_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "workspaceId": workspace_id,
                "name": name,
                "folderId": folder_id,
                "filter": filter_,
                "savedFilterId": saved_filter_id,
                "groupBy": group_by,
                "dateRange": date_range,
                "startDate": start_date,
                "endDate": end_date,
                "chartType": chart_type,
                "chartAxis": chart_axis,
                "chartValues": chart_values,
                "granularity": granularity,
                "settings": settings,
                "createdAt": created_at,
                "updatedAt": updated_at,
                "isBuiltIn": is_built_in,
                "isRestricted": is_restricted,
                "calculations": calculations,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.cost_report_calculation import CostReportCalculation
        from ..models.cost_report_settings import CostReportSettings
        from ..models.report_grouping import ReportGrouping

        d = dict(src_dict)
        id = d.pop("id")

        workspace_id = d.pop("workspaceId")

        name = d.pop("name")

        def _parse_folder_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        folder_id = _parse_folder_id(d.pop("folderId"))

        def _parse_filter_(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        filter_ = _parse_filter_(d.pop("filter"))

        def _parse_saved_filter_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        saved_filter_id = _parse_saved_filter_id(d.pop("savedFilterId"))

        group_by = []
        _group_by = d.pop("groupBy")
        for group_by_item_data in _group_by:
            group_by_item = ReportGrouping.from_dict(group_by_item_data)

            group_by.append(group_by_item)

        date_range = d.pop("dateRange")

        def _parse_start_date(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                start_date_type_0 = datetime.date.fromisoformat(data)

                return start_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        start_date = _parse_start_date(d.pop("startDate"))

        def _parse_end_date(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                end_date_type_0 = datetime.date.fromisoformat(data)

                return end_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        end_date = _parse_end_date(d.pop("endDate"))

        chart_type = d.pop("chartType")

        chart_axis = d.pop("chartAxis")

        chart_values = d.pop("chartValues")

        granularity = d.pop("granularity")

        settings = CostReportSettings.from_dict(d.pop("settings"))

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))

        def _parse_updated_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = datetime.datetime.fromisoformat(data)

                return updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        updated_at = _parse_updated_at(d.pop("updatedAt"))

        is_built_in = d.pop("isBuiltIn")

        is_restricted = d.pop("isRestricted")

        calculations = []
        _calculations = d.pop("calculations")
        for calculations_item_data in _calculations:
            calculations_item = CostReportCalculation.from_dict(calculations_item_data)

            calculations.append(calculations_item)

        cost_report = cls(
            id=id,
            workspace_id=workspace_id,
            name=name,
            folder_id=folder_id,
            filter_=filter_,
            saved_filter_id=saved_filter_id,
            group_by=group_by,
            date_range=date_range,
            start_date=start_date,
            end_date=end_date,
            chart_type=chart_type,
            chart_axis=chart_axis,
            chart_values=chart_values,
            granularity=granularity,
            settings=settings,
            created_at=created_at,
            updated_at=updated_at,
            is_built_in=is_built_in,
            is_restricted=is_restricted,
            calculations=calculations,
        )

        return cost_report
