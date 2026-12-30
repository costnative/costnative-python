from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_day
from ..models.provider_key import ProviderKey
from ..types import UNSET, Unset

T = TypeVar("T", bound="TracedCostLine")


@_attrs_define
class TracedCostLine:
    """
    Attributes:
        provider (None | ProviderKey | str | Unset): The provider's key, such as `aws`.
        billing_account_id (None | str | Unset): The provider's own ID of the account the line is billed to. At most 512
            characters.
        sub_account_id (None | str | Unset): The provider's own ID of the account the line belongs to, such as a
            12-digit AWS account ID. At most 512 characters.
        service_name (None | str | Unset): The provider's name for the service. At most 512 characters.
        service_category (None | str | Unset): The category of the service, such as `Compute`. At most 512 characters.
        region (None | str | Unset): The provider's region, by its ID or its name. At most 512 characters.
        resource_group (None | str | Unset): The Azure resource group. At most 512 characters.
        cluster (None | str | Unset): The Kubernetes cluster, as a cost filter names it. At most 512 characters.
        namespace (None | str | Unset): The Kubernetes namespace. At most 512 characters.
        charge_category (None | str | Unset): What kind of charge it is, such as `Tax`. Left out, it is `Usage`. At most
            512 characters.
        charge_date (datetime.date | None | Unset): The day the line is charged on. Left out, it is today in UTC.
        tags (dict[str, str] | None | Unset): The line's tags, as names and values. At most 50, each name at most 142
            characters and each value at most 512.
        usage_unit (None | str | Unset): The unit the quantity is counted in, such as `GB-Mo`. At most 512 characters.
    """

    provider: None | ProviderKey | str | Unset = UNSET
    billing_account_id: None | str | Unset = UNSET
    sub_account_id: None | str | Unset = UNSET
    service_name: None | str | Unset = UNSET
    service_category: None | str | Unset = UNSET
    region: None | str | Unset = UNSET
    resource_group: None | str | Unset = UNSET
    cluster: None | str | Unset = UNSET
    namespace: None | str | Unset = UNSET
    charge_category: None | str | Unset = UNSET
    charge_date: datetime.date | None | Unset = UNSET
    tags: dict[str, str] | None | Unset = UNSET
    usage_unit: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        provider: None | str | Unset
        if isinstance(self.provider, Unset):
            provider = UNSET
        else:
            provider = self.provider

        billing_account_id: None | str | Unset
        if isinstance(self.billing_account_id, Unset):
            billing_account_id = UNSET
        else:
            billing_account_id = self.billing_account_id

        sub_account_id: None | str | Unset
        if isinstance(self.sub_account_id, Unset):
            sub_account_id = UNSET
        else:
            sub_account_id = self.sub_account_id

        service_name: None | str | Unset
        if isinstance(self.service_name, Unset):
            service_name = UNSET
        else:
            service_name = self.service_name

        service_category: None | str | Unset
        if isinstance(self.service_category, Unset):
            service_category = UNSET
        else:
            service_category = self.service_category

        region: None | str | Unset
        if isinstance(self.region, Unset):
            region = UNSET
        else:
            region = self.region

        resource_group: None | str | Unset
        if isinstance(self.resource_group, Unset):
            resource_group = UNSET
        else:
            resource_group = self.resource_group

        cluster: None | str | Unset
        if isinstance(self.cluster, Unset):
            cluster = UNSET
        else:
            cluster = self.cluster

        namespace: None | str | Unset
        if isinstance(self.namespace, Unset):
            namespace = UNSET
        else:
            namespace = self.namespace

        charge_category: None | str | Unset
        if isinstance(self.charge_category, Unset):
            charge_category = UNSET
        else:
            charge_category = self.charge_category

        charge_date: None | str | Unset
        if isinstance(self.charge_date, Unset):
            charge_date = UNSET
        elif isinstance(self.charge_date, datetime.date):
            charge_date = sent_day("charge_date", self.charge_date)

        else:
            charge_date = self.charge_date

        tags: dict[str, str] | None | Unset
        if isinstance(self.tags, Unset):
            tags = UNSET
        else:
            tags = self.tags

        usage_unit: None | str | Unset
        if isinstance(self.usage_unit, Unset):
            usage_unit = UNSET
        else:
            usage_unit = self.usage_unit

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if provider is not UNSET:
            field_dict["provider"] = provider
        if billing_account_id is not UNSET:
            field_dict["billingAccountId"] = billing_account_id
        if sub_account_id is not UNSET:
            field_dict["subAccountId"] = sub_account_id
        if service_name is not UNSET:
            field_dict["serviceName"] = service_name
        if service_category is not UNSET:
            field_dict["serviceCategory"] = service_category
        if region is not UNSET:
            field_dict["region"] = region
        if resource_group is not UNSET:
            field_dict["resourceGroup"] = resource_group
        if cluster is not UNSET:
            field_dict["cluster"] = cluster
        if namespace is not UNSET:
            field_dict["namespace"] = namespace
        if charge_category is not UNSET:
            field_dict["chargeCategory"] = charge_category
        if charge_date is not UNSET:
            field_dict["chargeDate"] = charge_date
        if tags is not UNSET:
            field_dict["tags"] = tags
        if usage_unit is not UNSET:
            field_dict["usageUnit"] = usage_unit

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_provider(data: object) -> None | ProviderKey | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | ProviderKey | str | Unset, data)

        provider = _parse_provider(d.pop("provider", UNSET))

        def _parse_billing_account_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        billing_account_id = _parse_billing_account_id(d.pop("billingAccountId", UNSET))

        def _parse_sub_account_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sub_account_id = _parse_sub_account_id(d.pop("subAccountId", UNSET))

        def _parse_service_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        service_name = _parse_service_name(d.pop("serviceName", UNSET))

        def _parse_service_category(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        service_category = _parse_service_category(d.pop("serviceCategory", UNSET))

        def _parse_region(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        region = _parse_region(d.pop("region", UNSET))

        def _parse_resource_group(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        resource_group = _parse_resource_group(d.pop("resourceGroup", UNSET))

        def _parse_cluster(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cluster = _parse_cluster(d.pop("cluster", UNSET))

        def _parse_namespace(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        namespace = _parse_namespace(d.pop("namespace", UNSET))

        def _parse_charge_category(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        charge_category = _parse_charge_category(d.pop("chargeCategory", UNSET))

        def _parse_charge_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                charge_date_type_0 = datetime.date.fromisoformat(data)

                return charge_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        charge_date = _parse_charge_date(d.pop("chargeDate", UNSET))

        def _parse_tags(data: object) -> dict[str, str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(dict[str, str] | None | Unset, data)

        tags = _parse_tags(d.pop("tags", UNSET))

        def _parse_usage_unit(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        usage_unit = _parse_usage_unit(d.pop("usageUnit", UNSET))

        traced_cost_line = cls(
            provider=provider,
            billing_account_id=billing_account_id,
            sub_account_id=sub_account_id,
            service_name=service_name,
            service_category=service_category,
            region=region,
            resource_group=resource_group,
            cluster=cluster,
            namespace=namespace,
            charge_category=charge_category,
            charge_date=charge_date,
            tags=tags,
            usage_unit=usage_unit,
        )

        return traced_cost_line
