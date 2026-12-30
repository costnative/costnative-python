from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_instant, sent_object
from ..models.remediation_family import RemediationFamily

if TYPE_CHECKING:
    from ..models.kubernetes_requests import KubernetesRequests
    from ..models.savings_finding_remediation_step import SavingsFindingRemediationStep


T = TypeVar("T", bound="SavingsFindingRemediation")


@_attrs_define
class SavingsFindingRemediation:
    """
    Attributes:
        savings_finding_id (str): The savings finding the steps are for.
        family (RemediationFamily | str): What the steps are written for, such as `awsEc2`. `generic` when they can only
            point to the provider's own pages.
        steps (list[SavingsFindingRemediationStep]): The steps, in order. Two of them can be two ways to make the same
            change, such as a command and its Terraform. Empty when Costnative has no steps for the savings finding.
        undo_steps (list[SavingsFindingRemediationStep]): The steps that put the resource back as it was. Empty when the
            savings finding does not say how it was.
        kubernetes_requests (KubernetesRequests | None): The CPU and memory requests to set on a Kubernetes container,
            for a program that edits its manifest. Null for every other savings finding.
        last_seen_at (datetime.datetime | None): When the recommendation the steps are written from was last seen. Null
            when the savings finding's `source` is `manual` or `curated`.
    """

    savings_finding_id: str
    family: RemediationFamily | str
    steps: list[SavingsFindingRemediationStep]
    undo_steps: list[SavingsFindingRemediationStep]
    kubernetes_requests: KubernetesRequests | None
    last_seen_at: datetime.datetime | None

    def to_dict(self) -> dict[str, Any]:
        from ..models.kubernetes_requests import KubernetesRequests

        savings_finding_id = self.savings_finding_id

        family = self.family

        steps = []
        for steps_item_data in self.steps:
            steps_item = sent_object("steps_item_data", steps_item_data)

            steps.append(steps_item)

        undo_steps = []
        for undo_steps_item_data in self.undo_steps:
            undo_steps_item = sent_object("undo_steps_item_data", undo_steps_item_data)

            undo_steps.append(undo_steps_item)

        kubernetes_requests: dict[str, Any] | None
        if isinstance(self.kubernetes_requests, (KubernetesRequests, Mapping)):
            kubernetes_requests = sent_object(
                "kubernetes_requests", self.kubernetes_requests
            )

        else:
            kubernetes_requests = self.kubernetes_requests

        last_seen_at: None | str
        if isinstance(self.last_seen_at, datetime.datetime):
            last_seen_at = sent_instant("last_seen_at", self.last_seen_at)

        else:
            last_seen_at = self.last_seen_at

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "savingsFindingId": savings_finding_id,
                "family": family,
                "steps": steps,
                "undoSteps": undo_steps,
                "kubernetesRequests": kubernetes_requests,
                "lastSeenAt": last_seen_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.kubernetes_requests import KubernetesRequests
        from ..models.savings_finding_remediation_step import (
            SavingsFindingRemediationStep,
        )

        d = dict(src_dict)
        savings_finding_id = d.pop("savingsFindingId")

        family = d.pop("family")

        steps = []
        _steps = d.pop("steps")
        for steps_item_data in _steps:
            steps_item = SavingsFindingRemediationStep.from_dict(steps_item_data)

            steps.append(steps_item)

        undo_steps = []
        _undo_steps = d.pop("undoSteps")
        for undo_steps_item_data in _undo_steps:
            undo_steps_item = SavingsFindingRemediationStep.from_dict(
                undo_steps_item_data
            )

            undo_steps.append(undo_steps_item)

        def _parse_kubernetes_requests(data: object) -> KubernetesRequests | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                kubernetes_requests_type_0 = KubernetesRequests.from_dict(data)

                return kubernetes_requests_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(KubernetesRequests | None, data)

        kubernetes_requests = _parse_kubernetes_requests(d.pop("kubernetesRequests"))

        def _parse_last_seen_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_seen_at_type_0 = datetime.datetime.fromisoformat(data)

                return last_seen_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        last_seen_at = _parse_last_seen_at(d.pop("lastSeenAt"))

        savings_finding_remediation = cls(
            savings_finding_id=savings_finding_id,
            family=family,
            steps=steps,
            undo_steps=undo_steps,
            kubernetes_requests=kubernetes_requests,
            last_seen_at=last_seen_at,
        )

        return savings_finding_remediation
