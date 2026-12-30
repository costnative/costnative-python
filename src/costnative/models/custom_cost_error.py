from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.custom_cost_error_code import CustomCostErrorCode

T = TypeVar("T", bound="CustomCostError")


@_attrs_define
class CustomCostError:
    """
    Attributes:
        entry_index (int | None): The place of the entry in the batch's `costs`, counted from 0. Null for an upload, and
            when it is no single entry, as for lines that conflict.
        line_number (int | None): The row's line in the uploaded files, the header being line 1. Null for a batch, and
            when it is no single line.
        field (None | str): The field of the entry, or the column of the file, that is wrong. Null when it is no single
            one.
        reason (str): What is wrong, in one sentence for a person to read.
        code (CustomCostErrorCode | str | None): What is wrong, for a program to read: `invalid_value` when `field` does
            not hold what it must, `conflicting_lines` when lines were left out because another line holds their place, or
            the code for a file without the columns it needs. Null when only `reason` says it.
        params (dict[str, str] | None): The values `reason` names, by parameter. Null when it names none.
    """

    entry_index: int | None
    line_number: int | None
    field: None | str
    reason: str
    code: CustomCostErrorCode | str | None
    params: dict[str, str] | None

    def to_dict(self) -> dict[str, Any]:
        entry_index: int | None
        entry_index = self.entry_index

        line_number: int | None
        line_number = self.line_number

        field: None | str
        field = self.field

        reason = self.reason

        code: None | str
        code = self.code

        params: dict[str, str] | None
        params = self.params

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "entryIndex": entry_index,
                "lineNumber": line_number,
                "field": field,
                "reason": reason,
                "code": code,
                "params": params,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_entry_index(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        entry_index = _parse_entry_index(d.pop("entryIndex"))

        def _parse_line_number(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        line_number = _parse_line_number(d.pop("lineNumber"))

        def _parse_field(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        field = _parse_field(d.pop("field"))

        reason = d.pop("reason")

        def _parse_code(data: object) -> CustomCostErrorCode | str | None:
            if data is None:
                return data
            return cast(CustomCostErrorCode | str | None, data)

        code = _parse_code(d.pop("code"))

        def _parse_params(data: object) -> dict[str, str] | None:
            if data is None:
                return data
            return cast(dict[str, str] | None, data)

        params = _parse_params(d.pop("params"))

        custom_cost_error = cls(
            entry_index=entry_index,
            line_number=line_number,
            field=field,
            reason=reason,
            code=code,
            params=params,
        )

        return custom_cost_error
