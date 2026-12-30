from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object

if TYPE_CHECKING:
    from ..models.signed_data_processing_agreement import SignedDataProcessingAgreement


T = TypeVar("T", bound="DataProcessingAgreementStatus")


@_attrs_define
class DataProcessingAgreementStatus:
    """
    Attributes:
        is_included (bool): Whether the organization's plan comes with a signed data processing agreement.
        is_in_force (bool): Whether an agreement is in force.
        current (None | SignedDataProcessingAgreement): The agreement in force. Null when there is none.
        history (list[SignedDataProcessingAgreement]): Every agreement on record, the latest signed first.
    """

    is_included: bool
    is_in_force: bool
    current: None | SignedDataProcessingAgreement
    history: list[SignedDataProcessingAgreement]

    def to_dict(self) -> dict[str, Any]:
        from ..models.signed_data_processing_agreement import (
            SignedDataProcessingAgreement,
        )

        is_included = self.is_included

        is_in_force = self.is_in_force

        current: dict[str, Any] | None
        if isinstance(self.current, (SignedDataProcessingAgreement, Mapping)):
            current = sent_object("current", self.current)

        else:
            current = self.current

        history = []
        for history_item_data in self.history:
            history_item = sent_object("history_item_data", history_item_data)

            history.append(history_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "isIncluded": is_included,
                "isInForce": is_in_force,
                "current": current,
                "history": history,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.signed_data_processing_agreement import (
            SignedDataProcessingAgreement,
        )

        d = dict(src_dict)
        is_included = d.pop("isIncluded")

        is_in_force = d.pop("isInForce")

        def _parse_current(data: object) -> None | SignedDataProcessingAgreement:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                current_type_0 = SignedDataProcessingAgreement.from_dict(data)

                return current_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SignedDataProcessingAgreement, data)

        current = _parse_current(d.pop("current"))

        history = []
        _history = d.pop("history")
        for history_item_data in _history:
            history_item = SignedDataProcessingAgreement.from_dict(history_item_data)

            history.append(history_item)

        data_processing_agreement_status = cls(
            is_included=is_included,
            is_in_force=is_in_force,
            current=current,
            history=history,
        )

        return data_processing_agreement_status
