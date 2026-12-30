from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_instant
from ..models.provider_key import ProviderKey
from ..models.tag_key_visibility import TagKeyVisibility

T = TypeVar("T", bound="TagKey")


@_attrs_define
class TagKey:
    """
    Attributes:
        id (str): The tag key's ID.
        key (str): The key as the providers write it, such as `Environment`.
        providers (list[ProviderKey | str]): The providers whose cost carries the key, such as `aws`.
        last_seen_at (datetime.datetime | None): When an import last brought cost with the key. Null when that is not
            known.
        created_at (datetime.datetime): When the key was first found.
        visibility (TagKeyVisibility | str): Where the key stands in the menus to filter and group by: `shown`,
            `preferred` when it is listed first there and in this list, or `hidden` when it is left out of them.
        is_restricted (bool): Whether only those who may manage tag keys (`manageTagKeys`) can list the key and read
            cost by it. For everyone else such a read is refused with `tag_key_restricted`.
    """

    id: str
    key: str
    providers: list[ProviderKey | str]
    last_seen_at: datetime.datetime | None
    created_at: datetime.datetime
    visibility: TagKeyVisibility | str
    is_restricted: bool

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        key = self.key

        providers = self.providers

        last_seen_at: None | str
        if isinstance(self.last_seen_at, datetime.datetime):
            last_seen_at = sent_instant("last_seen_at", self.last_seen_at)

        else:
            last_seen_at = self.last_seen_at

        created_at = sent_instant("created_at", self.created_at)

        visibility = self.visibility

        is_restricted = self.is_restricted

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "key": key,
                "providers": providers,
                "lastSeenAt": last_seen_at,
                "createdAt": created_at,
                "visibility": visibility,
                "isRestricted": is_restricted,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        key = d.pop("key")

        providers = cast(list[ProviderKey | str], d.pop("providers"))

        def _parse_last_seen_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_seen_at_type_0 = datetime.datetime.fromisoformat(data)

                return last_seen_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        last_seen_at = _parse_last_seen_at(d.pop("lastSeenAt"))

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))

        visibility = d.pop("visibility")

        is_restricted = d.pop("isRestricted")

        tag_key = cls(
            id=id,
            key=key,
            providers=providers,
            last_seen_at=last_seen_at,
            created_at=created_at,
            visibility=visibility,
            is_restricted=is_restricted,
        )

        return tag_key
