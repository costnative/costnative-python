from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_day, sent_instant, sent_object
from ..models.note_category import NoteCategory
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.note_context_entry import NoteContextEntry


T = TypeVar("T", bound="CreateNoteRequest")


@_attrs_define
class CreateNoteRequest:
    """
    Attributes:
        workspace_id (str): The workspace to create the note in.
        text (str): What the note says. At most 1,000 characters, not counting surrounding spaces.
        start_date (datetime.date | None | Unset): The day the note is on, on the workspace's calendar, or the first of
            them when it has an `end_date`. A note names exactly one of this and `occurred_at`.
        cost_report_ids (list[str] | None | Unset): The cost reports the note is on, all of the same workspace. Left out
            or null, it is on the whole workspace, so it shows on every cost report, as a deploy or an incident does. From 1
            to 10.
        tags (list[str] | None | Unset): Words to find the note by, kept in lower case. One named twice, whatever its
            case, is refused. Each has 1 to 40 letters, digits or `-_.:/`. At most 10.
        url (None | str | Unset): An https link to read more, such as the pipeline run. Costnative never opens it.
            Spaces around it are removed. At most 2,048 characters.
        context (list[NoteContextEntry] | None | Unset): Further facts as keys and values, such as a commit or an
            environment, without spaces around them, each key once whatever its case. At most 10.
        occurred_at (datetime.datetime | None | Unset): When what the note records happened. The note is then on that
            day in the workspace's time zone. A note names exactly one of this and `start_date`.
        filter_ (None | str | Unset): Which cost a note on the whole workspace is about, as CQL such as `costs.provider
            = 'aws'` or as the cost filter document. It takes up to 5 conditions, all of which must hold, each naming up to
            10 values of the provider, the service, the account, a tag or a virtual tag, by `=` or `IN`. Left out, it is
            about all of the workspace's cost.
        category (None | NoteCategory | str | Unset): What the note is about: `business`, `technical` or `provider`.
            Left out, it has no category.
        end_date (datetime.date | None | Unset): The last day it goes on, itself included, from the note's own day to 90
            days after it. On the whole workspace it keeps the alerts it covers quiet until then, which takes the right to
            manage alerts (`manageCostAlerts`) and to see all of that cost. Left out, the note is about its one day.
        is_resolved (bool | Unset): Whether the note is created resolved, so it is not among the open ones and keeps no
            alert quiet. Left out, it is `false`. Default: False.
    """

    workspace_id: str
    text: str
    start_date: datetime.date | None | Unset = UNSET
    cost_report_ids: list[str] | None | Unset = UNSET
    tags: list[str] | None | Unset = UNSET
    url: None | str | Unset = UNSET
    context: list[NoteContextEntry] | None | Unset = UNSET
    occurred_at: datetime.datetime | None | Unset = UNSET
    filter_: None | str | Unset = UNSET
    category: None | NoteCategory | str | Unset = UNSET
    end_date: datetime.date | None | Unset = UNSET
    is_resolved: bool | Unset = False

    def to_dict(self) -> dict[str, Any]:
        workspace_id = self.workspace_id

        text = self.text

        start_date: None | str | Unset
        if isinstance(self.start_date, Unset):
            start_date = UNSET
        elif isinstance(self.start_date, datetime.date):
            start_date = sent_day("start_date", self.start_date)

        else:
            start_date = self.start_date

        cost_report_ids: list[str] | None | Unset
        if isinstance(self.cost_report_ids, Unset):
            cost_report_ids = UNSET
        elif isinstance(self.cost_report_ids, list):
            cost_report_ids = self.cost_report_ids

        else:
            cost_report_ids = self.cost_report_ids

        tags: list[str] | None | Unset
        if isinstance(self.tags, Unset):
            tags = UNSET
        elif isinstance(self.tags, list):
            tags = self.tags

        else:
            tags = self.tags

        url: None | str | Unset
        if isinstance(self.url, Unset):
            url = UNSET
        else:
            url = self.url

        context: list[dict[str, Any]] | None | Unset
        if isinstance(self.context, Unset):
            context = UNSET
        elif isinstance(self.context, list):
            context = []
            for context_type_0_item_data in self.context:
                context_type_0_item = sent_object(
                    "context_type_0_item_data", context_type_0_item_data
                )

                context.append(context_type_0_item)

        else:
            context = self.context

        occurred_at: None | str | Unset
        if isinstance(self.occurred_at, Unset):
            occurred_at = UNSET
        elif isinstance(self.occurred_at, datetime.datetime):
            occurred_at = sent_instant("occurred_at", self.occurred_at)

        else:
            occurred_at = self.occurred_at

        filter_: None | str | Unset
        if isinstance(self.filter_, Unset):
            filter_ = UNSET
        else:
            filter_ = self.filter_

        category: None | str | Unset
        if isinstance(self.category, Unset):
            category = UNSET
        else:
            category = self.category

        end_date: None | str | Unset
        if isinstance(self.end_date, Unset):
            end_date = UNSET
        elif isinstance(self.end_date, datetime.date):
            end_date = sent_day("end_date", self.end_date)

        else:
            end_date = self.end_date

        is_resolved = self.is_resolved

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "workspaceId": workspace_id,
                "text": text,
            }
        )
        if start_date is not UNSET:
            field_dict["startDate"] = start_date
        if cost_report_ids is not UNSET:
            field_dict["costReportIds"] = cost_report_ids
        if tags is not UNSET:
            field_dict["tags"] = tags
        if url is not UNSET:
            field_dict["url"] = url
        if context is not UNSET:
            field_dict["context"] = context
        if occurred_at is not UNSET:
            field_dict["occurredAt"] = occurred_at
        if filter_ is not UNSET:
            field_dict["filter"] = filter_
        if category is not UNSET:
            field_dict["category"] = category
        if end_date is not UNSET:
            field_dict["endDate"] = end_date
        if is_resolved is not UNSET:
            field_dict["isResolved"] = is_resolved

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.note_context_entry import NoteContextEntry

        d = dict(src_dict)
        workspace_id = d.pop("workspaceId")

        text = d.pop("text")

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

        def _parse_cost_report_ids(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                cost_report_ids_type_0 = cast(list[str], data)

                return cost_report_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        cost_report_ids = _parse_cost_report_ids(d.pop("costReportIds", UNSET))

        def _parse_tags(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                tags_type_0 = cast(list[str], data)

                return tags_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        tags = _parse_tags(d.pop("tags", UNSET))

        def _parse_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        url = _parse_url(d.pop("url", UNSET))

        def _parse_context(data: object) -> list[NoteContextEntry] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                context_type_0 = []
                _context_type_0 = data
                for context_type_0_item_data in _context_type_0:
                    context_type_0_item = NoteContextEntry.from_dict(
                        context_type_0_item_data
                    )

                    context_type_0.append(context_type_0_item)

                return context_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[NoteContextEntry] | None | Unset, data)

        context = _parse_context(d.pop("context", UNSET))

        def _parse_occurred_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                occurred_at_type_0 = datetime.datetime.fromisoformat(data)

                return occurred_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        occurred_at = _parse_occurred_at(d.pop("occurredAt", UNSET))

        def _parse_filter_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        filter_ = _parse_filter_(d.pop("filter", UNSET))

        def _parse_category(data: object) -> None | NoteCategory | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | NoteCategory | str | Unset, data)

        category = _parse_category(d.pop("category", UNSET))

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

        is_resolved = d.pop("isResolved", UNSET)

        create_note_request = cls(
            workspace_id=workspace_id,
            text=text,
            start_date=start_date,
            cost_report_ids=cost_report_ids,
            tags=tags,
            url=url,
            context=context,
            occurred_at=occurred_at,
            filter_=filter_,
            category=category,
            end_date=end_date,
            is_resolved=is_resolved,
        )

        return create_note_request
