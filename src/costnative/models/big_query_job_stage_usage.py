from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="BigQueryJobStageUsage")


@_attrs_define
class BigQueryJobStageUsage:
    """
    Attributes:
        name (str): Google's name for the stage.
        slot_ms (int): The computing the stage used, in slot-milliseconds.
        records_read (int): How many records the stage read.
        records_written (int): How many records the stage wrote.
        shuffle_bytes (int): How much data the stage passed on to later stages, in bytes.
    """

    name: str
    slot_ms: int
    records_read: int
    records_written: int
    shuffle_bytes: int

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        slot_ms = self.slot_ms

        records_read = self.records_read

        records_written = self.records_written

        shuffle_bytes = self.shuffle_bytes

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "slotMs": slot_ms,
                "recordsRead": records_read,
                "recordsWritten": records_written,
                "shuffleBytes": shuffle_bytes,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        name = d.pop("name")

        slot_ms = d.pop("slotMs")

        records_read = d.pop("recordsRead")

        records_written = d.pop("recordsWritten")

        shuffle_bytes = d.pop("shuffleBytes")

        big_query_job_stage_usage = cls(
            name=name,
            slot_ms=slot_ms,
            records_read=records_read,
            records_written=records_written,
            shuffle_bytes=shuffle_bytes,
        )

        return big_query_job_stage_usage
