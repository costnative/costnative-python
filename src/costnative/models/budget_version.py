from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from .._values import sent_instant

T = TypeVar("T", bound="BudgetVersion")


@_attrs_define
class BudgetVersion:
    """
    Attributes:
        id (str): The version's ID.
        name (str): The version's name.
        is_active (bool): Whether it is the version in use. A change to the budget's amounts then changes the version
            too.
        created_at (datetime.datetime): When the version was saved.
    """

    id: str
    name: str
    is_active: bool
    created_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        is_active = self.is_active

        created_at = sent_instant("created_at", self.created_at)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "name": name,
                "isActive": is_active,
                "createdAt": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        is_active = d.pop("isActive")

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))

        budget_version = cls(
            id=id,
            name=name,
            is_active=is_active,
            created_at=created_at,
        )

        return budget_version
