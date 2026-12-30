from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_instant

T = TypeVar("T", bound="BigQueryJob")


@_attrs_define
class BigQueryJob:
    """
    Attributes:
        project_id (str): The ID of the Google Cloud project the job ran in.
        location (str): The BigQuery location the job ran in, such as `EU`.
        job_id (str): Google's ID of the job. It is unique only within its project and location.
        created_at (datetime.datetime): When the job was created. Its cost counts on that UTC day.
        statement_type (None | str): Google's name for the kind of statement, such as `SELECT`. Null when Google names
            none.
        is_on_reservation (bool): Whether the job ran on a reservation and is priced by its slots. `false` when it is
            priced on demand, by the data billed.
        is_cache_hit (bool): Whether the job was answered from Google's cache, which costs nothing.
        error_reason (None | str): Google's code for why the job failed or was stopped, such as `stopped`. Null when it
            succeeded.
        labels (dict[str, str]): The job's labels, such as dbt's `node_id`. A label whose tag key the token may not read
            is left out.
    """

    project_id: str
    location: str
    job_id: str
    created_at: datetime.datetime
    statement_type: None | str
    is_on_reservation: bool
    is_cache_hit: bool
    error_reason: None | str
    labels: dict[str, str]

    def to_dict(self) -> dict[str, Any]:
        project_id = self.project_id

        location = self.location

        job_id = self.job_id

        created_at = sent_instant("created_at", self.created_at)

        statement_type: None | str
        statement_type = self.statement_type

        is_on_reservation = self.is_on_reservation

        is_cache_hit = self.is_cache_hit

        error_reason: None | str
        error_reason = self.error_reason

        labels = self.labels

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "projectId": project_id,
                "location": location,
                "jobId": job_id,
                "createdAt": created_at,
                "statementType": statement_type,
                "isOnReservation": is_on_reservation,
                "isCacheHit": is_cache_hit,
                "errorReason": error_reason,
                "labels": labels,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        project_id = d.pop("projectId")

        location = d.pop("location")

        job_id = d.pop("jobId")

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))

        def _parse_statement_type(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        statement_type = _parse_statement_type(d.pop("statementType"))

        is_on_reservation = d.pop("isOnReservation")

        is_cache_hit = d.pop("isCacheHit")

        def _parse_error_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        error_reason = _parse_error_reason(d.pop("errorReason"))

        labels = d.pop("labels")

        big_query_job = cls(
            project_id=project_id,
            location=location,
            job_id=job_id,
            created_at=created_at,
            statement_type=statement_type,
            is_on_reservation=is_on_reservation,
            is_cache_hit=is_cache_hit,
            error_reason=error_reason,
            labels=labels,
        )

        return big_query_job
