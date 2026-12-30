from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_instant
from ..models.big_query_project_outcome import BigQueryProjectOutcome

T = TypeVar("T", bound="BigQueryJobProject")


@_attrs_define
class BigQueryJobProject:
    """
    Attributes:
        project_id (str): The ID of the Google Cloud project.
        location (str): The BigQuery location whose jobs are read, such as `EU`.
        outcome (BigQueryProjectOutcome | str): How the last read went: `collected`, `notConfigured` when the
            connection's setting is not valid, or `refused` by Google.
        detail (None | str): What to do about it, in words for a person to read. Null when the jobs were read.
        collected_at (datetime.datetime): When the jobs were last read.
    """

    project_id: str
    location: str
    outcome: BigQueryProjectOutcome | str
    detail: None | str
    collected_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        project_id = self.project_id

        location = self.location

        outcome = self.outcome

        detail: None | str
        detail = self.detail

        collected_at = sent_instant("collected_at", self.collected_at)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "projectId": project_id,
                "location": location,
                "outcome": outcome,
                "detail": detail,
                "collectedAt": collected_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        project_id = d.pop("projectId")

        location = d.pop("location")

        outcome = d.pop("outcome")

        def _parse_detail(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        detail = _parse_detail(d.pop("detail"))

        collected_at = datetime.datetime.fromisoformat(d.pop("collectedAt"))

        big_query_job_project = cls(
            project_id=project_id,
            location=location,
            outcome=outcome,
            detail=detail,
            collected_at=collected_at,
        )

        return big_query_job_project
