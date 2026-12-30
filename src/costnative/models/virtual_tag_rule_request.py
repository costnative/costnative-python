from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="VirtualTagRuleRequest")


@_attrs_define
class VirtualTagRuleRequest:
    """
    Attributes:
        value (str): The value the rule gives the cost it matches. At most 256 characters.
        filter_ (str): Which cost the rule matches, as CQL such as `costs.provider = 'aws' AND costs.region LIKE 'eu-%'`
            or as the cost filter document in a JSON string. `OR` is refused, so write each alternative as a rule of its
            own. A segment, a connection, tag compliance and a lookup column are refused too. All rules together hold at
            most 50 conditions, and the definition's keys, values and filter values together at most 32 KiB.
    """

    value: str
    filter_: str

    def to_dict(self) -> dict[str, Any]:
        value = self.value

        filter_ = self.filter_

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "value": value,
                "filter": filter_,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        value = d.pop("value")

        filter_ = d.pop("filter")

        virtual_tag_rule_request = cls(
            value=value,
            filter_=filter_,
        )

        return virtual_tag_rule_request
