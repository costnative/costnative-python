from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="ResendReportScheduleRunRequest")


@_attrs_define
class ResendReportScheduleRunRequest:
    """
    Attributes:
        channel_ids (list[str] | None | Unset): The notification channels to send the run's message to again: those it
            failed to reach and those it was never sent to. Left out, it goes to every channel it failed to reach. An empty
            list is refused. At most 20.
    """

    channel_ids: list[str] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        channel_ids: list[str] | None | Unset
        if isinstance(self.channel_ids, Unset):
            channel_ids = UNSET
        elif isinstance(self.channel_ids, list):
            channel_ids = self.channel_ids

        else:
            channel_ids = self.channel_ids

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if channel_ids is not UNSET:
            field_dict["channelIds"] = channel_ids

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_channel_ids(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                channel_ids_type_0 = cast(list[str], data)

                return channel_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        channel_ids = _parse_channel_ids(d.pop("channelIds", UNSET))

        resend_report_schedule_run_request = cls(
            channel_ids=channel_ids,
        )

        return resend_report_schedule_run_request
