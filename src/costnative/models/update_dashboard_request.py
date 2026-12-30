from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_day, sent_object
from ..models.comparison_mode import ComparisonMode
from ..models.cost_basis import CostBasis
from ..models.date_range import DateRange
from ..models.granularity import Granularity
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.report_grouping_request import ReportGroupingRequest


T = TypeVar("T", bound="UpdateDashboardRequest")


@_attrs_define
class UpdateDashboardRequest:
    """
    Attributes:
        name (str | Unset): The dashboard's name. Left out, it stays as it is. At most 200 characters.
        date_range (DateRange | str | Unset): The window every report widget is read over, as a named range such as
            `last30Days`, or `custom` for the days of `start_date` and `end_date`. A named range removes those days. Left
            out, it stays as it is.
        granularity (Granularity | str | Unset): How the cost is split over time, such as `day` or `month`. `hour` needs
            a window of at most 31 days within the last 62. Left out, it stays as it is.
        start_date (datetime.date | None | Unset): The first day of a custom window. A day is refused while the window
            is a named range, and null while it is `custom`. Left out, it stays as it is.
        end_date (datetime.date | None | Unset): The last day of a custom window, itself included. A day is refused
            while the window is a named range, and null while it is `custom`. Left out, it stays as it is.
        description (None | str | Unset): What the dashboard is for, in the words of whoever keeps it. Spaces around it
            are removed. Null or a blank one removes it. Left out, it stays as it is. At most 500 characters.
        tags (list[str] | Unset): The dashboard's labels, each at most 40 characters, in place of the ones it has.
            Spaces around one are removed, and labels that differ only in case are kept once, as first spelled. An empty
            list removes them all. Left out, they stay as they are. At most 10.
        owner_user_id (None | str | Unset): The member who looks after the dashboard, one who can view the workspace's
            dashboards. Null removes the owner. Left out, it stays as it is.
        comparison_mode (ComparisonMode | str | None | Unset): What every report widget compares with: `previousPeriod`,
            the period before, or `samePeriodLastYear`, the same days a year earlier. Null returns each report to its own
            comparison. Left out, it stays as it is. `none` and `custom` are refused.
        group_by (list[ReportGroupingRequest] | Unset): The dimensions a widget with `useDashboardGrouping` is split by,
            in order. An empty list returns each report to its own. Left out, they stay as they are. At most 4.
        cost_basis (CostBasis | str | None | Unset): Which cost every report widget counts: `billed`, `effective`,
            `list` or `contracted`. Null returns each report to its own. Left out, it stays as it is.
        filter_ (None | str | Unset): Which cost every report widget counts, as CQL such as `costs.provider = 'aws'` or
            as the cost filter document, on top of its report's own filter. Its conditions are joined with `AND` only, and
            its JSON document has at most 6,000 characters once URL-encoded. Null removes it. Left out, it stays as it is.
        folder_id (None | str | Unset): The folder to keep the dashboard in. Null takes it out of its folder. Left out,
            it stays as it is.
        saved_filter_id (None | str | Unset): The saved filter its cost reports are read through, on top of their own
            filters and `filter_`. Null removes it. Left out, it stays as it is.
    """

    name: str | Unset = UNSET
    date_range: DateRange | str | Unset = UNSET
    granularity: Granularity | str | Unset = UNSET
    start_date: datetime.date | None | Unset = UNSET
    end_date: datetime.date | None | Unset = UNSET
    description: None | str | Unset = UNSET
    tags: list[str] | Unset = UNSET
    owner_user_id: None | str | Unset = UNSET
    comparison_mode: ComparisonMode | str | None | Unset = UNSET
    group_by: list[ReportGroupingRequest] | Unset = UNSET
    cost_basis: CostBasis | str | None | Unset = UNSET
    filter_: None | str | Unset = UNSET
    folder_id: None | str | Unset = UNSET
    saved_filter_id: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        date_range = self.date_range

        granularity = self.granularity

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

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        tags: list[str] | Unset = UNSET
        if not isinstance(self.tags, Unset):
            tags = self.tags

        owner_user_id: None | str | Unset
        if isinstance(self.owner_user_id, Unset):
            owner_user_id = UNSET
        else:
            owner_user_id = self.owner_user_id

        comparison_mode: None | str | Unset
        if isinstance(self.comparison_mode, Unset):
            comparison_mode = UNSET
        else:
            comparison_mode = self.comparison_mode

        group_by: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.group_by, Unset):
            group_by = []
            for group_by_item_data in self.group_by:
                group_by_item = sent_object("group_by_item_data", group_by_item_data)

                group_by.append(group_by_item)

        cost_basis: None | str | Unset
        if isinstance(self.cost_basis, Unset):
            cost_basis = UNSET
        else:
            cost_basis = self.cost_basis

        filter_: None | str | Unset
        if isinstance(self.filter_, Unset):
            filter_ = UNSET
        else:
            filter_ = self.filter_

        folder_id: None | str | Unset
        if isinstance(self.folder_id, Unset):
            folder_id = UNSET
        else:
            folder_id = self.folder_id

        saved_filter_id: None | str | Unset
        if isinstance(self.saved_filter_id, Unset):
            saved_filter_id = UNSET
        else:
            saved_filter_id = self.saved_filter_id

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if date_range is not UNSET:
            field_dict["dateRange"] = date_range
        if granularity is not UNSET:
            field_dict["granularity"] = granularity
        if start_date is not UNSET:
            field_dict["startDate"] = start_date
        if end_date is not UNSET:
            field_dict["endDate"] = end_date
        if description is not UNSET:
            field_dict["description"] = description
        if tags is not UNSET:
            field_dict["tags"] = tags
        if owner_user_id is not UNSET:
            field_dict["ownerUserId"] = owner_user_id
        if comparison_mode is not UNSET:
            field_dict["comparisonMode"] = comparison_mode
        if group_by is not UNSET:
            field_dict["groupBy"] = group_by
        if cost_basis is not UNSET:
            field_dict["costBasis"] = cost_basis
        if filter_ is not UNSET:
            field_dict["filter"] = filter_
        if folder_id is not UNSET:
            field_dict["folderId"] = folder_id
        if saved_filter_id is not UNSET:
            field_dict["savedFilterId"] = saved_filter_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.report_grouping_request import ReportGroupingRequest

        d = dict(src_dict)
        name = d.pop("name", UNSET)

        date_range = d.pop("dateRange", UNSET)

        granularity = d.pop("granularity", UNSET)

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

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        tags = cast(list[str], d.pop("tags", UNSET))

        def _parse_owner_user_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        owner_user_id = _parse_owner_user_id(d.pop("ownerUserId", UNSET))

        def _parse_comparison_mode(data: object) -> ComparisonMode | str | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(ComparisonMode | str | None | Unset, data)

        comparison_mode = _parse_comparison_mode(d.pop("comparisonMode", UNSET))

        _group_by = d.pop("groupBy", UNSET)
        group_by: list[ReportGroupingRequest] | Unset = UNSET
        if _group_by is not UNSET:
            group_by = []
            for group_by_item_data in _group_by:
                group_by_item = ReportGroupingRequest.from_dict(group_by_item_data)

                group_by.append(group_by_item)

        def _parse_cost_basis(data: object) -> CostBasis | str | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(CostBasis | str | None | Unset, data)

        cost_basis = _parse_cost_basis(d.pop("costBasis", UNSET))

        def _parse_filter_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        filter_ = _parse_filter_(d.pop("filter", UNSET))

        def _parse_folder_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        folder_id = _parse_folder_id(d.pop("folderId", UNSET))

        def _parse_saved_filter_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        saved_filter_id = _parse_saved_filter_id(d.pop("savedFilterId", UNSET))

        update_dashboard_request = cls(
            name=name,
            date_range=date_range,
            granularity=granularity,
            start_date=start_date,
            end_date=end_date,
            description=description,
            tags=tags,
            owner_user_id=owner_user_id,
            comparison_mode=comparison_mode,
            group_by=group_by,
            cost_basis=cost_basis,
            filter_=filter_,
            folder_id=folder_id,
            saved_filter_id=saved_filter_id,
        )

        return update_dashboard_request
