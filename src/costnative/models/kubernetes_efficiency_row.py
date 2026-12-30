from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object

if TYPE_CHECKING:
    from ..models.resource_efficiency import ResourceEfficiency


T = TypeVar("T", bound="KubernetesEfficiencyRow")


@_attrs_define
class KubernetesEfficiencyRow:
    """
    Attributes:
        cluster (None | str): The cluster, as a cost filter names it. Null for a row by region or label, which spans
            clusters.
        namespace (None | str): The namespace, or `__idle__` for idle capacity. Null for a row by cluster, node pool,
            region or label, except the label row of idle capacity.
        workload (None | str): The workload, such as `Deployment/api`, or `Pod/job-x` for a pod without a controller.
            Null for idle capacity and at any other level.
        region (None | str): The provider's region of the nodes, or `Global` for nodes without one. Null at any other
            level than `region`.
        label (None | str): The label's value. Null for cost without the label and at any other level than `label`.
        node_pool (None | str): The node pool, by its GKE, EKS, AKS or Karpenter label. Null for nodes without one and
            at any other level than `node_pool`.
        cost (str): The cost over the window without that of volumes, in `currency`.
        idle_cost (str): The part of the cost that is node capacity no pod was allocated.
        unused_cost (str): The part of the cost that pods requested beyond what they used. Not all of it can be saved,
            since a request needs some headroom.
        cpu (ResourceEfficiency): The CPU requested and used, in core-hours.
        memory (ResourceEfficiency): The memory requested and used, in GiB-hours.
    """

    cluster: None | str
    namespace: None | str
    workload: None | str
    region: None | str
    label: None | str
    node_pool: None | str
    cost: str
    idle_cost: str
    unused_cost: str
    cpu: ResourceEfficiency
    memory: ResourceEfficiency

    def to_dict(self) -> dict[str, Any]:
        cluster: None | str
        cluster = self.cluster

        namespace: None | str
        namespace = self.namespace

        workload: None | str
        workload = self.workload

        region: None | str
        region = self.region

        label: None | str
        label = self.label

        node_pool: None | str
        node_pool = self.node_pool

        cost = self.cost

        idle_cost = self.idle_cost

        unused_cost = self.unused_cost

        cpu = sent_object("cpu", self.cpu)

        memory = sent_object("memory", self.memory)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "cluster": cluster,
                "namespace": namespace,
                "workload": workload,
                "region": region,
                "label": label,
                "nodePool": node_pool,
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

        def _parse_cluster(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        cluster = _parse_cluster(d.pop("cluster"))

        def _parse_namespace(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        namespace = _parse_namespace(d.pop("namespace"))

        def _parse_workload(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        workload = _parse_workload(d.pop("workload"))

        def _parse_region(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        region = _parse_region(d.pop("region"))

        def _parse_label(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        label = _parse_label(d.pop("label"))

        def _parse_node_pool(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        node_pool = _parse_node_pool(d.pop("nodePool"))

        cost = d.pop("cost")

        idle_cost = d.pop("idleCost")

        unused_cost = d.pop("unusedCost")

        cpu = ResourceEfficiency.from_dict(d.pop("cpu"))

        memory = ResourceEfficiency.from_dict(d.pop("memory"))

        kubernetes_efficiency_row = cls(
            cluster=cluster,
            namespace=namespace,
            workload=workload,
            region=region,
            label=label,
            node_pool=node_pool,
            cost=cost,
            idle_cost=idle_cost,
            unused_cost=unused_cost,
            cpu=cpu,
            memory=memory,
        )

        return kubernetes_efficiency_row
