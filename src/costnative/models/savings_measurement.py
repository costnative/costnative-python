from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_instant
from ..models.savings_verification_outcome import SavingsVerificationOutcome

T = TypeVar("T", bound="SavingsMeasurement")


@_attrs_define
class SavingsMeasurement:
    """
    Attributes:
        outcome (SavingsVerificationOutcome | str): What it found: `realized`, `partial` for less than estimated,
            `notRealized`, or `inconclusive` when the change cannot be told apart from the rest, which leaves the savings
            finding's status as it is.
        filter_query (str): The cost it read, as CQL.
        monthly_saving (None | str): The monthly saving it worked out, whatever its outcome. Null when it worked out
            none.
        measured_at (datetime.datetime): When it was made.
    """

    outcome: SavingsVerificationOutcome | str
    filter_query: str
    monthly_saving: None | str
    measured_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        outcome = self.outcome

        filter_query = self.filter_query

        monthly_saving: None | str
        monthly_saving = self.monthly_saving

        measured_at = sent_instant("measured_at", self.measured_at)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "outcome": outcome,
                "filterQuery": filter_query,
                "monthlySaving": monthly_saving,
                "measuredAt": measured_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        outcome = d.pop("outcome")

        filter_query = d.pop("filterQuery")

        def _parse_monthly_saving(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        monthly_saving = _parse_monthly_saving(d.pop("monthlySaving"))

        measured_at = datetime.datetime.fromisoformat(d.pop("measuredAt"))

        savings_measurement = cls(
            outcome=outcome,
            filter_query=filter_query,
            monthly_saving=monthly_saving,
            measured_at=measured_at,
        )

        return savings_measurement
