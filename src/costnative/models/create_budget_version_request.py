from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="CreateBudgetVersionRequest")


@_attrs_define
class CreateBudgetVersionRequest:
    """
    Attributes:
        name (str): The version's name. The budget cannot have another version of that name, whatever its casing. Spaces
            around it are removed. From 1 to 100 characters.
    """

    name: str

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        name = d.pop("name")

        create_budget_version_request = cls(
            name=name,
        )

        return create_budget_version_request
