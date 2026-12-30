from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object

if TYPE_CHECKING:
    from ..models.provider_field_condition import ProviderFieldCondition


T = TypeVar("T", bound="ProviderField")


@_attrs_define
class ProviderField:
    """
    Attributes:
        name (str): The name of the entry, such as `role_arn`.
        description (str): What the entry holds, in one sentence.
        is_required (bool): Whether every connection needs it. `false` when only some do, or none.
        required_when (None | ProviderFieldCondition): Which value of another entry makes it needed. Null when every
            connection needs it, and when no single value decides it, where the provider's setup page says which connections
            do.
        is_secret (bool): Whether it is a secret, to keep out of files and logs. No answer shows one.
        values (list[str] | None): The only values it takes. Null when it takes any text of its form.
    """

    name: str
    description: str
    is_required: bool
    required_when: None | ProviderFieldCondition
    is_secret: bool
    values: list[str] | None

    def to_dict(self) -> dict[str, Any]:
        from ..models.provider_field_condition import ProviderFieldCondition

        name = self.name

        description = self.description

        is_required = self.is_required

        required_when: dict[str, Any] | None
        if isinstance(self.required_when, (ProviderFieldCondition, Mapping)):
            required_when = sent_object("required_when", self.required_when)

        else:
            required_when = self.required_when

        is_secret = self.is_secret

        values: list[str] | None
        if isinstance(self.values, list):
            values = self.values

        else:
            values = self.values

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "description": description,
                "isRequired": is_required,
                "requiredWhen": required_when,
                "isSecret": is_secret,
                "values": values,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.provider_field_condition import ProviderFieldCondition

        d = dict(src_dict)
        name = d.pop("name")

        description = d.pop("description")

        is_required = d.pop("isRequired")

        def _parse_required_when(data: object) -> None | ProviderFieldCondition:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                required_when_type_0 = ProviderFieldCondition.from_dict(data)

                return required_when_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ProviderFieldCondition, data)

        required_when = _parse_required_when(d.pop("requiredWhen"))

        is_secret = d.pop("isSecret")

        def _parse_values(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                values_type_0 = cast(list[str], data)

                return values_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        values = _parse_values(d.pop("values"))

        provider_field = cls(
            name=name,
            description=description,
            is_required=is_required,
            required_when=required_when,
            is_secret=is_secret,
            values=values,
        )

        return provider_field
