from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define

from .._values import sent_object
from ..models.connection_authentication_method import ConnectionAuthenticationMethod

if TYPE_CHECKING:
    from ..models.provider_field import ProviderField


T = TypeVar("T", bound="ProviderAuthenticationMethod")


@_attrs_define
class ProviderAuthenticationMethod:
    """
    Attributes:
        method (ConnectionAuthenticationMethod | str): The value of `authenticationMethod` that signs in this way:
            `federated`, where your account trusts Costnative and no secret is stored, or `providerDefault`, the provider's
            own way.
        credential_fields (list[ProviderField]): The entries `credentials` takes to sign in this way. Empty when it
            needs none.
    """

    method: ConnectionAuthenticationMethod | str
    credential_fields: list[ProviderField]

    def to_dict(self) -> dict[str, Any]:
        method = self.method

        credential_fields = []
        for credential_fields_item_data in self.credential_fields:
            credential_fields_item = sent_object(
                "credential_fields_item_data", credential_fields_item_data
            )

            credential_fields.append(credential_fields_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "method": method,
                "credentialFields": credential_fields,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.provider_field import ProviderField

        d = dict(src_dict)
        method = d.pop("method")

        credential_fields = []
        _credential_fields = d.pop("credentialFields")
        for credential_fields_item_data in _credential_fields:
            credential_fields_item = ProviderField.from_dict(
                credential_fields_item_data
            )

            credential_fields.append(credential_fields_item)

        provider_authentication_method = cls(
            method=method,
            credential_fields=credential_fields,
        )

        return provider_authentication_method
