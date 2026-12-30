from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from ..models.savings_finding_status import SavingsFindingStatus

T = TypeVar("T", bound="BilledResourceSavingsFinding")


@_attrs_define
class BilledResourceSavingsFinding:
    """
    Attributes:
        savings_finding_id (str): The savings finding's ID.
        title (str): What the savings finding suggests, in one line.
        status (SavingsFindingStatus | str): Where the savings finding stands: `open` or `accepted`.
        estimated_monthly_saving (str): What acting on it is expected to save each month, in `currency`.
        currency (str): The currency of the saving, as an ISO 4217 code.
    """

    savings_finding_id: str
    title: str
    status: SavingsFindingStatus | str
    estimated_monthly_saving: str
    currency: str

    def to_dict(self) -> dict[str, Any]:
        savings_finding_id = self.savings_finding_id

        title = self.title

        status = self.status

        estimated_monthly_saving = self.estimated_monthly_saving

        currency = self.currency

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "savingsFindingId": savings_finding_id,
                "title": title,
                "status": status,
                "estimatedMonthlySaving": estimated_monthly_saving,
                "currency": currency,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        savings_finding_id = d.pop("savingsFindingId")

        title = d.pop("title")

        status = d.pop("status")

        estimated_monthly_saving = d.pop("estimatedMonthlySaving")

        currency = d.pop("currency")

        billed_resource_savings_finding = cls(
            savings_finding_id=savings_finding_id,
            title=title,
            status=status,
            estimated_monthly_saving=estimated_monthly_saving,
            currency=currency,
        )

        return billed_resource_savings_finding
