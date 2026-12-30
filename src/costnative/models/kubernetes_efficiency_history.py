from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_day, sent_object
from ..models.cost_basis import CostBasis
from ..models.granularity import Granularity

if TYPE_CHECKING:
    from ..models.currency_amount import CurrencyAmount
    from ..models.kubernetes_efficiency_point import KubernetesEfficiencyPoint


T = TypeVar("T", bound="KubernetesEfficiencyHistory")


@_attrs_define
class KubernetesEfficiencyHistory:
    """
    Attributes:
        workspace_id (str): The workspace read.
        start_date (datetime.date): The first day of the window.
        end_date (datetime.date): The last day of the window, itself included.
        cost_basis (CostBasis | str): Which cost the amounts count. It is always `effective`, with commitment purchases
            spread over the usage they cover.
        currency (None | str): The currency of the amounts, as an ISO 4217 code. Null when the window holds more than
            one currency and the workspace converts none.
        granularity (Granularity | str): How the figures are split over time, such as `day` or `month`.
        series (list[KubernetesEfficiencyPoint]): One point for each bin with Kubernetes cost, the oldest first. A bin
            no cluster reported in has none, which does not mean it cost nothing.
        history_start_date (datetime.date | None): The first day the plan lets you read, when the window began before
            it. Null when the whole window was read.
        unconverted (list[CurrencyAmount]): The cost in other billing currencies that no exchange rate converts, by
            currency. No other figure counts it.
    """

    workspace_id: str
    start_date: datetime.date
    end_date: datetime.date
    cost_basis: CostBasis | str
    currency: None | str
    granularity: Granularity | str
    series: list[KubernetesEfficiencyPoint]
    history_start_date: datetime.date | None
    unconverted: list[CurrencyAmount]

    def to_dict(self) -> dict[str, Any]:
        workspace_id = self.workspace_id

        start_date = sent_day("start_date", self.start_date)

        end_date = sent_day("end_date", self.end_date)

        cost_basis = self.cost_basis

        currency: None | str
        currency = self.currency

        granularity = self.granularity

        series = []
        for series_item_data in self.series:
            series_item = sent_object("series_item_data", series_item_data)

            series.append(series_item)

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
                "costBasis": cost_basis,
                "currency": currency,
                "granularity": granularity,
                "series": series,
                "historyStartDate": history_start_date,
                "unconverted": unconverted,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.currency_amount import CurrencyAmount
        from ..models.kubernetes_efficiency_point import KubernetesEfficiencyPoint

        d = dict(src_dict)
        workspace_id = d.pop("workspaceId")

        start_date = datetime.date.fromisoformat(d.pop("startDate"))

        end_date = datetime.date.fromisoformat(d.pop("endDate"))

        cost_basis = d.pop("costBasis")

        def _parse_currency(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        currency = _parse_currency(d.pop("currency"))

        granularity = d.pop("granularity")

        series = []
        _series = d.pop("series")
        for series_item_data in _series:
            series_item = KubernetesEfficiencyPoint.from_dict(series_item_data)

            series.append(series_item)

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

        kubernetes_efficiency_history = cls(
            workspace_id=workspace_id,
            start_date=start_date,
            end_date=end_date,
            cost_basis=cost_basis,
            currency=currency,
            granularity=granularity,
            series=series,
            history_start_date=history_start_date,
            unconverted=unconverted,
        )

        return kubernetes_efficiency_history
