from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._values import sent_day, sent_instant, sent_object
from ..models.comparison_mode import ComparisonMode
from ..models.cost_basis import CostBasis
from ..models.date_range import DateRange
from ..models.granularity import Granularity

if TYPE_CHECKING:
    from ..models.dashboard_widget import DashboardWidget
    from ..models.report_grouping import ReportGrouping


T = TypeVar("T", bound="Dashboard")


@_attrs_define
class Dashboard:
    """
    Attributes:
        id (str): The dashboard's ID.
        workspace_id (str): The workspace the dashboard is in.
        name (str): The dashboard's name.
        is_restricted (bool): Whether only those the dashboard is shared with, the organization's Owners and its service
            tokens can open it.
        date_range (DateRange | str): The window every report widget is read over, as a named range such as
            `last30Days`, or `custom` for the days of `start_date` and `end_date`.
        granularity (Granularity | str): How the cost is split over time, such as `day` or `month`.
        start_date (datetime.date | None): The first day of a custom window. Null for a named window.
        end_date (datetime.date | None): The last day of a custom window, itself included. Null for a named window.
        saved_filter_id (None | str): The saved filter its cost reports are read through, on top of their own filters.
            Null when there is none.
        filter_ (None | str): Which cost every report widget counts, as the cost filter document, on top of its report's
            own filter. Null when it narrows nothing.
        description (None | str): What the dashboard is for, in the words of whoever keeps it. Null when it has none.
        tags (list[str]): The dashboard's labels. Empty when it has none.
        owner_user_id (None | str): The member who looks after the dashboard. Null when there is none or their account
            is gone.
        folder_id (None | str): The folder that holds the dashboard. Null when it is in no folder.
        comparison_mode (ComparisonMode | str | None): What every report widget compares with: `previousPeriod`, the
            period before, or `samePeriodLastYear`, the same days a year earlier. Null when each report keeps its own
            comparison.
        group_by (list[ReportGrouping]): The dimensions a widget with `useDashboardGrouping` is split by, in order.
            Empty when there are none.
        cost_basis (CostBasis | str | None): Which cost every report widget counts: `billed`, `effective`, `list` or
            `contracted`. Null when each report keeps its own.
        widgets (list[DashboardWidget]): The dashboard's widgets.
        created_at (datetime.datetime): When the dashboard was created.
        updated_at (datetime.datetime | None): When the dashboard last changed. A change to a widget does not count.
            Null before the first change.
    """

    id: str
    workspace_id: str
    name: str
    is_restricted: bool
    date_range: DateRange | str
    granularity: Granularity | str
    start_date: datetime.date | None
    end_date: datetime.date | None
    saved_filter_id: None | str
    filter_: None | str
    description: None | str
    tags: list[str]
    owner_user_id: None | str
    folder_id: None | str
    comparison_mode: ComparisonMode | str | None
    group_by: list[ReportGrouping]
    cost_basis: CostBasis | str | None
    widgets: list[DashboardWidget]
    created_at: datetime.datetime
    updated_at: datetime.datetime | None

    etag: str | None = _attrs_field(init=False, default=None, eq=False, repr=False)
    """The version this answer holds, for ``if_match``. ``None`` on one read from a list."""

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        workspace_id = self.workspace_id

        name = self.name

        is_restricted = self.is_restricted

        date_range = self.date_range

        granularity = self.granularity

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

        saved_filter_id: None | str
        saved_filter_id = self.saved_filter_id

        filter_: None | str
        filter_ = self.filter_

        description: None | str
        description = self.description

        tags = self.tags

        owner_user_id: None | str
        owner_user_id = self.owner_user_id

        folder_id: None | str
        folder_id = self.folder_id

        comparison_mode: None | str
        comparison_mode = self.comparison_mode

        group_by = []
        for group_by_item_data in self.group_by:
            group_by_item = sent_object("group_by_item_data", group_by_item_data)

            group_by.append(group_by_item)

        cost_basis: None | str
        cost_basis = self.cost_basis

        widgets = []
        for widgets_item_data in self.widgets:
            widgets_item = sent_object("widgets_item_data", widgets_item_data)

            widgets.append(widgets_item)

        created_at = sent_instant("created_at", self.created_at)

        updated_at: None | str
        if isinstance(self.updated_at, datetime.datetime):
            updated_at = sent_instant("updated_at", self.updated_at)

        else:
            updated_at = self.updated_at

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "workspaceId": workspace_id,
                "name": name,
                "isRestricted": is_restricted,
                "dateRange": date_range,
                "granularity": granularity,
                "startDate": start_date,
                "endDate": end_date,
                "savedFilterId": saved_filter_id,
                "filter": filter_,
                "description": description,
                "tags": tags,
                "ownerUserId": owner_user_id,
                "folderId": folder_id,
                "comparisonMode": comparison_mode,
                "groupBy": group_by,
                "costBasis": cost_basis,
                "widgets": widgets,
                "createdAt": created_at,
                "updatedAt": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.dashboard_widget import DashboardWidget
        from ..models.report_grouping import ReportGrouping

        d = dict(src_dict)
        id = d.pop("id")

        workspace_id = d.pop("workspaceId")

        name = d.pop("name")

        is_restricted = d.pop("isRestricted")

        date_range = d.pop("dateRange")

        granularity = d.pop("granularity")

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

        def _parse_saved_filter_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        saved_filter_id = _parse_saved_filter_id(d.pop("savedFilterId"))

        def _parse_filter_(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        filter_ = _parse_filter_(d.pop("filter"))

        def _parse_description(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        description = _parse_description(d.pop("description"))

        tags = cast(list[str], d.pop("tags"))

        def _parse_owner_user_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        owner_user_id = _parse_owner_user_id(d.pop("ownerUserId"))

        def _parse_folder_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        folder_id = _parse_folder_id(d.pop("folderId"))

        def _parse_comparison_mode(data: object) -> ComparisonMode | str | None:
            if data is None:
                return data
            return cast(ComparisonMode | str | None, data)

        comparison_mode = _parse_comparison_mode(d.pop("comparisonMode"))

        group_by = []
        _group_by = d.pop("groupBy")
        for group_by_item_data in _group_by:
            group_by_item = ReportGrouping.from_dict(group_by_item_data)

            group_by.append(group_by_item)

        def _parse_cost_basis(data: object) -> CostBasis | str | None:
            if data is None:
                return data
            return cast(CostBasis | str | None, data)

        cost_basis = _parse_cost_basis(d.pop("costBasis"))

        widgets = []
        _widgets = d.pop("widgets")
        for widgets_item_data in _widgets:
            widgets_item = DashboardWidget.from_dict(widgets_item_data)

            widgets.append(widgets_item)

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

        dashboard = cls(
            id=id,
            workspace_id=workspace_id,
            name=name,
            is_restricted=is_restricted,
            date_range=date_range,
            granularity=granularity,
            start_date=start_date,
            end_date=end_date,
            saved_filter_id=saved_filter_id,
            filter_=filter_,
            description=description,
            tags=tags,
            owner_user_id=owner_user_id,
            folder_id=folder_id,
            comparison_mode=comparison_mode,
            group_by=group_by,
            cost_basis=cost_basis,
            widgets=widgets,
            created_at=created_at,
            updated_at=updated_at,
        )

        return dashboard
