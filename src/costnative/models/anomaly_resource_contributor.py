from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="AnomalyResourceContributor")


@_attrs_define
class AnomalyResourceContributor:
    """
    Attributes:
        account_id (None | str): The provider's own ID of the account the resource is billed to. Null when the provider
            names none.
        resource_id (str): The resource's ID on the provider's bill, such as an ARN.
        increase (str): What the resource added to the increase, in the anomaly's currency.
    """

    account_id: None | str
    resource_id: str
    increase: str

    def to_dict(self) -> dict[str, Any]:
        account_id: None | str
        account_id = self.account_id

        resource_id = self.resource_id

        increase = self.increase

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "accountId": account_id,
                "resourceId": resource_id,
                "increase": increase,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_account_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        account_id = _parse_account_id(d.pop("accountId"))

        resource_id = d.pop("resourceId")

        increase = d.pop("increase")

        anomaly_resource_contributor = cls(
            account_id=account_id,
            resource_id=resource_id,
            increase=increase,
        )

        return anomaly_resource_contributor
