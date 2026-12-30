from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._values import sent_instant, sent_object
from ..models.connection_authentication_method import ConnectionAuthenticationMethod
from ..models.connection_credential_status import ConnectionCredentialStatus
from ..models.connection_status import ConnectionStatus
from ..models.not_collecting_reason import NotCollectingReason
from ..models.provider_category import ProviderCategory
from ..models.provider_key import ProviderKey
from ..models.sync_failure_reason import SyncFailureReason
from ..models.sync_run_status import SyncRunStatus

if TYPE_CHECKING:
    from ..models.custom_provider_setup import CustomProviderSetup


T = TypeVar("T", bound="Connection")


@_attrs_define
class Connection:
    """
    Attributes:
        id (str): The connection's ID.
        category (ProviderCategory | str): What kind of provider it is: `cloud`, `platform`, `saas` or `custom`.
        provider (ProviderKey | str): The provider's key, such as `aws`.
        name (str): The connection's name, which is the provider's name until someone gives it another. Several
            connections may share one.
        description (None | str): What the connection is for, in the words of whoever keeps it. Null when it has none.
        status (ConnectionStatus | str): Where the connection stands: `pending`, `connecting`, `active`, `syncing`,
            `error` or `disabled`. A disabled one is not collected.
        account_id (None | str): The provider's own ID of the connected account, such as an AWS account ID or an Azure
            tenant ID. Null when none is known.
        last_sync_at (datetime.datetime | None): When the last collection ended, whether or not it brought cost. Null
            before the first.
        last_sync_status (None | SyncRunStatus | str): How the last collection ended: `completed`, `partiallyCompleted`
            when it left rows out, or `failed`. Null before the first.
        last_sync_failure_reason (None | SyncFailureReason | str): What made the last collection fail: `throttled`,
            `quotaExceeded`, `restatementRefused`, `collectionStopped` or `processingFailed`. Null when it did not fail, and
            for any other failure, which `last_sync_error_message` explains.
        last_sync_error_message (None | str): Why the last collection failed. Null when it did not.
        next_sync_at (datetime.datetime | None): When the next collection is due. Null when none is scheduled.
        not_collecting_reason (None | NotCollectingReason | str): Why an enabled connection collects nothing on its own:
            `connectionLimit` when your organization has more connections than its plan allows, or
            `automaticSyncOffInWorkspaces` when every workspace it feeds turned automatic syncing off. Null while nothing
            holds it back.
        sync_interval_minutes (int): How often the connection is collected on its own, in minutes. It is kept, and has
            no effect, while `is_automatic_sync_enabled` is `false`.
        is_automatic_sync_enabled (bool): Whether Costnative collects the connection on its own. Off, it is collected
            only on request.
        collect_hourly (bool): Whether the connection's cost is also kept by the UTC hour, for the past 62 days, to read
            with `granularity=hour`.
        repeats_connected_bill (bool): Whether totals and tracked spend leave the connection's cost out unless a read
            names it, because it repeats the bill of another connection.
        authentication_method (ConnectionAuthenticationMethod | str): How the connection signs in: `federated`, where
            your account trusts Costnative and no secret is stored, or `providerDefault`, the provider's own way, which is
            also the answer where nothing signs in.
        credential_status (ConnectionCredentialStatus | str): What the last check found of the credentials: `working`,
            `degraded` when they work but expire within days or miss a permission, `failed`, or `unchecked` before the first
            check and where there are none.
        credential_checked_at (datetime.datetime | None): When the credentials were last checked. Null before the first
            check.
        settings (dict[str, str]): What the connection reads and how, by the names in the provider's `settingFields`, as
            a create and an update take them. Empty when it has none. The credentials are never answered.
        custom_provider (CustomProviderSetup | None): What the uploads of a custom provider hold and how they are read.
            Null for every other provider.
        is_sample (bool): Whether it is the sample connection a new organization starts with. Its cost is made up, it
            takes no upload, and it is removed once the organization adds a connection of its own.
        created_at (datetime.datetime): When the connection was created.
        updated_at (datetime.datetime | None): When the connection last changed. Null before the first change.
    """

    id: str
    category: ProviderCategory | str
    provider: ProviderKey | str
    name: str
    description: None | str
    status: ConnectionStatus | str
    account_id: None | str
    last_sync_at: datetime.datetime | None
    last_sync_status: None | SyncRunStatus | str
    last_sync_failure_reason: None | SyncFailureReason | str
    last_sync_error_message: None | str
    next_sync_at: datetime.datetime | None
    not_collecting_reason: None | NotCollectingReason | str
    sync_interval_minutes: int
    is_automatic_sync_enabled: bool
    collect_hourly: bool
    repeats_connected_bill: bool
    authentication_method: ConnectionAuthenticationMethod | str
    credential_status: ConnectionCredentialStatus | str
    credential_checked_at: datetime.datetime | None
    settings: dict[str, str]
    custom_provider: CustomProviderSetup | None
    is_sample: bool
    created_at: datetime.datetime
    updated_at: datetime.datetime | None

    etag: str | None = _attrs_field(init=False, default=None, eq=False, repr=False)
    """The version this answer holds, for ``if_match``. ``None`` on one read from a list."""

    def to_dict(self) -> dict[str, Any]:
        from ..models.custom_provider_setup import CustomProviderSetup

        id = self.id

        category = self.category

        provider = self.provider

        name = self.name

        description: None | str
        description = self.description

        status = self.status

        account_id: None | str
        account_id = self.account_id

        last_sync_at: None | str
        if isinstance(self.last_sync_at, datetime.datetime):
            last_sync_at = sent_instant("last_sync_at", self.last_sync_at)

        else:
            last_sync_at = self.last_sync_at

        last_sync_status: None | str
        last_sync_status = self.last_sync_status

        last_sync_failure_reason: None | str
        last_sync_failure_reason = self.last_sync_failure_reason

        last_sync_error_message: None | str
        last_sync_error_message = self.last_sync_error_message

        next_sync_at: None | str
        if isinstance(self.next_sync_at, datetime.datetime):
            next_sync_at = sent_instant("next_sync_at", self.next_sync_at)

        else:
            next_sync_at = self.next_sync_at

        not_collecting_reason: None | str
        not_collecting_reason = self.not_collecting_reason

        sync_interval_minutes = self.sync_interval_minutes

        is_automatic_sync_enabled = self.is_automatic_sync_enabled

        collect_hourly = self.collect_hourly

        repeats_connected_bill = self.repeats_connected_bill

        authentication_method = self.authentication_method

        credential_status = self.credential_status

        credential_checked_at: None | str
        if isinstance(self.credential_checked_at, datetime.datetime):
            credential_checked_at = sent_instant(
                "credential_checked_at", self.credential_checked_at
            )

        else:
            credential_checked_at = self.credential_checked_at

        settings = self.settings

        custom_provider: dict[str, Any] | None
        if isinstance(self.custom_provider, (CustomProviderSetup, Mapping)):
            custom_provider = sent_object("custom_provider", self.custom_provider)

        else:
            custom_provider = self.custom_provider

        is_sample = self.is_sample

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
                "category": category,
                "provider": provider,
                "name": name,
                "description": description,
                "status": status,
                "accountId": account_id,
                "lastSyncAt": last_sync_at,
                "lastSyncStatus": last_sync_status,
                "lastSyncFailureReason": last_sync_failure_reason,
                "lastSyncErrorMessage": last_sync_error_message,
                "nextSyncAt": next_sync_at,
                "notCollectingReason": not_collecting_reason,
                "syncIntervalMinutes": sync_interval_minutes,
                "isAutomaticSyncEnabled": is_automatic_sync_enabled,
                "collectHourly": collect_hourly,
                "repeatsConnectedBill": repeats_connected_bill,
                "authenticationMethod": authentication_method,
                "credentialStatus": credential_status,
                "credentialCheckedAt": credential_checked_at,
                "settings": settings,
                "customProvider": custom_provider,
                "isSample": is_sample,
                "createdAt": created_at,
                "updatedAt": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.custom_provider_setup import CustomProviderSetup

        d = dict(src_dict)
        id = d.pop("id")

        category = d.pop("category")

        provider = d.pop("provider")

        name = d.pop("name")

        def _parse_description(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        description = _parse_description(d.pop("description"))

        status = d.pop("status")

        def _parse_account_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        account_id = _parse_account_id(d.pop("accountId"))

        def _parse_last_sync_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_sync_at_type_0 = datetime.datetime.fromisoformat(data)

                return last_sync_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        last_sync_at = _parse_last_sync_at(d.pop("lastSyncAt"))

        def _parse_last_sync_status(data: object) -> None | SyncRunStatus | str:
            if data is None:
                return data
            return cast(None | SyncRunStatus | str, data)

        last_sync_status = _parse_last_sync_status(d.pop("lastSyncStatus"))

        def _parse_last_sync_failure_reason(
            data: object,
        ) -> None | SyncFailureReason | str:
            if data is None:
                return data
            return cast(None | SyncFailureReason | str, data)

        last_sync_failure_reason = _parse_last_sync_failure_reason(
            d.pop("lastSyncFailureReason")
        )

        def _parse_last_sync_error_message(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        last_sync_error_message = _parse_last_sync_error_message(
            d.pop("lastSyncErrorMessage")
        )

        def _parse_next_sync_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                next_sync_at_type_0 = datetime.datetime.fromisoformat(data)

                return next_sync_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        next_sync_at = _parse_next_sync_at(d.pop("nextSyncAt"))

        def _parse_not_collecting_reason(
            data: object,
        ) -> None | NotCollectingReason | str:
            if data is None:
                return data
            return cast(None | NotCollectingReason | str, data)

        not_collecting_reason = _parse_not_collecting_reason(
            d.pop("notCollectingReason")
        )

        sync_interval_minutes = d.pop("syncIntervalMinutes")

        is_automatic_sync_enabled = d.pop("isAutomaticSyncEnabled")

        collect_hourly = d.pop("collectHourly")

        repeats_connected_bill = d.pop("repeatsConnectedBill")

        authentication_method = d.pop("authenticationMethod")

        credential_status = d.pop("credentialStatus")

        def _parse_credential_checked_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                credential_checked_at_type_0 = datetime.datetime.fromisoformat(data)

                return credential_checked_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        credential_checked_at = _parse_credential_checked_at(
            d.pop("credentialCheckedAt")
        )

        settings = d.pop("settings")

        def _parse_custom_provider(data: object) -> CustomProviderSetup | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                custom_provider_type_0 = CustomProviderSetup.from_dict(data)

                return custom_provider_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CustomProviderSetup | None, data)

        custom_provider = _parse_custom_provider(d.pop("customProvider"))

        is_sample = d.pop("isSample")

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

        connection = cls(
            id=id,
            category=category,
            provider=provider,
            name=name,
            description=description,
            status=status,
            account_id=account_id,
            last_sync_at=last_sync_at,
            last_sync_status=last_sync_status,
            last_sync_failure_reason=last_sync_failure_reason,
            last_sync_error_message=last_sync_error_message,
            next_sync_at=next_sync_at,
            not_collecting_reason=not_collecting_reason,
            sync_interval_minutes=sync_interval_minutes,
            is_automatic_sync_enabled=is_automatic_sync_enabled,
            collect_hourly=collect_hourly,
            repeats_connected_bill=repeats_connected_bill,
            authentication_method=authentication_method,
            credential_status=credential_status,
            credential_checked_at=credential_checked_at,
            settings=settings,
            custom_provider=custom_provider,
            is_sample=is_sample,
            created_at=created_at,
            updated_at=updated_at,
        )

        return connection
