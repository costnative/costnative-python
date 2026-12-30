from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object
from ..models.connection_authentication_method import ConnectionAuthenticationMethod
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.custom_provider_setup_request import CustomProviderSetupRequest


T = TypeVar("T", bound="UpdateConnectionRequest")


@_attrs_define
class UpdateConnectionRequest:
    """
    Attributes:
        name (str | Unset): The connection's name. A new name keeps its ID and its cost. Spaces around it are removed.
            Left out, it stays as it is. At most 255 characters.
        description (None | str | Unset): What the connection is for, in the words of whoever keeps it. Null removes it.
            Left out, it stays as it is. At most 1000 characters.
        account_id (None | str | Unset): The provider's own ID of the account, such as an Azure tenant ID. Where the
            credentials prove the account, only the one they prove is accepted. Metronome names no account and takes none.
            Null removes that of a custom provider, changes nothing where none is known, and is refused where the
            credentials proved one. Left out, it stays as it is. At most 255 characters.
        authentication_method (ConnectionAuthenticationMethod | str | Unset): How the connection signs in: `federated`,
            where your account trusts Costnative and no secret is stored, or `providerDefault`, the provider's own way. A
            change needs the `credentials` of the new way in the same request. Left out, it stays as it is.
        credentials (dict[str, str] | Unset): What Costnative signs in to the provider with, in place of all it signs in
            with now. They take the names a create takes for the connection's `authentication_method`, and any other is
            refused with 400. They are saved once the provider accepts them, and no answer ever shows them. A custom
            provider takes none. Left out, they stay as they are.
        settings (dict[str, str] | None | Unset): What the connection reads and how, in place of all its settings, so
            send them whole. Null or an empty object removes them all. Left out, they stay as they are. An AWS connection
            that keeps its `export_bucket` also keeps an `export_prefix` and `export_name` you do not send, and one that
            names another bucket stores their defaults.
        custom_provider (CustomProviderSetupRequest | None | Unset): What the uploads of a custom provider hold and how
            they are read, in place of all of it, so send it whole. Null returns it to FOCUS CSV files. Left out, it stays
            as it is. Every other provider takes only null.
        sync_interval_minutes (int | Unset): How often the connection is collected on its own, in minutes. Some
            providers allow no less than several hours. Left out, it stays as it is. From 60 to 10080.
        is_automatic_sync_enabled (bool | Unset): Whether Costnative collects the connection on its own. Off, it is
            collected only on request. Left out, it stays as it is.
        collect_hourly (bool | Unset): Whether to also keep the connection's cost by the UTC hour, for the past 62 days.
            Turned on, those days are filled from the data already collected. For AWS and Google Cloud only. Left out, it
            stays as it is.
        repeats_connected_bill (bool | Unset): Whether totals and tracked spend leave the connection's cost out unless a
            read names it, because another connection already brings the same bill. For LiteLLM only. Left out, it stays as
            it is.
    """

    name: str | Unset = UNSET
    description: None | str | Unset = UNSET
    account_id: None | str | Unset = UNSET
    authentication_method: ConnectionAuthenticationMethod | str | Unset = UNSET
    credentials: dict[str, str] | Unset = UNSET
    settings: dict[str, str] | None | Unset = UNSET
    custom_provider: CustomProviderSetupRequest | None | Unset = UNSET
    sync_interval_minutes: int | Unset = UNSET
    is_automatic_sync_enabled: bool | Unset = UNSET
    collect_hourly: bool | Unset = UNSET
    repeats_connected_bill: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.custom_provider_setup_request import CustomProviderSetupRequest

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

        credentials = self.credentials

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

        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if account_id is not UNSET:
            field_dict["accountId"] = account_id
        if authentication_method is not UNSET:
            field_dict["authenticationMethod"] = authentication_method
        if credentials is not UNSET:
            field_dict["credentials"] = credentials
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
        name = d.pop("name", UNSET)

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

        credentials = d.pop("credentials", UNSET)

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

        update_connection_request = cls(
            name=name,
            description=description,
            account_id=account_id,
            authentication_method=authentication_method,
            credentials=credentials,
            settings=settings,
            custom_provider=custom_provider,
            sync_interval_minutes=sync_interval_minutes,
            is_automatic_sync_enabled=is_automatic_sync_enabled,
            collect_hourly=collect_hourly,
            repeats_connected_bill=repeats_connected_bill,
        )

        return update_connection_request
