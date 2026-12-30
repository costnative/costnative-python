from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_day, sent_instant

T = TypeVar("T", bound="SignedDataProcessingAgreement")


@_attrs_define
class SignedDataProcessingAgreement:
    """
    Attributes:
        id (str): The agreement's ID.
        document_version (str): The version of the document that was signed.
        signed_date (datetime.date): The day it was signed.
        signed_by_name (str): The name of the person who signed for your organization.
        signed_by_role (str): That person's role in your organization.
        recorded_at (datetime.datetime): When Costnative recorded the agreement.
        is_current (bool): Whether this is the agreement in force.
        superseded_at (datetime.datetime | None): When a later agreement replaced it. Null while it is in force.
    """

    id: str
    document_version: str
    signed_date: datetime.date
    signed_by_name: str
    signed_by_role: str
    recorded_at: datetime.datetime
    is_current: bool
    superseded_at: datetime.datetime | None

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        document_version = self.document_version

        signed_date = sent_day("signed_date", self.signed_date)

        signed_by_name = self.signed_by_name

        signed_by_role = self.signed_by_role

        recorded_at = sent_instant("recorded_at", self.recorded_at)

        is_current = self.is_current

        superseded_at: None | str
        if isinstance(self.superseded_at, datetime.datetime):
            superseded_at = sent_instant("superseded_at", self.superseded_at)

        else:
            superseded_at = self.superseded_at

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "documentVersion": document_version,
                "signedDate": signed_date,
                "signedByName": signed_by_name,
                "signedByRole": signed_by_role,
                "recordedAt": recorded_at,
                "isCurrent": is_current,
                "supersededAt": superseded_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        document_version = d.pop("documentVersion")

        signed_date = datetime.date.fromisoformat(d.pop("signedDate"))

        signed_by_name = d.pop("signedByName")

        signed_by_role = d.pop("signedByRole")

        recorded_at = datetime.datetime.fromisoformat(d.pop("recordedAt"))

        is_current = d.pop("isCurrent")

        def _parse_superseded_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                superseded_at_type_0 = datetime.datetime.fromisoformat(data)

                return superseded_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        superseded_at = _parse_superseded_at(d.pop("supersededAt"))

        signed_data_processing_agreement = cls(
            id=id,
            document_version=document_version,
            signed_date=signed_date,
            signed_by_name=signed_by_name,
            signed_by_role=signed_by_role,
            recorded_at=recorded_at,
            is_current=is_current,
            superseded_at=superseded_at,
        )

        return signed_data_processing_agreement
