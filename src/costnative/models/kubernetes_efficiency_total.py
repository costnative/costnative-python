from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define

from .._values import sent_object

if TYPE_CHECKING:
    from ..models.resource_efficiency import ResourceEfficiency


T = TypeVar("T", bound="KubernetesEfficiencyTotal")


@_attrs_define
class KubernetesEfficiencyTotal:
    """
    Attributes:
        cost (str): The cost over the window without that of volumes, in `currency`.
        idle_cost (str): The part of the cost that is node capacity no pod was allocated.
        unused_cost (str): The part of the cost that pods requested beyond what they used. Not all of it can be saved,
            since a request needs some headroom.
        cpu (ResourceEfficiency): The CPU requested and used, in core-hours.
        memory (ResourceEfficiency): The memory requested and used, in GiB-hours.
    """

    cost: str
    idle_cost: str
    unused_cost: str
    cpu: ResourceEfficiency
    memory: ResourceEfficiency

    def to_dict(self) -> dict[str, Any]:
        cost = self.cost

        idle_cost = self.idle_cost

        unused_cost = self.unused_cost

        cpu = sent_object("cpu", self.cpu)

        memory = sent_object("memory", self.memory)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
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
        cost = d.pop("cost")

        idle_cost = d.pop("idleCost")

        unused_cost = d.pop("unusedCost")

        cpu = ResourceEfficiency.from_dict(d.pop("cpu"))

        memory = ResourceEfficiency.from_dict(d.pop("memory"))

        kubernetes_efficiency_total = cls(
            cost=cost,
            idle_cost=idle_cost,
            unused_cost=unused_cost,
            cpu=cpu,
            memory=memory,
        )

        return kubernetes_efficiency_total
