from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object

if TYPE_CHECKING:
    from ..models.big_query_job import BigQueryJob
    from ..models.big_query_live_job import BigQueryLiveJob


T = TypeVar("T", bound="BigQueryJobDetail")


@_attrs_define
class BigQueryJobDetail:
    """
    Attributes:
        currency (None | str): The currency of the job's cost, as an ISO 4217 code. Null when the day holds more than
            one currency and the workspace converts none.
        job (BigQueryJob): What Google states of the job.
        cost (None | str): The job's share of what Google billed for queries on its day, by the bytes billed on demand
            and by the slot time on a reservation. Null when it is not known, and `0` when nothing was billed for it.
        slot_hours (float): The computing the job used, in slot-hours. One slot at work for one hour is one.
        tebibytes_billed (float): The data Google billed the job for, in tebibytes.
        compute_intensity (float | None): The slot-hours for each tebibyte billed. A high figure points to heavy joins
            or sorting. Null when no data was billed.
        duration_ms (int): How long the job ran, in milliseconds.
        live (BigQueryLiveJob): The job's statement, tables and stages, read from Google for this request alone.
    """

    currency: None | str
    job: BigQueryJob
    cost: None | str
    slot_hours: float
    tebibytes_billed: float
    compute_intensity: float | None
    duration_ms: int
    live: BigQueryLiveJob

    def to_dict(self) -> dict[str, Any]:
        currency: None | str
        currency = self.currency

        job = sent_object("job", self.job)

        cost: None | str
        cost = self.cost

        slot_hours = self.slot_hours

        tebibytes_billed = self.tebibytes_billed

        compute_intensity: float | None
        compute_intensity = self.compute_intensity

        duration_ms = self.duration_ms

        live = sent_object("live", self.live)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "currency": currency,
                "job": job,
                "cost": cost,
                "slotHours": slot_hours,
                "tebibytesBilled": tebibytes_billed,
                "computeIntensity": compute_intensity,
                "durationMs": duration_ms,
                "live": live,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.big_query_job import BigQueryJob
        from ..models.big_query_live_job import BigQueryLiveJob

        d = dict(src_dict)

        def _parse_currency(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        currency = _parse_currency(d.pop("currency"))

        job = BigQueryJob.from_dict(d.pop("job"))

        def _parse_cost(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        cost = _parse_cost(d.pop("cost"))

        slot_hours = d.pop("slotHours")

        tebibytes_billed = d.pop("tebibytesBilled")

        def _parse_compute_intensity(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        compute_intensity = _parse_compute_intensity(d.pop("computeIntensity"))

        duration_ms = d.pop("durationMs")

        live = BigQueryLiveJob.from_dict(d.pop("live"))

        big_query_job_detail = cls(
            currency=currency,
            job=job,
            cost=cost,
            slot_hours=slot_hours,
            tebibytes_billed=tebibytes_billed,
            compute_intensity=compute_intensity,
            duration_ms=duration_ms,
            live=live,
        )

        return big_query_job_detail
