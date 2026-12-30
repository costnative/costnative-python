from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object
from ..models.connection_authentication_method import ConnectionAuthenticationMethod
from ..models.provider_key import ProviderKey
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.custom_provider_setup_request import CustomProviderSetupRequest


T = TypeVar("T", bound="CreateConnectionRequest")


@_attrs_define
class CreateConnectionRequest:
    """
    Attributes:
        provider (ProviderKey | str): The provider to connect, by its key, such as `aws`. `custom` creates a custom
            provider, which takes your own cost.
        credentials (dict[str, str]): What Costnative signs in to the provider with, by the names the provider's
            `authenticationMethods` lists for the method. A name it does not list is refused with 400. No answer ever shows
            them. Empty for a custom provider, which takes none.
        name (None | str | Unset): The connection's name. Spaces around it are removed. Left out, it is the provider's
            name. Required for a custom provider. At most 255 characters.
        description (None | str | Unset): What the connection is for, in the words of whoever keeps it. At most 1000
            characters.
        account_id (None | str | Unset): The provider's own ID of the account, such as an Azure tenant ID. Where the
            credentials prove the account, they must prove this one. Left out, it is the one they prove. Metronome names no
            account and takes none. At most 255 characters.
        authentication_method (ConnectionAuthenticationMethod | str | Unset): How the connection signs in: `federated`,
            where your account trusts Costnative and no secret is stored, or `providerDefault`, the provider's own way. The
            provider's `authenticationMethods` lists the ones it takes. Left out, it is `providerDefault`.
        settings (dict[str, str] | None | Unset): What the connection reads and how, by the names in the provider's
            `settingFields`. A name not listed there is refused with 400. An AWS connection that names an `export_bucket`
            without `export_prefix` or `export_name` stores the default of each, and answers with it.
        custom_provider (CustomProviderSetupRequest | None | Unset): What the uploads of a custom provider hold and how
            they are read. Left out, it takes FOCUS CSV files. Refused with 400 for every other provider.
        sync_interval_minutes (int | Unset): How often the connection is collected on its own, in minutes. Some
            providers allow no less than several hours. Left out, it is `1440`, once a day. From 60 to 10080.
        is_automatic_sync_enabled (bool | Unset): Whether Costnative collects the connection on its own. Off, it is
            collected, and its credentials are checked, only on request, after a first import that always runs. Left out, it
            is `true`.
        collect_hourly (bool | Unset): Whether to also keep the connection's cost by the UTC hour, for the past 62 days.
            For AWS and Google Cloud only. Left out, it is `false`.
        repeats_connected_bill (bool | Unset): Whether totals and tracked spend leave the connection's cost out unless a
            read names it, because another connection already brings the same bill. For LiteLLM only. Left out, it is
            `false`.
    """

    provider: ProviderKey | str
    credentials: dict[str, str]
    name: None | str | Unset = UNSET
    description: None | str | Unset = UNSET
    account_id: None | str | Unset = UNSET
    authentication_method: ConnectionAuthenticationMethod | str | Unset = UNSET
    settings: dict[str, str] | None | Unset = UNSET
    custom_provider: CustomProviderSetupRequest | None | Unset = UNSET
    sync_interval_minutes: int | Unset = UNSET
    is_automatic_sync_enabled: bool | Unset = UNSET
    collect_hourly: bool | Unset = UNSET
    repeats_connected_bill: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.custom_provider_setup_request import CustomProviderSetupRequest

        provider = self.provider

        credentials = self.credentials

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        account_id: None | str | Unset
        if isinstance(self.account_id, Unset):
            account_id = UNSET
        else:
            account_id = self.account_id

        authentication_method = self.authentication_method

        settings: dict[str, str] | None | Unset
        if isinstance(self.settings, Unset):
            settings = UNSET
        else:
            settings = self.settings

        custom_provider: dict[str, Any] | None | Unset
        if isinstance(self.custom_provider, Unset):
            custom_provider = UNSET
        elif isinstance(self.custom_provider, (CustomProviderSetupRequest, Mapping)):
            custom_provider = sent_object("custom_provider", self.custom_provider)

        else:
            custom_provider = self.custom_provider

        sync_interval_minutes = self.sync_interval_minutes

        is_automatic_sync_enabled = self.is_automatic_sync_enabled

        collect_hourly = self.collect_hourly

        repeats_connected_bill = self.repeats_connected_bill

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "provider": provider,
                "credentials": credentials,
            }
        )
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if account_id is not UNSET:
            field_dict["accountId"] = account_id
        if authentication_method is not UNSET:
            field_dict["authenticationMethod"] = authentication_method
        if settings is not UNSET:
            field_dict["settings"] = settings
        if custom_provider is not UNSET:
            field_dict["customProvider"] = custom_provider
        if sync_interval_minutes is not UNSET:
            field_dict["syncIntervalMinutes"] = sync_interval_minutes
        if is_automatic_sync_enabled is not UNSET:
            field_dict["isAutomaticSyncEnabled"] = is_automatic_sync_enabled
        if collect_hourly is not UNSET:
            field_dict["collectHourly"] = collect_hourly
        if repeats_connected_bill is not UNSET:
            field_dict["repeatsConnectedBill"] = repeats_connected_bill

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.custom_provider_setup_request import CustomProviderSetupRequest

        d = dict(src_dict)
        provider = d.pop("provider")

        credentials = d.pop("credentials")

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_account_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        account_id = _parse_account_id(d.pop("accountId", UNSET))

        authentication_method = d.pop("authenticationMethod", UNSET)

        def _parse_settings(data: object) -> dict[str, str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(dict[str, str] | None | Unset, data)

        settings = _parse_settings(d.pop("settings", UNSET))

        def _parse_custom_provider(
            data: object,
        ) -> CustomProviderSetupRequest | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                custom_provider_type_0 = CustomProviderSetupRequest.from_dict(data)

                return custom_provider_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CustomProviderSetupRequest | None | Unset, data)

        custom_provider = _parse_custom_provider(d.pop("customProvider", UNSET))

        sync_interval_minutes = d.pop("syncIntervalMinutes", UNSET)

        is_automatic_sync_enabled = d.pop("isAutomaticSyncEnabled", UNSET)

        collect_hourly = d.pop("collectHourly", UNSET)

        repeats_connected_bill = d.pop("repeatsConnectedBill", UNSET)

        create_connection_request = cls(
            provider=provider,
            credentials=credentials,
            name=name,
            description=description,
            account_id=account_id,
            authentication_method=authentication_method,
            settings=settings,
            custom_provider=custom_provider,
            sync_interval_minutes=sync_interval_minutes,
            is_automatic_sync_enabled=is_automatic_sync_enabled,
            collect_hourly=collect_hourly,
            repeats_connected_bill=repeats_connected_bill,
        )

        return create_connection_request
