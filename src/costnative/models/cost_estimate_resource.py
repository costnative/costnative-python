from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.cost_estimate_change import CostEstimateChange
from ..models.cost_estimate_resource_match import CostEstimateResourceMatch

T = TypeVar("T", bound="CostEstimateResource")


@_attrs_define
class CostEstimateResource:
    """
    Attributes:
        address (str): The resource's Terraform address, such as `module.web.aws_instance.app[0]`.
        type_ (str): The type of the resource, such as `aws_instance`.
        change (CostEstimateChange | str): What the change does to the resource: `create`, `update`, `replace` or
            `delete`.
        monthly_cost_before (None | str): What the resource was estimated to cost a month before the change, in the
            estimate's currency. Null when no price was sent, and always null for a created resource.
        monthly_cost_after (None | str): What the resource was estimated to cost a month after the change, in the
            estimate's currency. Null when no price was sent, and always null for a deleted resource.
        monthly_change (None | str): The estimated monthly cost after the change less the one before. Null when the
            resource has no price.
        resource_ids (list[str]): The IDs that find the resource on the bill as it was before the change. Empty for a
            created resource.
        applied_resource_ids (list[str]): The IDs the resource got when the change was applied. Empty when none were
            sent.
        match (CostEstimateResourceMatch | str | None): Whether the resource was found on the bill: `matched`,
            `unmatched`, or `noCost` when none was planned and none was found. Null until it is measured. It stays null in
            an estimate measured by its tag, and in an inconclusive one whose `outcome` is not about its resources, such as
            `mixedCurrencies`.
        actual_monthly_cost_before (None | str): What the resource was measured to cost a month before the change, in
            the estimate's currency. Null when it was not measured.
        actual_monthly_cost_after (None | str): What the resource was measured to cost a month after the change, in the
            estimate's currency. Null when it was not measured.
        actual_monthly_change (None | str): The measured monthly cost after the change less the one before. Null when it
            was not measured.
    """

    address: str
    type_: str
    change: CostEstimateChange | str
    monthly_cost_before: None | str
    monthly_cost_after: None | str
    monthly_change: None | str
    resource_ids: list[str]
    applied_resource_ids: list[str]
    match: CostEstimateResourceMatch | str | None
    actual_monthly_cost_before: None | str
    actual_monthly_cost_after: None | str
    actual_monthly_change: None | str

    def to_dict(self) -> dict[str, Any]:
        address = self.address

        type_ = self.type_

        change = self.change

        monthly_cost_before: None | str
        monthly_cost_before = self.monthly_cost_before

        monthly_cost_after: None | str
        monthly_cost_after = self.monthly_cost_after

        monthly_change: None | str
        monthly_change = self.monthly_change

        resource_ids = self.resource_ids

        applied_resource_ids = self.applied_resource_ids

        match: None | str
        match = self.match

        actual_monthly_cost_before: None | str
        actual_monthly_cost_before = self.actual_monthly_cost_before

        actual_monthly_cost_after: None | str
        actual_monthly_cost_after = self.actual_monthly_cost_after

        actual_monthly_change: None | str
        actual_monthly_change = self.actual_monthly_change

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "address": address,
                "type": type_,
                "change": change,
                "monthlyCostBefore": monthly_cost_before,
                "monthlyCostAfter": monthly_cost_after,
                "monthlyChange": monthly_change,
                "resourceIds": resource_ids,
                "appliedResourceIds": applied_resource_ids,
                "match": match,
                "actualMonthlyCostBefore": actual_monthly_cost_before,
                "actualMonthlyCostAfter": actual_monthly_cost_after,
                "actualMonthlyChange": actual_monthly_change,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        address = d.pop("address")

        type_ = d.pop("type")

        change = d.pop("change")

        def _parse_monthly_cost_before(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        monthly_cost_before = _parse_monthly_cost_before(d.pop("monthlyCostBefore"))

        def _parse_monthly_cost_after(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        monthly_cost_after = _parse_monthly_cost_after(d.pop("monthlyCostAfter"))

        def _parse_monthly_change(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        monthly_change = _parse_monthly_change(d.pop("monthlyChange"))

        resource_ids = cast(list[str], d.pop("resourceIds"))

        applied_resource_ids = cast(list[str], d.pop("appliedResourceIds"))

        def _parse_match(data: object) -> CostEstimateResourceMatch | str | None:
            if data is None:
                return data
            return cast(CostEstimateResourceMatch | str | None, data)

        match = _parse_match(d.pop("match"))

        def _parse_actual_monthly_cost_before(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        actual_monthly_cost_before = _parse_actual_monthly_cost_before(
            d.pop("actualMonthlyCostBefore")
        )

        def _parse_actual_monthly_cost_after(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        actual_monthly_cost_after = _parse_actual_monthly_cost_after(
            d.pop("actualMonthlyCostAfter")
        )

        def _parse_actual_monthly_change(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        actual_monthly_change = _parse_actual_monthly_change(
            d.pop("actualMonthlyChange")
        )

        cost_estimate_resource = cls(
            address=address,
            type_=type_,
            change=change,
            monthly_cost_before=monthly_cost_before,
            monthly_cost_after=monthly_cost_after,
            monthly_change=monthly_change,
            resource_ids=resource_ids,
            applied_resource_ids=applied_resource_ids,
            match=match,
            actual_monthly_cost_before=actual_monthly_cost_before,
            actual_monthly_cost_after=actual_monthly_cost_after,
            actual_monthly_change=actual_monthly_change,
        )

        return cost_estimate_resource
