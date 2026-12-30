from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_day, sent_object

if TYPE_CHECKING:
    from ..models.big_query_job_project import BigQueryJobProject
    from ..models.big_query_job_total import BigQueryJobTotal
    from ..models.currency_amount import CurrencyAmount


T = TypeVar("T", bound="BigQueryJobPageMeta")


@_attrs_define
class BigQueryJobPageMeta:
    """
    Attributes:
        workspace_id (str): The workspace read.
        start_date (datetime.date): The first day of the window.
        end_date (datetime.date): The last day of the window, itself included.
        group_by (None | str): The label the jobs are grouped by, as `group_by` takes it, such as `label:node_id`. Null
            when each row is one job.
        currency (None | str): The currency of the amounts, as an ISO 4217 code. Null when the window holds more than
            one currency and the workspace converts none. No figure is given then.
        is_truncated (bool): Whether the window holds more than the 500 rows the pages list. The totals count them too.
        total (BigQueryJobTotal): All jobs of the window together.
        failed_or_stopped (BigQueryJobTotal): The jobs that failed or were stopped, which cost what they had used by
            then.
        unmatched_cost (None | str): The query cost on the bill that no job here explains. Null when it is not known.
        unconverted (list[CurrencyAmount]): The cost in other billing currencies that no exchange rate converts, by
            currency. No other figure counts it.
        projects (list[BigQueryJobProject]): How the last read of each project's jobs went. Empty when no project's jobs
            are read.
        history_start_date (datetime.date | None): The first day the plan lets you read, when the window began before
            it. Null when the whole window was read.
    """

    workspace_id: str
    start_date: datetime.date
    end_date: datetime.date
    group_by: None | str
    currency: None | str
    is_truncated: bool
    total: BigQueryJobTotal
    failed_or_stopped: BigQueryJobTotal
    unmatched_cost: None | str
    unconverted: list[CurrencyAmount]
    projects: list[BigQueryJobProject]
    history_start_date: datetime.date | None

    def to_dict(self) -> dict[str, Any]:
        workspace_id = self.workspace_id

        start_date = sent_day("start_date", self.start_date)

        end_date = sent_day("end_date", self.end_date)

        group_by: None | str
        group_by = self.group_by

        currency: None | str
        currency = self.currency

        is_truncated = self.is_truncated

        total = sent_object("total", self.total)

        failed_or_stopped = sent_object("failed_or_stopped", self.failed_or_stopped)

        unmatched_cost: None | str
        unmatched_cost = self.unmatched_cost

        unconverted = []
        for unconverted_item_data in self.unconverted:
            unconverted_item = sent_object(
                "unconverted_item_data", unconverted_item_data
            )

            unconverted.append(unconverted_item)

        projects = []
        for projects_item_data in self.projects:
            projects_item = sent_object("projects_item_data", projects_item_data)

            projects.append(projects_item)

        history_start_date: None | str
        if isinstance(self.history_start_date, datetime.date):
            history_start_date = sent_day("history_start_date", self.history_start_date)

        else:
            history_start_date = self.history_start_date

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "workspaceId": workspace_id,
                "startDate": start_date,
                "endDate": end_date,
                "groupBy": group_by,
                "currency": currency,
                "isTruncated": is_truncated,
                "total": total,
                "failedOrStopped": failed_or_stopped,
                "unmatchedCost": unmatched_cost,
                "unconverted": unconverted,
                "projects": projects,
                "historyStartDate": history_start_date,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.big_query_job_project import BigQueryJobProject
        from ..models.big_query_job_total import BigQueryJobTotal
        from ..models.currency_amount import CurrencyAmount

        d = dict(src_dict)
        workspace_id = d.pop("workspaceId")

        start_date = datetime.date.fromisoformat(d.pop("startDate"))

        end_date = datetime.date.fromisoformat(d.pop("endDate"))

        def _parse_group_by(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        group_by = _parse_group_by(d.pop("groupBy"))

        def _parse_currency(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        currency = _parse_currency(d.pop("currency"))

        is_truncated = d.pop("isTruncated")

        total = BigQueryJobTotal.from_dict(d.pop("total"))

        failed_or_stopped = BigQueryJobTotal.from_dict(d.pop("failedOrStopped"))

        def _parse_unmatched_cost(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        unmatched_cost = _parse_unmatched_cost(d.pop("unmatchedCost"))

        unconverted = []
        _unconverted = d.pop("unconverted")
        for unconverted_item_data in _unconverted:
            unconverted_item = CurrencyAmount.from_dict(unconverted_item_data)

            unconverted.append(unconverted_item)

        projects = []
        _projects = d.pop("projects")
        for projects_item_data in _projects:
            projects_item = BigQueryJobProject.from_dict(projects_item_data)

            projects.append(projects_item)

        def _parse_history_start_date(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                history_start_date_type_0 = datetime.date.fromisoformat(data)

                return history_start_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        history_start_date = _parse_history_start_date(d.pop("historyStartDate"))

        big_query_job_page_meta = cls(
            workspace_id=workspace_id,
            start_date=start_date,
            end_date=end_date,
            group_by=group_by,
            currency=currency,
            is_truncated=is_truncated,
            total=total,
            failed_or_stopped=failed_or_stopped,
            unmatched_cost=unmatched_cost,
            unconverted=unconverted,
            projects=projects,
            history_start_date=history_start_date,
        )

        return big_query_job_page_meta
