from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define

from .._values import sent_day, sent_object

if TYPE_CHECKING:
    from ..models.resource_efficiency import ResourceEfficiency


T = TypeVar("T", bound="KubernetesEfficiencyPoint")


@_attrs_define
class KubernetesEfficiencyPoint:
    """
    Attributes:
        date (datetime.date): The first day of the bin. A week starts on Monday.
        cost (str): The cost over the bin without that of volumes, in `currency`.
        idle_cost (str): The part of the cost that is node capacity no pod was allocated.
        unused_cost (str): The part of the cost that pods requested beyond what they used. Not all of it can be saved,
            since a request needs some headroom.
        cpu (ResourceEfficiency): The CPU requested and used, in core-hours.
        memory (ResourceEfficiency): The memory requested and used, in GiB-hours.
    """

    date: datetime.date
    cost: str
    idle_cost: str
    unused_cost: str
    cpu: ResourceEfficiency
    memory: ResourceEfficiency

    def to_dict(self) -> dict[str, Any]:
        date = sent_day("date", self.date)

        cost = self.cost

        idle_cost = self.idle_cost

        unused_cost = self.unused_cost

        cpu = sent_object("cpu", self.cpu)

        memory = sent_object("memory", self.memory)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "date": date,
                "cost": cost,
                "idleCost": idle_cost,
                "unusedCost": unused_cost,
                "cpu": cpu,
                "memory": memory,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.resource_efficiency import ResourceEfficiency

        d = dict(src_dict)
        date = datetime.date.fromisoformat(d.pop("date"))

        cost = d.pop("cost")

        idle_cost = d.pop("idleCost")

        unused_cost = d.pop("unusedCost")

        cpu = ResourceEfficiency.from_dict(d.pop("cpu"))

        memory = ResourceEfficiency.from_dict(d.pop("memory"))

        kubernetes_efficiency_point = cls(
            date=date,
            cost=cost,
            idle_cost=idle_cost,
            unused_cost=unused_cost,
            cpu=cpu,
            memory=memory,
        )

        return kubernetes_efficiency_point
