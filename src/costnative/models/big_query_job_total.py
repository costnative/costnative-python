from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="BigQueryJobTotal")


@_attrs_define
class BigQueryJobTotal:
    """
    Attributes:
        job_count (int): How many jobs there are.
        cost (None | str): What the jobs cost, as far as it is known. Null when the cost of none is.
        job_without_cost_count (int): How many of the jobs have no price on the bill yet. The cost leaves them out.
    """

    job_count: int
    cost: None | str
    job_without_cost_count: int

    def to_dict(self) -> dict[str, Any]:
        job_count = self.job_count

        cost: None | str
        cost = self.cost

        job_without_cost_count = self.job_without_cost_count

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "jobCount": job_count,
                "cost": cost,
                "jobWithoutCostCount": job_without_cost_count,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        job_count = d.pop("jobCount")

        def _parse_cost(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        cost = _parse_cost(d.pop("cost"))

        job_without_cost_count = d.pop("jobWithoutCostCount")

        big_query_job_total = cls(
            job_count=job_count,
            cost=cost,
            job_without_cost_count=job_without_cost_count,
        )

        return big_query_job_total
