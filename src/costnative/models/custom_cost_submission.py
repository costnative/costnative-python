from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define

from .._values import sent_object

if TYPE_CHECKING:
    from ..models.custom_cost_error import CustomCostError


T = TypeVar("T", bound="CustomCostSubmission")


@_attrs_define
class CustomCostSubmission:
    """
    Attributes:
        batch_id (str): The ID of this submission. A repeat under the same `Idempotency-Key` answers the same one.
        total_row_count (int): How many entries the request held.
        accepted_row_count (int): How many entries were saved on every day they charge.
        rejected_row_count (int): How many entries were refused, or conflicted with another line on at least one day
            they charge.
        errors (list[CustomCostError]): What was wrong with the entries that were not accepted. Empty when every one
            was.
    """

    batch_id: str
    total_row_count: int
    accepted_row_count: int
    rejected_row_count: int
    errors: list[CustomCostError]

    def to_dict(self) -> dict[str, Any]:
        batch_id = self.batch_id

        total_row_count = self.total_row_count

        accepted_row_count = self.accepted_row_count

        rejected_row_count = self.rejected_row_count

        errors = []
        for errors_item_data in self.errors:
            errors_item = sent_object("errors_item_data", errors_item_data)

            errors.append(errors_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "batchId": batch_id,
                "totalRowCount": total_row_count,
                "acceptedRowCount": accepted_row_count,
                "rejectedRowCount": rejected_row_count,
                "errors": errors,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.custom_cost_error import CustomCostError

        d = dict(src_dict)
        batch_id = d.pop("batchId")

        total_row_count = d.pop("totalRowCount")

        accepted_row_count = d.pop("acceptedRowCount")

        rejected_row_count = d.pop("rejectedRowCount")

        errors = []
        _errors = d.pop("errors")
        for errors_item_data in _errors:
            errors_item = CustomCostError.from_dict(errors_item_data)

            errors.append(errors_item)

        custom_cost_submission = cls(
            batch_id=batch_id,
            total_row_count=total_row_count,
            accepted_row_count=accepted_row_count,
            rejected_row_count=rejected_row_count,
            errors=errors,
        )

        return custom_cost_submission
