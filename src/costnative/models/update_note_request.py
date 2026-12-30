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


T = TypeVar("T", bound="UpdateNoteRequest")


@_attrs_define
class UpdateNoteRequest:
    """
    Attributes:
        start_date (datetime.date | Unset): The day the note is on, on the workspace's calendar, or the first of them
            when it has an `end_date`. A day other than that of the `occurred_at` it has removes that time. Refused beside a
            new `occurred_at`. Left out, it stays as it is.
        text (str | Unset): What the note says. Left out, it stays as it is. At most 1,000 characters, not counting
            surrounding spaces.
        cost_report_ids (list[str] | None | Unset): Replaces the cost reports the note is on, all of the same workspace.
            Null puts it on the whole workspace, so it shows on every cost report. Left out, it stays where it is. From 1 to
            10.
        tags (list[str] | Unset): Replaces the words to find the note by, kept in lower case. One named twice, whatever
            its case, is refused. Each has 1 to 40 letters, digits or `-_.:/`. An empty list removes them all. Left out,
            they stay as they are. At most 10.
        url (None | str | Unset): An https link to read more, such as the pipeline run. Costnative never opens it. Null
            removes it. Left out, it stays as it is. Spaces around it are removed. At most 2,048 characters.
        context (list[NoteContextEntry] | Unset): Replaces the further facts as keys and values, such as a commit or an
            environment, without spaces around them, each key once whatever its case. An empty list removes them all. Left
            out, they stay as they are. At most 10.
        occurred_at (datetime.datetime | None | Unset): When what the note records happened. The note is then on that
            day in the workspace's time zone. Null removes the time and leaves the day. Refused beside a new `start_date`.
            Left out, it stays as it is unless `start_date` moves the note to another day.
        filter_ (None | str | Unset): Which cost a note on the whole workspace is about, as CQL such as `costs.provider
            = 'aws'` or as the cost filter document. It takes up to 5 conditions, all of which must hold, each naming up to
            10 values of the provider, the service, the account, a tag or a virtual tag, by `=` or `IN`. Null makes it about
            all of the workspace's cost. Left out, it stays as it is, and is removed when `cost_report_ids` names cost
            reports.
        category (None | NoteCategory | str | Unset): What the note is about: `business`, `technical` or `provider`.
            Null removes it. Left out, it stays as it is.
        end_date (datetime.date | None | Unset): The last day it goes on, itself included, from the note's own day to 90
            days after it. On the whole workspace it keeps the alerts it covers quiet until then, which takes the right to
            manage alerts (`manageCostAlerts`) and to see all of that cost. Null makes the note about its one day. Left out,
            it stays as it is, and a `start_date` it no longer fits is refused.
        is_resolved (bool | Unset): Whether the note is resolved, which hides it from the list of open ones. It is the
            only field that can change on a note of a budget or cost alert. Left out, it stays as it is.
    """

    start_date: datetime.date | Unset = UNSET
    text: str | Unset = UNSET
    cost_report_ids: list[str] | None | Unset = UNSET
    tags: list[str] | Unset = UNSET
    url: None | str | Unset = UNSET
    context: list[NoteContextEntry] | Unset = UNSET
    occurred_at: datetime.datetime | None | Unset = UNSET
    filter_: None | str | Unset = UNSET
    category: None | NoteCategory | str | Unset = UNSET
    end_date: datetime.date | None | Unset = UNSET
    is_resolved: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        start_date: str | Unset = UNSET
        if not isinstance(self.start_date, Unset):
            start_date = sent_day("start_date", self.start_date)

        text = self.text

        cost_report_ids: list[str] | None | Unset
        if isinstance(self.cost_report_ids, Unset):
            cost_report_ids = UNSET
        elif isinstance(self.cost_report_ids, list):
            cost_report_ids = self.cost_report_ids

        else:
            cost_report_ids = self.cost_report_ids

        tags: list[str] | Unset = UNSET
        if not isinstance(self.tags, Unset):
            tags = self.tags

        url: None | str | Unset
        if isinstance(self.url, Unset):
            url = UNSET
        else:
            url = self.url

        context: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.context, Unset):
            context = []
            for context_item_data in self.context:
                context_item = sent_object("context_item_data", context_item_data)

                context.append(context_item)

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

        field_dict.update({})
        if start_date is not UNSET:
            field_dict["startDate"] = start_date
        if text is not UNSET:
            field_dict["text"] = text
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
        _start_date = d.pop("startDate", UNSET)
        start_date: datetime.date | Unset
        if isinstance(_start_date, Unset):
            start_date = UNSET
        else:
            start_date = datetime.date.fromisoformat(_start_date)

        text = d.pop("text", UNSET)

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

        tags = cast(list[str], d.pop("tags", UNSET))

        def _parse_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        url = _parse_url(d.pop("url", UNSET))

        _context = d.pop("context", UNSET)
        context: list[NoteContextEntry] | Unset = UNSET
        if _context is not UNSET:
            context = []
            for context_item_data in _context:
                context_item = NoteContextEntry.from_dict(context_item_data)

                context.append(context_item)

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

        update_note_request = cls(
            start_date=start_date,
            text=text,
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

        return update_note_request
