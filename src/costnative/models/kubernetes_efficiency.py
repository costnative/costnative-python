from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_day, sent_object
from ..models.cost_basis import CostBasis

if TYPE_CHECKING:
    from ..models.currency_amount import CurrencyAmount
    from ..models.kubernetes_efficiency_row import KubernetesEfficiencyRow
    from ..models.kubernetes_efficiency_total import KubernetesEfficiencyTotal


T = TypeVar("T", bound="KubernetesEfficiency")


@_attrs_define
class KubernetesEfficiency:
    """
    Attributes:
        workspace_id (str): The workspace read.
        start_date (datetime.date): The first day of the window.
        end_date (datetime.date): The last day of the window, itself included.
        cost_basis (CostBasis | str): Which cost the amounts count. It is always `effective`, with commitment purchases
            spread over the usage they cover.
        currency (None | str): The currency of the amounts, as an ISO 4217 code. Null when the window holds more than
            one currency and the workspace converts none.
        group_by (str): What each row is, as `group_by` takes it: a `cluster`, `namespace`, `workload`, `region` or
            `nodePool`, or a value of the label in `label:<key>`.
        rows (list[KubernetesEfficiencyRow]): The rows of the level, the largest cost first. At most 500.
        is_truncated (bool): Whether more rows matched than `rows` lists. Those with the smallest cost are left out.
        history_start_date (datetime.date | None): The first day the plan lets you read, when the window began before
            it. Null when the whole window was read.
        unconverted (list[CurrencyAmount]): The cost in other billing currencies that no exchange rate converts, by
            currency. No other figure counts it.
        total (KubernetesEfficiencyTotal | None): All rows of the level added up, those `rows` leaves out included. Null
            when no row matched, and when the window holds more than one currency and the workspace converts none.
    """

    workspace_id: str
    start_date: datetime.date
    end_date: datetime.date
    cost_basis: CostBasis | str
    currency: None | str
    group_by: str
    rows: list[KubernetesEfficiencyRow]
    is_truncated: bool
    history_start_date: datetime.date | None
    unconverted: list[CurrencyAmount]
    total: KubernetesEfficiencyTotal | None

    def to_dict(self) -> dict[str, Any]:
        from ..models.kubernetes_efficiency_total import KubernetesEfficiencyTotal

        workspace_id = self.workspace_id

        start_date = sent_day("start_date", self.start_date)

        end_date = sent_day("end_date", self.end_date)

        cost_basis = self.cost_basis

        currency: None | str
        currency = self.currency

        group_by = self.group_by

        rows = []
        for rows_item_data in self.rows:
            rows_item = sent_object("rows_item_data", rows_item_data)

            rows.append(rows_item)

        is_truncated = self.is_truncated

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

        total: dict[str, Any] | None
        if isinstance(self.total, (KubernetesEfficiencyTotal, Mapping)):
            total = sent_object("total", self.total)

        else:
            total = self.total

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "workspaceId": workspace_id,
                "startDate": start_date,
                "endDate": end_date,
                "costBasis": cost_basis,
                "currency": currency,
                "groupBy": group_by,
                "rows": rows,
                "isTruncated": is_truncated,
                "historyStartDate": history_start_date,
                "unconverted": unconverted,
                "total": total,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.currency_amount import CurrencyAmount
        from ..models.kubernetes_efficiency_row import KubernetesEfficiencyRow
        from ..models.kubernetes_efficiency_total import KubernetesEfficiencyTotal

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

        group_by = d.pop("groupBy")

        rows = []
        _rows = d.pop("rows")
        for rows_item_data in _rows:
            rows_item = KubernetesEfficiencyRow.from_dict(rows_item_data)

            rows.append(rows_item)

        is_truncated = d.pop("isTruncated")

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

        def _parse_total(data: object) -> KubernetesEfficiencyTotal | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                total_type_0 = KubernetesEfficiencyTotal.from_dict(data)

                return total_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(KubernetesEfficiencyTotal | None, data)

        total = _parse_total(d.pop("total"))

        kubernetes_efficiency = cls(
            workspace_id=workspace_id,
            start_date=start_date,
            end_date=end_date,
            cost_basis=cost_basis,
            currency=currency,
            group_by=group_by,
            rows=rows,
            is_truncated=is_truncated,
            history_start_date=history_start_date,
            unconverted=unconverted,
            total=total,
        )

        return kubernetes_efficiency
