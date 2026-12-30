from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_instant
from ..models.report_rule_type import ReportRuleType

T = TypeVar("T", bound="RecordedMonthRuleChange")


@_attrs_define
class RecordedMonthRuleChange:
    """
    Attributes:
        type_ (ReportRuleType | str): What changed: `allocationRule`, `segment`, `virtualTag` or `costAdjustment`.
        id (str): The ID of the allocation rule, segment, virtual tag or cost adjustment.
        name (None | str): Its name, for a segment a team owns the team's. Null for a segment without a name, such as
            the shared one left unnamed.
        changed_at (datetime.datetime): When it was last created, changed or deleted.
        is_deleted (bool): Whether it was deleted.
    """

    type_: ReportRuleType | str
    id: str
    name: None | str
    changed_at: datetime.datetime
    is_deleted: bool

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        id = self.id

        name: None | str
        name = self.name

        changed_at = sent_instant("changed_at", self.changed_at)

        is_deleted = self.is_deleted

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "type": type_,
                "id": id,
                "name": name,
                "changedAt": changed_at,
                "isDeleted": is_deleted,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        type_ = d.pop("type")

        id = d.pop("id")

        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))

        changed_at = datetime.datetime.fromisoformat(d.pop("changedAt"))

        is_deleted = d.pop("isDeleted")

        recorded_month_rule_change = cls(
            type_=type_,
            id=id,
            name=name,
            changed_at=changed_at,
            is_deleted=is_deleted,
        )

        return recorded_month_rule_change
