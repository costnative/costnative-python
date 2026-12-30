from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.remediation_action import RemediationAction
from ..models.remediation_step_type import RemediationStepType

T = TypeVar("T", bound="SavingsFindingRemediationStep")


@_attrs_define
class SavingsFindingRemediationStep:
    """
    Attributes:
        type_ (RemediationStepType | str): What the step is: `cli` for a command, `terraform`, `manifest` for
            Kubernetes, `console` for a page of the provider, or `check` for something to look at first.
        action (RemediationAction | str): What the step does, such as `snapshot` or `delete`.
        text (str): The command, snippet or values to copy. It holds text from the provider, so read it before you run
            it.
        url (None | str): The provider's page the step opens. Null unless `type_` is `console`.
    """

    type_: RemediationStepType | str
    action: RemediationAction | str
    text: str
    url: None | str

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        action = self.action

        text = self.text

        url: None | str
        url = self.url

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "type": type_,
                "action": action,
                "text": text,
                "url": url,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        type_ = d.pop("type")

        action = d.pop("action")

        text = d.pop("text")

        def _parse_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        url = _parse_url(d.pop("url"))

        savings_finding_remediation_step = cls(
            type_=type_,
            action=action,
            text=text,
            url=url,
        )

        return savings_finding_remediation_step
