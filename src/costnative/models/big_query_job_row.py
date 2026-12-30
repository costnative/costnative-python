from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object

if TYPE_CHECKING:
    from ..models.big_query_job import BigQueryJob


T = TypeVar("T", bound="BigQueryJobRow")


@_attrs_define
class BigQueryJobRow:
    """
    Attributes:
        job (BigQueryJob | None): The job. Null when the jobs are grouped by a label.
        label_value (None | str): The value of the label the jobs are grouped by. Null for the jobs without the label,
            and when they are not grouped.
        job_count (int): How many jobs the figures cover. `1` for a single job.
        cost (None | str): The jobs' share of what Google billed for queries on their days, by the bytes billed on
            demand and by the slot time on a reservation. Null when it is not known, and `0` when nothing was billed for
            them.
        job_without_cost_count (int): How many of the jobs have no price on the bill yet. The cost leaves them out.
        slot_hours (float): The computing the jobs used, in slot-hours. One slot at work for one hour is one.
        tebibytes_billed (float): The data Google billed the jobs for, in tebibytes.
        compute_intensity (float | None): The slot-hours for each tebibyte billed. A high figure points to heavy joins
            or sorting. Null when no data was billed.
        duration_ms (int): How long the jobs ran, added together, in milliseconds.
    """

    job: BigQueryJob | None
    label_value: None | str
    job_count: int
    cost: None | str
    job_without_cost_count: int
    slot_hours: float
    tebibytes_billed: float
    compute_intensity: float | None
    duration_ms: int

    def to_dict(self) -> dict[str, Any]:
        from ..models.big_query_job import BigQueryJob

        job: dict[str, Any] | None
        if isinstance(self.job, (BigQueryJob, Mapping)):
            job = sent_object("job", self.job)

        else:
            job = self.job

        label_value: None | str
        label_value = self.label_value

        job_count = self.job_count

        cost: None | str
        cost = self.cost

        job_without_cost_count = self.job_without_cost_count

        slot_hours = self.slot_hours

        tebibytes_billed = self.tebibytes_billed

        compute_intensity: float | None
        compute_intensity = self.compute_intensity

        duration_ms = self.duration_ms

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "job": job,
                "labelValue": label_value,
                "jobCount": job_count,
                "cost": cost,
                "jobWithoutCostCount": job_without_cost_count,
                "slotHours": slot_hours,
                "tebibytesBilled": tebibytes_billed,
                "computeIntensity": compute_intensity,
                "durationMs": duration_ms,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.big_query_job import BigQueryJob

        d = dict(src_dict)

        def _parse_job(data: object) -> BigQueryJob | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                job_type_0 = BigQueryJob.from_dict(data)

                return job_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BigQueryJob | None, data)

        job = _parse_job(d.pop("job"))

        def _parse_label_value(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        label_value = _parse_label_value(d.pop("labelValue"))

        job_count = d.pop("jobCount")

        def _parse_cost(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        cost = _parse_cost(d.pop("cost"))

        job_without_cost_count = d.pop("jobWithoutCostCount")

        slot_hours = d.pop("slotHours")

        tebibytes_billed = d.pop("tebibytesBilled")

        def _parse_compute_intensity(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        compute_intensity = _parse_compute_intensity(d.pop("computeIntensity"))

        duration_ms = d.pop("durationMs")

        big_query_job_row = cls(
            job=job,
            label_value=label_value,
            job_count=job_count,
            cost=cost,
            job_without_cost_count=job_without_cost_count,
            slot_hours=slot_hours,
            tebibytes_billed=tebibytes_billed,
            compute_intensity=compute_intensity,
            duration_ms=duration_ms,
        )

        return big_query_job_row
