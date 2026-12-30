from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_day, sent_object
from ..models.provider_key import ProviderKey

if TYPE_CHECKING:
    from ..models.commitment_group import CommitmentGroup


T = TypeVar("T", bound="CommitmentFigures")


@_attrs_define
class CommitmentFigures:
    """
    Attributes:
        date (datetime.date | None): The first day the figures cover, in steps of `granularity`. Null for the whole
            window.
        provider (ProviderKey | str): The provider's key, such as `aws`.
        group (CommitmentGroup | None): The account, service, region, commitment type or commitment the figures are for.
            Null when they are grouped by provider alone.
        covered_on_demand_cost (str): What the usage a commitment covered would have cost on demand.
        eligible_on_demand_cost (str): What the eligible usage would have cost on demand, covered or not. Eligible is
            the usage of the services a commitment covered in the window, or all usage with `onDemandScope=all`, without
            Spot and marketplace purchases. Grouped by commitment type or commitment, only the covered usage counts.
        actual_cost (str): What the eligible usage cost as effective cost, with commitment fees and the unused part of
            the commitments. Grouped by account, service or region, the unused part is left out.
        used_commitment_cost (str): The effective cost of the usage a commitment covered.
        unused_cost (None | str): What was paid for commitments nobody used. Null when the provider does not say, when
            grouped by account, service or region, with a `filter`, and when the token does not see all of the workspace's
            cost.
        coverage_percent (float | None): How much of `eligible_on_demand_cost` a commitment covered, in percent. Null
            when nothing was eligible, and when grouped by commitment type or commitment.
        effective_savings_rate_percent (float | None): How much less the eligible usage cost than on demand, in percent.
            Null when nothing was eligible, and for a Google Cloud account, service or region with a commitment fee of the
            older billing model.
        utilization_percent (float | None): How much of the commitments was used, in percent. Null when `unused_cost`
            is, so also with a `filter`, and when no commitment was billed.
    """

    date: datetime.date | None
    provider: ProviderKey | str
    group: CommitmentGroup | None
    covered_on_demand_cost: str
    eligible_on_demand_cost: str
    actual_cost: str
    used_commitment_cost: str
    unused_cost: None | str
    coverage_percent: float | None
    effective_savings_rate_percent: float | None
    utilization_percent: float | None

    def to_dict(self) -> dict[str, Any]:
        from ..models.commitment_group import CommitmentGroup

        date: None | str
        if isinstance(self.date, datetime.date):
            date = sent_day("date", self.date)

        else:
            date = self.date

        provider = self.provider

        group: dict[str, Any] | None
        if isinstance(self.group, (CommitmentGroup, Mapping)):
            group = sent_object("group", self.group)

        else:
            group = self.group

        covered_on_demand_cost = self.covered_on_demand_cost

        eligible_on_demand_cost = self.eligible_on_demand_cost

        actual_cost = self.actual_cost

        used_commitment_cost = self.used_commitment_cost

        unused_cost: None | str
        unused_cost = self.unused_cost

        coverage_percent: float | None
        coverage_percent = self.coverage_percent

        effective_savings_rate_percent: float | None
        effective_savings_rate_percent = self.effective_savings_rate_percent

        utilization_percent: float | None
        utilization_percent = self.utilization_percent

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "date": date,
                "provider": provider,
                "group": group,
                "coveredOnDemandCost": covered_on_demand_cost,
                "eligibleOnDemandCost": eligible_on_demand_cost,
                "actualCost": actual_cost,
                "usedCommitmentCost": used_commitment_cost,
                "unusedCost": unused_cost,
                "coveragePercent": coverage_percent,
                "effectiveSavingsRatePercent": effective_savings_rate_percent,
                "utilizationPercent": utilization_percent,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.commitment_group import CommitmentGroup

        d = dict(src_dict)

        def _parse_date(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_type_0 = datetime.date.fromisoformat(data)

                return date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        date = _parse_date(d.pop("date"))

        provider = d.pop("provider")

        def _parse_group(data: object) -> CommitmentGroup | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                group_type_0 = CommitmentGroup.from_dict(data)

                return group_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CommitmentGroup | None, data)

        group = _parse_group(d.pop("group"))

        covered_on_demand_cost = d.pop("coveredOnDemandCost")

        eligible_on_demand_cost = d.pop("eligibleOnDemandCost")

        actual_cost = d.pop("actualCost")

        used_commitment_cost = d.pop("usedCommitmentCost")

        def _parse_unused_cost(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        unused_cost = _parse_unused_cost(d.pop("unusedCost"))

        def _parse_coverage_percent(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        coverage_percent = _parse_coverage_percent(d.pop("coveragePercent"))

        def _parse_effective_savings_rate_percent(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        effective_savings_rate_percent = _parse_effective_savings_rate_percent(
            d.pop("effectiveSavingsRatePercent")
        )

        def _parse_utilization_percent(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        utilization_percent = _parse_utilization_percent(d.pop("utilizationPercent"))

        commitment_figures = cls(
            date=date,
            provider=provider,
            group=group,
            covered_on_demand_cost=covered_on_demand_cost,
            eligible_on_demand_cost=eligible_on_demand_cost,
            actual_cost=actual_cost,
            used_commitment_cost=used_commitment_cost,
            unused_cost=unused_cost,
            coverage_percent=coverage_percent,
            effective_savings_rate_percent=effective_savings_rate_percent,
            utilization_percent=utilization_percent,
        )

        return commitment_figures
