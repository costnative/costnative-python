from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object

if TYPE_CHECKING:
    from ..models.kubernetes_request_quantity import KubernetesRequestQuantity


T = TypeVar("T", bound="KubernetesRequests")


@_attrs_define
class KubernetesRequests:
    """
    Attributes:
        cluster (str): The cluster, as the savings finding's `accountId` names it.
        namespace (str): The workload's namespace.
        type_ (str): The workload's Kubernetes kind, such as `Deployment` or `StatefulSet`.
        name (str): The workload's name.
        container (str): The name of the container to change.
        cpu_request (KubernetesRequestQuantity | None): The CPU request to set. Null when it stays as it is.
        memory_request (KubernetesRequestQuantity | None): The memory request to set. Null when it stays as it is.
    """

    cluster: str
    namespace: str
    type_: str
    name: str
    container: str
    cpu_request: KubernetesRequestQuantity | None
    memory_request: KubernetesRequestQuantity | None

    def to_dict(self) -> dict[str, Any]:
        from ..models.kubernetes_request_quantity import KubernetesRequestQuantity

        cluster = self.cluster

        namespace = self.namespace

        type_ = self.type_

        name = self.name

        container = self.container

        cpu_request: dict[str, Any] | None
        if isinstance(self.cpu_request, (KubernetesRequestQuantity, Mapping)):
            cpu_request = sent_object("cpu_request", self.cpu_request)

        else:
            cpu_request = self.cpu_request

        memory_request: dict[str, Any] | None
        if isinstance(self.memory_request, (KubernetesRequestQuantity, Mapping)):
            memory_request = sent_object("memory_request", self.memory_request)

        else:
            memory_request = self.memory_request

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "cluster": cluster,
                "namespace": namespace,
                "type": type_,
                "name": name,
                "container": container,
                "cpuRequest": cpu_request,
                "memoryRequest": memory_request,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.kubernetes_request_quantity import KubernetesRequestQuantity

        d = dict(src_dict)
        cluster = d.pop("cluster")

        namespace = d.pop("namespace")

        type_ = d.pop("type")

        name = d.pop("name")

        container = d.pop("container")

        def _parse_cpu_request(data: object) -> KubernetesRequestQuantity | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                cpu_request_type_0 = KubernetesRequestQuantity.from_dict(data)

                return cpu_request_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(KubernetesRequestQuantity | None, data)

        cpu_request = _parse_cpu_request(d.pop("cpuRequest"))

        def _parse_memory_request(data: object) -> KubernetesRequestQuantity | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                memory_request_type_0 = KubernetesRequestQuantity.from_dict(data)

                return memory_request_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(KubernetesRequestQuantity | None, data)

        memory_request = _parse_memory_request(d.pop("memoryRequest"))

        kubernetes_requests = cls(
            cluster=cluster,
            namespace=namespace,
            type_=type_,
            name=name,
            container=container,
            cpu_request=cpu_request,
            memory_request=memory_request,
        )

        return kubernetes_requests
