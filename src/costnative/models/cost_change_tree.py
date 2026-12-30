from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_day, sent_object
from ..models.cost_basis import CostBasis

if TYPE_CHECKING:
    from ..models.cost_change_tree_node import CostChangeTreeNode
    from ..models.currency_amount import CurrencyAmount
    from ..models.provider_unstated_cost import ProviderUnstatedCost
    from ..models.report_grouping import ReportGrouping


T = TypeVar("T", bound="CostChangeTree")


@_attrs_define
class CostChangeTree:
    """
    Attributes:
        workspace_id (str): The workspace whose cost is compared.
        start_date (datetime.date): The first day of the window.
        end_date (datetime.date): The last day of the window that is compared, itself included. It is the last settled
            day when later ones are still arriving.
        previous_start_date (datetime.date): The first day of the window compared with.
        previous_end_date (datetime.date): The last day of the window compared with, itself included.
        cost_basis (CostBasis | str): Which cost is compared: `billed`, `effective`, `list` or `contracted`.
        include_credits (bool): Whether credits count.
        include_refunds (bool): Whether refunds and corrections count.
        include_tax (bool): Whether tax counts.
        group_by (list[ReportGrouping]): The tree's levels, the first one first.
        providers_without_cost_basis (list[ProviderUnstatedCost]): The providers whose bills state no `list` or
            `contracted` cost, each with the effective cost of the window that every other figure leaves out. Empty when
            billed or effective cost is compared.
        currency (None | str): The currency of the amounts, as an ISO 4217 code. Null when the windows hold more than
            one currency and the workspace converts none, and `nodes` is then empty.
        nodes (list[CostChangeTreeNode]): What rose and then what fell, each node followed by the ones below it.
        unconverted (list[CurrencyAmount]): The cost of both windows in other billing currencies that no exchange rate
            converts, by currency. No other figure counts it.
        history_start_date (datetime.date | None): The first day the plan lets you read, when one of the windows began
            before it. `nodes` is then empty. Null when both windows were read whole.
        is_truncated (bool): Whether the read reached its limit of 5,000 rows, so the smallest values of the last
            grouping are missing, or all of them.
    """

    workspace_id: str
    start_date: datetime.date
    end_date: datetime.date
    previous_start_date: datetime.date
    previous_end_date: datetime.date
    cost_basis: CostBasis | str
    include_credits: bool
    include_refunds: bool
    include_tax: bool
    group_by: list[ReportGrouping]
    providers_without_cost_basis: list[ProviderUnstatedCost]
    currency: None | str
    nodes: list[CostChangeTreeNode]
    unconverted: list[CurrencyAmount]
    history_start_date: datetime.date | None
    is_truncated: bool

    def to_dict(self) -> dict[str, Any]:
        workspace_id = self.workspace_id

        start_date = sent_day("start_date", self.start_date)

        end_date = sent_day("end_date", self.end_date)

        previous_start_date = sent_day("previous_start_date", self.previous_start_date)

        previous_end_date = sent_day("previous_end_date", self.previous_end_date)

        cost_basis = self.cost_basis

        include_credits = self.include_credits

        include_refunds = self.include_refunds

        include_tax = self.include_tax

        group_by = []
        for group_by_item_data in self.group_by:
            group_by_item = sent_object("group_by_item_data", group_by_item_data)

            group_by.append(group_by_item)

        providers_without_cost_basis = []
        for providers_without_cost_basis_item_data in self.providers_without_cost_basis:
            providers_without_cost_basis_item = sent_object(
                "providers_without_cost_basis_item_data",
                providers_without_cost_basis_item_data,
            )

            providers_without_cost_basis.append(providers_without_cost_basis_item)

        currency: None | str
        currency = self.currency

        nodes = []
        for nodes_item_data in self.nodes:
            nodes_item = sent_object("nodes_item_data", nodes_item_data)

            nodes.append(nodes_item)

        unconverted = []
        for unconverted_item_data in self.unconverted:
            unconverted_item = sent_object(
                "unconverted_item_data", unconverted_item_data
            )

            unconverted.append(unconverted_item)

        history_start_date: None | str
        if isinstance(self.history_start_date, datetime.date):
            history_start_date = sent_day("history_start_date", self.history_start_date)

        else:
            history_start_date = self.history_start_date

        is_truncated = self.is_truncated

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "workspaceId": workspace_id,
                "startDate": start_date,
                "endDate": end_date,
                "previousStartDate": previous_start_date,
                "previousEndDate": previous_end_date,
                "costBasis": cost_basis,
                "includeCredits": include_credits,
                "includeRefunds": include_refunds,
                "includeTax": include_tax,
                "groupBy": group_by,
                "providersWithoutCostBasis": providers_without_cost_basis,
                "currency": currency,
                "nodes": nodes,
                "unconverted": unconverted,
                "historyStartDate": history_start_date,
                "isTruncated": is_truncated,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.cost_change_tree_node import CostChangeTreeNode
        from ..models.currency_amount import CurrencyAmount
        from ..models.provider_unstated_cost import ProviderUnstatedCost
        from ..models.report_grouping import ReportGrouping

        d = dict(src_dict)
        workspace_id = d.pop("workspaceId")

        start_date = datetime.date.fromisoformat(d.pop("startDate"))

        end_date = datetime.date.fromisoformat(d.pop("endDate"))

        previous_start_date = datetime.date.fromisoformat(d.pop("previousStartDate"))

        previous_end_date = datetime.date.fromisoformat(d.pop("previousEndDate"))

        cost_basis = d.pop("costBasis")

        include_credits = d.pop("includeCredits")

        include_refunds = d.pop("includeRefunds")

        include_tax = d.pop("includeTax")

        group_by = []
        _group_by = d.pop("groupBy")
        for group_by_item_data in _group_by:
            group_by_item = ReportGrouping.from_dict(group_by_item_data)

            group_by.append(group_by_item)

        providers_without_cost_basis = []
        _providers_without_cost_basis = d.pop("providersWithoutCostBasis")
        for providers_without_cost_basis_item_data in _providers_without_cost_basis:
            providers_without_cost_basis_item = ProviderUnstatedCost.from_dict(
                providers_without_cost_basis_item_data
            )

            providers_without_cost_basis.append(providers_without_cost_basis_item)

        def _parse_currency(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        currency = _parse_currency(d.pop("currency"))

        nodes = []
        _nodes = d.pop("nodes")
        for nodes_item_data in _nodes:
            nodes_item = CostChangeTreeNode.from_dict(nodes_item_data)

            nodes.append(nodes_item)

        unconverted = []
        _unconverted = d.pop("unconverted")
        for unconverted_item_data in _unconverted:
            unconverted_item = CurrencyAmount.from_dict(unconverted_item_data)

            unconverted.append(unconverted_item)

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

        is_truncated = d.pop("isTruncated")

        cost_change_tree = cls(
            workspace_id=workspace_id,
            start_date=start_date,
            end_date=end_date,
            previous_start_date=previous_start_date,
            previous_end_date=previous_end_date,
            cost_basis=cost_basis,
            include_credits=include_credits,
            include_refunds=include_refunds,
            include_tax=include_tax,
            group_by=group_by,
            providers_without_cost_basis=providers_without_cost_basis,
            currency=currency,
            nodes=nodes,
            unconverted=unconverted,
            history_start_date=history_start_date,
            is_truncated=is_truncated,
        )

        return cost_change_tree
