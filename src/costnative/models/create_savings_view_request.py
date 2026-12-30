from __future__ import annotations

import decimal
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_decimal
from ..models.savings_finding_rating import SavingsFindingRating
from ..models.savings_finding_source import SavingsFindingSource
from ..models.savings_finding_stage import SavingsFindingStage
from ..models.savings_finding_type import SavingsFindingType
from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateSavingsViewRequest")


@_attrs_define
class CreateSavingsViewRequest:
    """
    Attributes:
        workspace_id (str): The workspace to create the savings view in.
        name (str): The savings view's name. Spaces around it are dropped, and it cannot be blank. At most 200
            characters.
        stage (SavingsFindingStage | str): The stage of the savings queue the view opens: `toReview`, `inProgress`,
            `verified` or `closed`.
        sources (list[SavingsFindingSource | str] | None | Unset): Where the view's savings findings come from, such as
            `manual` for the workspace's own or `awsCostOptimizationHub`, each named once. Left out or null, every source
            counts.
        types (list[SavingsFindingType | str] | None | Unset): What the view's savings findings ask for, such as
            `rightsizing`, `idle` or `commitmentPurchase`, each named once. Left out or null, every kind counts.
        connection_ids (list[str] | None | Unset): The connections whose savings findings the view lists, each one the
            workspace reads and named once. Left out or null, every connection counts. From 1 to 50.
        min_monthly_saving (decimal.Decimal | str | None | Unset): The smallest estimated monthly saving the view lists,
            compared in each savings finding's own currency. Left out, every saving counts. 0 or more, below 10^20 and with
            at most 8 decimal places.
        account_ids (list[str] | None | Unset): The accounts, subscriptions, projects or clusters whose savings findings
            the view lists, as a finding's `accountId` names them, whatever the casing. Left out or null, every account
            counts. At most 50, each named once and of 1 to 256 characters.
        regions (list[str] | None | Unset): The regions whose savings findings the view lists, as a finding's `region`
            names them, whatever the casing. Left out or null, every region counts, and so do findings without one. At most
            50, each named once and of 1 to 256 characters.
        found_within_days (int | None | Unset): How many days back the view lists savings findings from, by the UTC day
            each was found, today included. Left out, every finding counts. From 1 to 365.
        owner_segment_id (None | str | Unset): The segment whose savings findings the view lists, without those assigned
            to another owner. Only one of `owner_segment_id`, `owner_name` and `without_owner` can be set.
        owner_name (None | str | Unset): The assigned owner whose savings findings the view lists, whatever the casing.
            Only one of `owner_segment_id`, `owner_name` and `without_owner` can be set. Spaces around it are dropped, and
            it cannot be blank. At most 200 characters.
        without_owner (bool | Unset): Whether the view lists only savings findings that have neither an assigned owner
            nor a segment. Left out, it is `false`. Only one of `owner_segment_id`, `owner_name` and `without_owner` can be
            set.
        efforts (list[SavingsFindingRating | str] | None | Unset): The efforts of the savings findings the view lists:
            `low`, `medium` or `high`, each named once. Left out or null, every effort counts.
    """

    workspace_id: str
    name: str
    stage: SavingsFindingStage | str
    sources: list[SavingsFindingSource | str] | None | Unset = UNSET
    types: list[SavingsFindingType | str] | None | Unset = UNSET
    connection_ids: list[str] | None | Unset = UNSET
    min_monthly_saving: decimal.Decimal | str | None | Unset = UNSET
    account_ids: list[str] | None | Unset = UNSET
    regions: list[str] | None | Unset = UNSET
    found_within_days: int | None | Unset = UNSET
    owner_segment_id: None | str | Unset = UNSET
    owner_name: None | str | Unset = UNSET
    without_owner: bool | Unset = UNSET
    efforts: list[SavingsFindingRating | str] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        workspace_id = self.workspace_id

        name = self.name

        stage = self.stage

        sources: list[str] | None | Unset
        if isinstance(self.sources, Unset):
            sources = UNSET
        elif isinstance(self.sources, list):
            sources = self.sources

        else:
            sources = self.sources

        types: list[str] | None | Unset
        if isinstance(self.types, Unset):
            types = UNSET
        elif isinstance(self.types, list):
            types = self.types

        else:
            types = self.types

        connection_ids: list[str] | None | Unset
        if isinstance(self.connection_ids, Unset):
            connection_ids = UNSET
        elif isinstance(self.connection_ids, list):
            connection_ids = self.connection_ids

        else:
            connection_ids = self.connection_ids

        min_monthly_saving: None | str | Unset
        if isinstance(self.min_monthly_saving, Unset):
            min_monthly_saving = UNSET
        elif isinstance(self.min_monthly_saving, (decimal.Decimal, float, int)):
            min_monthly_saving = sent_decimal(
                "min_monthly_saving", self.min_monthly_saving
            )

        else:
            min_monthly_saving = self.min_monthly_saving

        account_ids: list[str] | None | Unset
        if isinstance(self.account_ids, Unset):
            account_ids = UNSET
        elif isinstance(self.account_ids, list):
            account_ids = self.account_ids

        else:
            account_ids = self.account_ids

        regions: list[str] | None | Unset
        if isinstance(self.regions, Unset):
            regions = UNSET
        elif isinstance(self.regions, list):
            regions = self.regions

        else:
            regions = self.regions

        found_within_days: int | None | Unset
        if isinstance(self.found_within_days, Unset):
            found_within_days = UNSET
        else:
            found_within_days = self.found_within_days

        owner_segment_id: None | str | Unset
        if isinstance(self.owner_segment_id, Unset):
            owner_segment_id = UNSET
        else:
            owner_segment_id = self.owner_segment_id

        owner_name: None | str | Unset
        if isinstance(self.owner_name, Unset):
            owner_name = UNSET
        else:
            owner_name = self.owner_name

        without_owner = self.without_owner

        efforts: list[str] | None | Unset
        if isinstance(self.efforts, Unset):
            efforts = UNSET
        elif isinstance(self.efforts, list):
            efforts = self.efforts

        else:
            efforts = self.efforts

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "workspaceId": workspace_id,
                "name": name,
                "stage": stage,
            }
        )
        if sources is not UNSET:
            field_dict["sources"] = sources
        if types is not UNSET:
            field_dict["types"] = types
        if connection_ids is not UNSET:
            field_dict["connectionIds"] = connection_ids
        if min_monthly_saving is not UNSET:
            field_dict["minMonthlySaving"] = min_monthly_saving
        if account_ids is not UNSET:
            field_dict["accountIds"] = account_ids
        if regions is not UNSET:
            field_dict["regions"] = regions
        if found_within_days is not UNSET:
            field_dict["foundWithinDays"] = found_within_days
        if owner_segment_id is not UNSET:
            field_dict["ownerSegmentId"] = owner_segment_id
        if owner_name is not UNSET:
            field_dict["ownerName"] = owner_name
        if without_owner is not UNSET:
            field_dict["withoutOwner"] = without_owner
        if efforts is not UNSET:
            field_dict["efforts"] = efforts

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        workspace_id = d.pop("workspaceId")

        name = d.pop("name")

        stage = d.pop("stage")

        def _parse_sources(
            data: object,
        ) -> list[SavingsFindingSource | str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                sources_type_0 = cast(list[SavingsFindingSource | str], data)

                return sources_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[SavingsFindingSource | str] | None | Unset, data)

        sources = _parse_sources(d.pop("sources", UNSET))

        def _parse_types(data: object) -> list[SavingsFindingType | str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                types_type_0 = cast(list[SavingsFindingType | str], data)

                return types_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[SavingsFindingType | str] | None | Unset, data)

        types = _parse_types(d.pop("types", UNSET))

        def _parse_connection_ids(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                connection_ids_type_0 = cast(list[str], data)

                return connection_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        connection_ids = _parse_connection_ids(d.pop("connectionIds", UNSET))

        def _parse_min_monthly_saving(
            data: object,
        ) -> decimal.Decimal | str | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(decimal.Decimal | str | None | Unset, data)

        min_monthly_saving = _parse_min_monthly_saving(d.pop("minMonthlySaving", UNSET))

        def _parse_account_ids(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                account_ids_type_0 = cast(list[str], data)

                return account_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        account_ids = _parse_account_ids(d.pop("accountIds", UNSET))

        def _parse_regions(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                regions_type_0 = cast(list[str], data)

                return regions_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        regions = _parse_regions(d.pop("regions", UNSET))

        def _parse_found_within_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        found_within_days = _parse_found_within_days(d.pop("foundWithinDays", UNSET))

        def _parse_owner_segment_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        owner_segment_id = _parse_owner_segment_id(d.pop("ownerSegmentId", UNSET))

        def _parse_owner_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        owner_name = _parse_owner_name(d.pop("ownerName", UNSET))

        without_owner = d.pop("withoutOwner", UNSET)

        def _parse_efforts(
            data: object,
        ) -> list[SavingsFindingRating | str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                efforts_type_0 = cast(list[SavingsFindingRating | str], data)

                return efforts_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[SavingsFindingRating | str] | None | Unset, data)

        efforts = _parse_efforts(d.pop("efforts", UNSET))

        create_savings_view_request = cls(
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
        )

        return create_savings_view_request
