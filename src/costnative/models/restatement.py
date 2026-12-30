from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from .._values import sent_instant

T = TypeVar("T", bound="Restatement")


@_attrs_define
class Restatement:
    """
    Attributes:
        last_imported_at (datetime.datetime): When the month was last collected again.
        record_count (int): How many cost records that collection brought for the month.
    """

    last_imported_at: datetime.datetime
    record_count: int

    def to_dict(self) -> dict[str, Any]:
        last_imported_at = sent_instant("last_imported_at", self.last_imported_at)

        record_count = self.record_count

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "lastImportedAt": last_imported_at,
                "recordCount": record_count,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        last_imported_at = datetime.datetime.fromisoformat(d.pop("lastImportedAt"))

        record_count = d.pop("recordCount")

        restatement = cls(
            last_imported_at=last_imported_at,
            record_count=record_count,
        )

        return restatement
