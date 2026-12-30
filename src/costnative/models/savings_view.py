from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._values import sent_instant
from ..models.savings_finding_rating import SavingsFindingRating
from ..models.savings_finding_source import SavingsFindingSource
from ..models.savings_finding_stage import SavingsFindingStage
from ..models.savings_finding_type import SavingsFindingType

T = TypeVar("T", bound="SavingsView")


@_attrs_define
class SavingsView:
    """
    Attributes:
        id (str): The savings view's ID.
        workspace_id (str): The workspace the savings view is in.
        name (str): The savings view's name.
        stage (SavingsFindingStage | str): The stage of the savings queue the view opens: `toReview`, `inProgress`,
            `verified` or `closed`.
        sources (list[SavingsFindingSource | str] | None): Where the view's savings findings come from, such as `manual`
            for the workspace's own or `awsCostOptimizationHub`. Null when every source counts.
        types (list[SavingsFindingType | str] | None): What the view's savings findings ask for, such as `rightsizing`,
            `idle` or `commitmentPurchase`. Null when every kind counts.
        connection_ids (list[str] | None): The connections whose savings findings the view lists. They can name one that
            was removed. Null when every connection counts.
        min_monthly_saving (None | str): The smallest estimated monthly saving the view lists, compared in each savings
            finding's own currency. Null when every saving counts.
        account_ids (list[str] | None): The accounts, subscriptions, projects or clusters whose savings findings the
            view lists. Null when every account counts.
        regions (list[str] | None): The regions whose savings findings the view lists. Null when every region counts.
        found_within_days (int | None): How many days back the view lists savings findings from, by the UTC day each was
            found, today included. Null when every finding counts.
        owner_segment_id (None | str): The segment whose savings findings the view lists, without those assigned to
            another owner. A view of a deleted segment lists none. Null when the view does not go by segment.
        owner_name (None | str): The assigned owner whose savings findings the view lists. Null when the view does not
            go by assigned owner.
        without_owner (bool): Whether the view lists only savings findings that have neither an assigned owner nor a
            segment.
        efforts (list[SavingsFindingRating | str] | None): The efforts of the savings findings the view lists: `low`,
            `medium` or `high`. Null when every effort counts.
        created_at (datetime.datetime): When the savings view was created.
        updated_at (datetime.datetime | None): When the savings view last changed. Null before the first change.
    """

    id: str
    workspace_id: str
    name: str
    stage: SavingsFindingStage | str
    sources: list[SavingsFindingSource | str] | None
    types: list[SavingsFindingType | str] | None
    connection_ids: list[str] | None
    min_monthly_saving: None | str
    account_ids: list[str] | None
    regions: list[str] | None
    found_within_days: int | None
    owner_segment_id: None | str
    owner_name: None | str
    without_owner: bool
    efforts: list[SavingsFindingRating | str] | None
    created_at: datetime.datetime
    updated_at: datetime.datetime | None

    etag: str | None = _attrs_field(init=False, default=None, eq=False, repr=False)
    """The version this answer holds, for ``if_match``. ``None`` on one read from a list."""

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        workspace_id = self.workspace_id

        name = self.name

        stage = self.stage

        sources: list[str] | None
        if isinstance(self.sources, list):
            sources = self.sources

        else:
            sources = self.sources

        types: list[str] | None
        if isinstance(self.types, list):
            types = self.types

        else:
            types = self.types

        connection_ids: list[str] | None
        if isinstance(self.connection_ids, list):
            connection_ids = self.connection_ids

        else:
            connection_ids = self.connection_ids

        min_monthly_saving: None | str
        min_monthly_saving = self.min_monthly_saving

        account_ids: list[str] | None
        if isinstance(self.account_ids, list):
            account_ids = self.account_ids

        else:
            account_ids = self.account_ids

        regions: list[str] | None
        if isinstance(self.regions, list):
            regions = self.regions

        else:
            regions = self.regions

        found_within_days: int | None
        found_within_days = self.found_within_days

        owner_segment_id: None | str
        owner_segment_id = self.owner_segment_id

        owner_name: None | str
        owner_name = self.owner_name

        without_owner = self.without_owner

        efforts: list[str] | None
        if isinstance(self.efforts, list):
            efforts = self.efforts

        else:
            efforts = self.efforts

        created_at = sent_instant("created_at", self.created_at)

        updated_at: None | str
        if isinstance(self.updated_at, datetime.datetime):
            updated_at = sent_instant("updated_at", self.updated_at)

        else:
            updated_at = self.updated_at

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "workspaceId": workspace_id,
                "name": name,
                "stage": stage,
                "sources": sources,
                "types": types,
                "connectionIds": connection_ids,
                "minMonthlySaving": min_monthly_saving,
                "accountIds": account_ids,
                "regions": regions,
                "foundWithinDays": found_within_days,
                "ownerSegmentId": owner_segment_id,
                "ownerName": owner_name,
                "withoutOwner": without_owner,
                "efforts": efforts,
                "createdAt": created_at,
                "updatedAt": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        workspace_id = d.pop("workspaceId")

        name = d.pop("name")

        stage = d.pop("stage")

        def _parse_sources(data: object) -> list[SavingsFindingSource | str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                sources_type_0 = cast(list[SavingsFindingSource | str], data)

                return sources_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[SavingsFindingSource | str] | None, data)

        sources = _parse_sources(d.pop("sources"))

        def _parse_types(data: object) -> list[SavingsFindingType | str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                types_type_0 = cast(list[SavingsFindingType | str], data)

                return types_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[SavingsFindingType | str] | None, data)

        types = _parse_types(d.pop("types"))

        def _parse_connection_ids(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                connection_ids_type_0 = cast(list[str], data)

                return connection_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        connection_ids = _parse_connection_ids(d.pop("connectionIds"))

        def _parse_min_monthly_saving(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        min_monthly_saving = _parse_min_monthly_saving(d.pop("minMonthlySaving"))

        def _parse_account_ids(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                account_ids_type_0 = cast(list[str], data)

                return account_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        account_ids = _parse_account_ids(d.pop("accountIds"))

        def _parse_regions(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                regions_type_0 = cast(list[str], data)

                return regions_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        regions = _parse_regions(d.pop("regions"))

        def _parse_found_within_days(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        found_within_days = _parse_found_within_days(d.pop("foundWithinDays"))

        def _parse_owner_segment_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        owner_segment_id = _parse_owner_segment_id(d.pop("ownerSegmentId"))

        def _parse_owner_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        owner_name = _parse_owner_name(d.pop("ownerName"))

        without_owner = d.pop("withoutOwner")

        def _parse_efforts(data: object) -> list[SavingsFindingRating | str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                efforts_type_0 = cast(list[SavingsFindingRating | str], data)

                return efforts_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[SavingsFindingRating | str] | None, data)

        efforts = _parse_efforts(d.pop("efforts"))

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))

        def _parse_updated_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = datetime.datetime.fromisoformat(data)

                return updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        updated_at = _parse_updated_at(d.pop("updatedAt"))

        savings_view = cls(
            id=id,
            workspace_id=workspace_id,
            name=name,
            stage=stage,
            sources=sources,
            types=types,
            connection_ids=connection_ids,
            min_monthly_saving=min_monthly_saving,
            account_ids=account_ids,
            regions=regions,
            found_within_days=found_within_days,
            owner_segment_id=owner_segment_id,
            owner_name=owner_name,
            without_owner=without_owner,
            efforts=efforts,
            created_at=created_at,
            updated_at=updated_at,
        )

        return savings_view
