from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object
from ..models.provider_category import ProviderCategory
from ..models.provider_key import ProviderKey
from ..models.provider_type import ProviderType

if TYPE_CHECKING:
    from ..models.provider_authentication_method import ProviderAuthenticationMethod
    from ..models.provider_field import ProviderField


T = TypeVar("T", bound="Provider")


@_attrs_define
class Provider:
    """
    Attributes:
        provider (ProviderKey | str): The provider's key, such as `aws`.
        category (ProviderCategory | str): What kind of provider it is: `cloud`, `platform`, `saas` or `custom`.
        name (str): The provider's name, such as `Amazon Web Services`.
        icon_url (None | str): The address of the provider's icon, an SVG image. Null when it has none.
        authentication_methods (list[ProviderAuthenticationMethod]): The ways a connection of this provider can sign in,
            each with the entries `credentials` takes for it. Empty for a provider that cannot be connected.
        setting_fields (list[ProviderField]): The entries `settings` takes. Empty when the provider has none, as a
            custom provider, which `customProvider` sets up.
        type_ (ProviderType | str): How its cost gets into Costnative: `nativeConnector` collects it, `fileUpload` takes
            it as a file sent to a custom provider, `agent` has an agent report it. A `metricSource` fills business metrics
            and brings no cost, and an `unsupported` provider cannot be connected.
    """

    provider: ProviderKey | str
    category: ProviderCategory | str
    name: str
    icon_url: None | str
    authentication_methods: list[ProviderAuthenticationMethod]
    setting_fields: list[ProviderField]
    type_: ProviderType | str

    def to_dict(self) -> dict[str, Any]:
        provider = self.provider

        category = self.category

        name = self.name

        icon_url: None | str
        icon_url = self.icon_url

        authentication_methods = []
        for authentication_methods_item_data in self.authentication_methods:
            authentication_methods_item = sent_object(
                "authentication_methods_item_data", authentication_methods_item_data
            )

            authentication_methods.append(authentication_methods_item)

        setting_fields = []
        for setting_fields_item_data in self.setting_fields:
            setting_fields_item = sent_object(
                "setting_fields_item_data", setting_fields_item_data
            )

            setting_fields.append(setting_fields_item)

        type_ = self.type_

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "provider": provider,
                "category": category,
                "name": name,
                "iconUrl": icon_url,
                "authenticationMethods": authentication_methods,
                "settingFields": setting_fields,
                "type": type_,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.provider_authentication_method import ProviderAuthenticationMethod
        from ..models.provider_field import ProviderField

        d = dict(src_dict)
        provider = d.pop("provider")

        category = d.pop("category")

        name = d.pop("name")

        def _parse_icon_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        icon_url = _parse_icon_url(d.pop("iconUrl"))

        authentication_methods = []
        _authentication_methods = d.pop("authenticationMethods")
        for authentication_methods_item_data in _authentication_methods:
            authentication_methods_item = ProviderAuthenticationMethod.from_dict(
                authentication_methods_item_data
            )

            authentication_methods.append(authentication_methods_item)

        setting_fields = []
        _setting_fields = d.pop("settingFields")
        for setting_fields_item_data in _setting_fields:
            setting_fields_item = ProviderField.from_dict(setting_fields_item_data)

            setting_fields.append(setting_fields_item)

        type_ = d.pop("type")

        provider = cls(
            provider=provider,
            category=category,
            name=name,
            icon_url=icon_url,
            authentication_methods=authentication_methods,
            setting_fields=setting_fields,
            type_=type_,
        )

        return provider
