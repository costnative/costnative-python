from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_day, sent_object
from ..models.commitment_grouping import CommitmentGrouping
from ..models.granularity import Granularity

if TYPE_CHECKING:
    from ..models.commitment_figures import CommitmentFigures
    from ..models.currency_amount import CurrencyAmount


T = TypeVar("T", bound="CommitmentCoverage")


@_attrs_define
class CommitmentCoverage:
    """
    Attributes:
        workspace_id (str): The workspace read.
        start_date (datetime.date): The first day of the window.
        end_date (datetime.date): The last day of the window, itself included.
        currency (None | str): The currency of the amounts, as an ISO 4217 code. Null when the window holds more than
            one currency and the workspace converts none.
        granularity (Granularity | str): How the figures are split over time, such as `day` or `month`.
        group_by (CommitmentGrouping | str): What each entry is for beside its provider, such as `region`. With
            `provider` it is the provider alone.
        series (list[CommitmentFigures]): The figures for each date, provider and group, oldest first.
        totals (list[CommitmentFigures]): The figures over the whole window for each provider and group, the largest
            group first, or by provider name when grouped by provider.
        omitted_group_count (int): How many of the smallest groups both lists leave out.
        history_start_date (datetime.date | None): The first day the plan lets you read, when the window began before
            it. Null when the whole window was read.
        unconverted (list[CurrencyAmount]): The cost in other billing currencies that no exchange rate converts, by
            currency. No other figure counts it.
    """

    workspace_id: str
    start_date: datetime.date
    end_date: datetime.date
    currency: None | str
    granularity: Granularity | str
    group_by: CommitmentGrouping | str
    series: list[CommitmentFigures]
    totals: list[CommitmentFigures]
    omitted_group_count: int
    history_start_date: datetime.date | None
    unconverted: list[CurrencyAmount]

    def to_dict(self) -> dict[str, Any]:
        workspace_id = self.workspace_id

        start_date = sent_day("start_date", self.start_date)

        end_date = sent_day("end_date", self.end_date)

        currency: None | str
        currency = self.currency

        granularity = self.granularity

        group_by = self.group_by

        series = []
        for series_item_data in self.series:
            series_item = sent_object("series_item_data", series_item_data)

            series.append(series_item)

        totals = []
        for totals_item_data in self.totals:
            totals_item = sent_object("totals_item_data", totals_item_data)

            totals.append(totals_item)

        omitted_group_count = self.omitted_group_count

        history_start_date: None | str
        if isinstance(self.history_start_date, datetime.date):
            history_start_date = sent_day("history_start_date", self.history_start_date)

        else:
            history_start_date = self.history_start_date

        unconverted = []
        for unconverted_item_data in self.unconverted:
            unconverted_item = sent_object(
                "unconverted_item_data", unconverted_item_data
            )

            unconverted.append(unconverted_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "workspaceId": workspace_id,
                "startDate": start_date,
                "endDate": end_date,
                "currency": currency,
                "granularity": granularity,
                "groupBy": group_by,
                "series": series,
                "totals": totals,
                "omittedGroupCount": omitted_group_count,
                "historyStartDate": history_start_date,
                "unconverted": unconverted,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.commitment_figures import CommitmentFigures
        from ..models.currency_amount import CurrencyAmount

        d = dict(src_dict)
        workspace_id = d.pop("workspaceId")

        start_date = datetime.date.fromisoformat(d.pop("startDate"))

        end_date = datetime.date.fromisoformat(d.pop("endDate"))

        def _parse_currency(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        currency = _parse_currency(d.pop("currency"))

        granularity = d.pop("granularity")

        group_by = d.pop("groupBy")

        series = []
        _series = d.pop("series")
        for series_item_data in _series:
            series_item = CommitmentFigures.from_dict(series_item_data)

            series.append(series_item)

        totals = []
        _totals = d.pop("totals")
        for totals_item_data in _totals:
            totals_item = CommitmentFigures.from_dict(totals_item_data)

            totals.append(totals_item)

        omitted_group_count = d.pop("omittedGroupCount")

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

        unconverted = []
        _unconverted = d.pop("unconverted")
        for unconverted_item_data in _unconverted:
            unconverted_item = CurrencyAmount.from_dict(unconverted_item_data)

            unconverted.append(unconverted_item)

        commitment_coverage = cls(
            workspace_id=workspace_id,
            start_date=start_date,
            end_date=end_date,
            currency=currency,
            granularity=granularity,
            group_by=group_by,
            series=series,
            totals=totals,
            omitted_group_count=omitted_group_count,
            history_start_date=history_start_date,
            unconverted=unconverted,
        )

        return commitment_coverage
