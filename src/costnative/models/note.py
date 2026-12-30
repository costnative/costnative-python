from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._values import sent_day, sent_instant, sent_object
from ..models.budget_alert_basis import BudgetAlertBasis
from ..models.note_category import NoteCategory
from ..models.note_source import NoteSource

if TYPE_CHECKING:
    from ..models.note_context_entry import NoteContextEntry


T = TypeVar("T", bound="Note")


@_attrs_define
class Note:
    """
    Attributes:
        id (str): The note's ID.
        workspace_id (str): The workspace the note is in.
        start_date (datetime.date): The day the note is on, on the workspace's calendar, or the first of them when it
            has an `end_date`.
        source (NoteSource | str): Where it comes from: a member (`manual`), or a budget (`budgetAlert`) or cost alert
            (`costAlert`) as it fired.
        text (None | str): What the note says. Null for one of a budget or cost alert.
        category (None | NoteCategory | str): What the note is about: `business`, `technical` or `provider`. Null when
            it has no category.
        cost_report_ids (list[str] | None): The cost reports the note is on, without deleted ones. Null for one on the
            whole workspace, and empty once all of them are deleted.
        budget_id (None | str): The budget that fired, which may be deleted since. Null for any other source.
        cost_alert_id (None | str): The cost alert that fired, which may be deleted since. Null for any other source.
        source_name (None | str): The name the budget or cost alert had when it fired. Null for a note a member wrote.
        threshold_percent (float | None): The threshold that fired, in percent of the budget. Null for any other source
            than a budget.
        threshold_basis (BudgetAlertBasis | str | None): What the threshold was compared with: the spend so far
            (`actual`) or the forecast (`forecast`). Null for any other source than a budget.
        created_by_user_id (None | str): The member who wrote the note. Null when a budget or cost alert left it, when
            an API token wrote it, or when the account is gone.
        is_resolved (bool): Whether the note is resolved.
        resolved_at (datetime.datetime | None): When the note was resolved. Null while it is open.
        resolved_by_user_id (None | str): The member who resolved it. Null while it is open, when no member did or the
            account is gone.
        created_at (datetime.datetime): When the note was created.
        updated_at (datetime.datetime | None): When the note last changed. Null before the first change.
        is_whole_workspace (bool): Whether the note is on the whole workspace, so it shows on every cost report and
            names none.
        tags (list[str]): Words to find the note by, in lower case. Empty when it has none.
        url (None | str): An https link to read more, such as the pipeline run. Null when it has none.
        context (list[NoteContextEntry]): Further facts as keys and values, such as a commit or an environment, in the
            order they were sent. Empty when it has none.
        occurred_at (datetime.datetime | None): When what the note records happened. Null when only the day is known.
        filter_ (None | str): Which cost a note on the whole workspace is about, as the cost filter document. Null when
            it is about all of the workspace's cost.
        end_date (datetime.date | None): The last day it goes on, itself included. Null when the note is about its one
            day.
        expected_cost_alert_id (None | str): The cost alert whose firing a member marked as expected with this note,
            which may be deleted since. The note keeps that alert quiet until its last day. Null for any other note.
    """

    id: str
    workspace_id: str
    start_date: datetime.date
    source: NoteSource | str
    text: None | str
    category: None | NoteCategory | str
    cost_report_ids: list[str] | None
    budget_id: None | str
    cost_alert_id: None | str
    source_name: None | str
    threshold_percent: float | None
    threshold_basis: BudgetAlertBasis | str | None
    created_by_user_id: None | str
    is_resolved: bool
    resolved_at: datetime.datetime | None
    resolved_by_user_id: None | str
    created_at: datetime.datetime
    updated_at: datetime.datetime | None
    is_whole_workspace: bool
    tags: list[str]
    url: None | str
    context: list[NoteContextEntry]
    occurred_at: datetime.datetime | None
    filter_: None | str
    end_date: datetime.date | None
    expected_cost_alert_id: None | str

    etag: str | None = _attrs_field(init=False, default=None, eq=False, repr=False)
    """The version this answer holds, for ``if_match``. ``None`` on one read from a list."""

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        workspace_id = self.workspace_id

        start_date = sent_day("start_date", self.start_date)

        source = self.source

        text: None | str
        text = self.text

        category: None | str
        category = self.category

        cost_report_ids: list[str] | None
        if isinstance(self.cost_report_ids, list):
            cost_report_ids = self.cost_report_ids

        else:
            cost_report_ids = self.cost_report_ids

        budget_id: None | str
        budget_id = self.budget_id

        cost_alert_id: None | str
        cost_alert_id = self.cost_alert_id

        source_name: None | str
        source_name = self.source_name

        threshold_percent: float | None
        threshold_percent = self.threshold_percent

        threshold_basis: None | str
        threshold_basis = self.threshold_basis

        created_by_user_id: None | str
        created_by_user_id = self.created_by_user_id

        is_resolved = self.is_resolved

        resolved_at: None | str
        if isinstance(self.resolved_at, datetime.datetime):
            resolved_at = sent_instant("resolved_at", self.resolved_at)

        else:
            resolved_at = self.resolved_at

        resolved_by_user_id: None | str
        resolved_by_user_id = self.resolved_by_user_id

        created_at = sent_instant("created_at", self.created_at)

        updated_at: None | str
        if isinstance(self.updated_at, datetime.datetime):
            updated_at = sent_instant("updated_at", self.updated_at)

        else:
            updated_at = self.updated_at

        is_whole_workspace = self.is_whole_workspace

        tags = self.tags

        url: None | str
        url = self.url

        context = []
        for context_item_data in self.context:
            context_item = sent_object("context_item_data", context_item_data)

            context.append(context_item)

        occurred_at: None | str
        if isinstance(self.occurred_at, datetime.datetime):
            occurred_at = sent_instant("occurred_at", self.occurred_at)

        else:
            occurred_at = self.occurred_at

        filter_: None | str
        filter_ = self.filter_

        end_date: None | str
        if isinstance(self.end_date, datetime.date):
            end_date = sent_day("end_date", self.end_date)

        else:
            end_date = self.end_date

        expected_cost_alert_id: None | str
        expected_cost_alert_id = self.expected_cost_alert_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "workspaceId": workspace_id,
                "startDate": start_date,
                "source": source,
                "text": text,
                "category": category,
                "costReportIds": cost_report_ids,
                "budgetId": budget_id,
                "costAlertId": cost_alert_id,
                "sourceName": source_name,
                "thresholdPercent": threshold_percent,
                "thresholdBasis": threshold_basis,
                "createdByUserId": created_by_user_id,
                "isResolved": is_resolved,
                "resolvedAt": resolved_at,
                "resolvedByUserId": resolved_by_user_id,
                "createdAt": created_at,
                "updatedAt": updated_at,
                "isWholeWorkspace": is_whole_workspace,
                "tags": tags,
                "url": url,
                "context": context,
                "occurredAt": occurred_at,
                "filter": filter_,
                "endDate": end_date,
                "expectedCostAlertId": expected_cost_alert_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.note_context_entry import NoteContextEntry

        d = dict(src_dict)
        id = d.pop("id")

        workspace_id = d.pop("workspaceId")

        start_date = datetime.date.fromisoformat(d.pop("startDate"))

        source = d.pop("source")

        def _parse_text(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        text = _parse_text(d.pop("text"))

        def _parse_category(data: object) -> None | NoteCategory | str:
            if data is None:
                return data
            return cast(None | NoteCategory | str, data)

        category = _parse_category(d.pop("category"))

        def _parse_cost_report_ids(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                cost_report_ids_type_0 = cast(list[str], data)

                return cost_report_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        cost_report_ids = _parse_cost_report_ids(d.pop("costReportIds"))

        def _parse_budget_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        budget_id = _parse_budget_id(d.pop("budgetId"))

        def _parse_cost_alert_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        cost_alert_id = _parse_cost_alert_id(d.pop("costAlertId"))

        def _parse_source_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        source_name = _parse_source_name(d.pop("sourceName"))

        def _parse_threshold_percent(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        threshold_percent = _parse_threshold_percent(d.pop("thresholdPercent"))

        def _parse_threshold_basis(data: object) -> BudgetAlertBasis | str | None:
            if data is None:
                return data
            return cast(BudgetAlertBasis | str | None, data)

        threshold_basis = _parse_threshold_basis(d.pop("thresholdBasis"))

        def _parse_created_by_user_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        created_by_user_id = _parse_created_by_user_id(d.pop("createdByUserId"))

        is_resolved = d.pop("isResolved")

        def _parse_resolved_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                resolved_at_type_0 = datetime.datetime.fromisoformat(data)

                return resolved_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        resolved_at = _parse_resolved_at(d.pop("resolvedAt"))

        def _parse_resolved_by_user_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        resolved_by_user_id = _parse_resolved_by_user_id(d.pop("resolvedByUserId"))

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

        is_whole_workspace = d.pop("isWholeWorkspace")

        tags = cast(list[str], d.pop("tags"))

        def _parse_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        url = _parse_url(d.pop("url"))

        context = []
        _context = d.pop("context")
        for context_item_data in _context:
            context_item = NoteContextEntry.from_dict(context_item_data)

            context.append(context_item)

        def _parse_occurred_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                occurred_at_type_0 = datetime.datetime.fromisoformat(data)

                return occurred_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        occurred_at = _parse_occurred_at(d.pop("occurredAt"))

        def _parse_filter_(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        filter_ = _parse_filter_(d.pop("filter"))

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

        def _parse_expected_cost_alert_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        expected_cost_alert_id = _parse_expected_cost_alert_id(
            d.pop("expectedCostAlertId")
        )

        note = cls(
            id=id,
            workspace_id=workspace_id,
            start_date=start_date,
            source=source,
            text=text,
            category=category,
            cost_report_ids=cost_report_ids,
            budget_id=budget_id,
            cost_alert_id=cost_alert_id,
            source_name=source_name,
            threshold_percent=threshold_percent,
            threshold_basis=threshold_basis,
            created_by_user_id=created_by_user_id,
            is_resolved=is_resolved,
            resolved_at=resolved_at,
            resolved_by_user_id=resolved_by_user_id,
            created_at=created_at,
            updated_at=updated_at,
            is_whole_workspace=is_whole_workspace,
            tags=tags,
            url=url,
            context=context,
            occurred_at=occurred_at,
            filter_=filter_,
            end_date=end_date,
            expected_cost_alert_id=expected_cost_alert_id,
        )

        return note
