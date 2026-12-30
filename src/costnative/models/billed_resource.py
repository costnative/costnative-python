from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_day, sent_object
from ..models.provider_key import ProviderKey

if TYPE_CHECKING:
    from ..models.billed_resource_savings_finding import BilledResourceSavingsFinding


T = TypeVar("T", bound="BilledResource")


@_attrs_define
class BilledResource:
    """
    Attributes:
        resource_id (str): The resource's ID on the provider's bill, such as an ARN. It names only one resource within
            an account.
        resource_name (None | str): The resource's name on the bill. Null when the bill states none.
        provider (ProviderKey | str): The provider's key, such as `aws`.
        account_id (None | str): The provider's own ID of the account, such as a 12-digit AWS account ID. Null when the
            bill names none.
        account_name (None | str): The account's name. Null when it has none.
        service_name (None | str): The provider's name for the service of the resource's largest charge. Null when the
            bill names none.
        region (None | str): The provider's region. Null when the bill names none.
        cost (str): The cost over the last 30 days, today included, in `currency`.
        currency (str): The currency of the cost, as an ISO 4217 code: the one the workspace shows, or the billing
            currency of cost that is not converted.
        first_billed_date (datetime.date): The first of the 30 days the resource was charged on.
        is_possibly_older (bool): Whether the resource may be older than `first_billed_date`, because it was already
            charged on the first day read.
        last_billed_date (datetime.date): The last day the resource was charged on. The cost of the latest days is still
            arriving.
        owner_name (None | str): The owner a member named on one of its savings findings. Null when nobody did, and
            `owner_segment_name` can still say whose cost it is. Null too for a token that may not view findings.
        owner_segment_id (None | str): The segment most of its cost goes to. Null when no segment holds that much, and
            when `owner_name` names an owner. A token that may not view savings findings gets the segment either way.
        owner_segment_name (None | str): The name of that segment. Null when there is none.
        is_tag_compliant (bool | None): Whether its charges of the last billed day carry the tags the workspace's tag
            policy asks for. Null when the policy has no rule.
        savings_findings (list[BilledResourceSavingsFinding] | None): The resource's open and accepted savings findings,
            the largest saving first. Null when the token may not see findings.
        filter_query (None | str): The cost of this resource alone as CQL, for the `filter` of `GET /v1/costs`. Null
            when its ID is longer than a filter takes.
    """

    resource_id: str
    resource_name: None | str
    provider: ProviderKey | str
    account_id: None | str
    account_name: None | str
    service_name: None | str
    region: None | str
    cost: str
    currency: str
    first_billed_date: datetime.date
    is_possibly_older: bool
    last_billed_date: datetime.date
    owner_name: None | str
    owner_segment_id: None | str
    owner_segment_name: None | str
    is_tag_compliant: bool | None
    savings_findings: list[BilledResourceSavingsFinding] | None
    filter_query: None | str

    def to_dict(self) -> dict[str, Any]:
        resource_id = self.resource_id

        resource_name: None | str
        resource_name = self.resource_name

        provider = self.provider

        account_id: None | str
        account_id = self.account_id

        account_name: None | str
        account_name = self.account_name

        service_name: None | str
        service_name = self.service_name

        region: None | str
        region = self.region

        cost = self.cost

        currency = self.currency

        first_billed_date = sent_day("first_billed_date", self.first_billed_date)

        is_possibly_older = self.is_possibly_older

        last_billed_date = sent_day("last_billed_date", self.last_billed_date)

        owner_name: None | str
        owner_name = self.owner_name

        owner_segment_id: None | str
        owner_segment_id = self.owner_segment_id

        owner_segment_name: None | str
        owner_segment_name = self.owner_segment_name

        is_tag_compliant: bool | None
        is_tag_compliant = self.is_tag_compliant

        savings_findings: list[dict[str, Any]] | None
        if isinstance(self.savings_findings, list):
            savings_findings = []
            for savings_findings_type_0_item_data in self.savings_findings:
                savings_findings_type_0_item = sent_object(
                    "savings_findings_type_0_item_data",
                    savings_findings_type_0_item_data,
                )

                savings_findings.append(savings_findings_type_0_item)

        else:
            savings_findings = self.savings_findings

        filter_query: None | str
        filter_query = self.filter_query

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "resourceId": resource_id,
                "resourceName": resource_name,
                "provider": provider,
                "accountId": account_id,
                "accountName": account_name,
                "serviceName": service_name,
                "region": region,
                "cost": cost,
                "currency": currency,
                "firstBilledDate": first_billed_date,
                "isPossiblyOlder": is_possibly_older,
                "lastBilledDate": last_billed_date,
                "ownerName": owner_name,
                "ownerSegmentId": owner_segment_id,
                "ownerSegmentName": owner_segment_name,
                "isTagCompliant": is_tag_compliant,
                "savingsFindings": savings_findings,
                "filterQuery": filter_query,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.billed_resource_savings_finding import (
            BilledResourceSavingsFinding,
        )

        d = dict(src_dict)
        resource_id = d.pop("resourceId")

        def _parse_resource_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        resource_name = _parse_resource_name(d.pop("resourceName"))

        provider = d.pop("provider")

        def _parse_account_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        account_id = _parse_account_id(d.pop("accountId"))

        def _parse_account_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        account_name = _parse_account_name(d.pop("accountName"))

        def _parse_service_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        service_name = _parse_service_name(d.pop("serviceName"))

        def _parse_region(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        region = _parse_region(d.pop("region"))

        cost = d.pop("cost")

        currency = d.pop("currency")

        first_billed_date = datetime.date.fromisoformat(d.pop("firstBilledDate"))

        is_possibly_older = d.pop("isPossiblyOlder")

        last_billed_date = datetime.date.fromisoformat(d.pop("lastBilledDate"))

        def _parse_owner_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        owner_name = _parse_owner_name(d.pop("ownerName"))

        def _parse_owner_segment_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        owner_segment_id = _parse_owner_segment_id(d.pop("ownerSegmentId"))

        def _parse_owner_segment_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        owner_segment_name = _parse_owner_segment_name(d.pop("ownerSegmentName"))

        def _parse_is_tag_compliant(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        is_tag_compliant = _parse_is_tag_compliant(d.pop("isTagCompliant"))

        def _parse_savings_findings(
            data: object,
        ) -> list[BilledResourceSavingsFinding] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                savings_findings_type_0 = []
                _savings_findings_type_0 = data
                for savings_findings_type_0_item_data in _savings_findings_type_0:
                    savings_findings_type_0_item = (
                        BilledResourceSavingsFinding.from_dict(
                            savings_findings_type_0_item_data
                        )
                    )

                    savings_findings_type_0.append(savings_findings_type_0_item)

                return savings_findings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[BilledResourceSavingsFinding] | None, data)

        savings_findings = _parse_savings_findings(d.pop("savingsFindings"))

        def _parse_filter_query(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        filter_query = _parse_filter_query(d.pop("filterQuery"))

        billed_resource = cls(
            resource_id=resource_id,
            resource_name=resource_name,
            provider=provider,
            account_id=account_id,
            account_name=account_name,
            service_name=service_name,
            region=region,
            cost=cost,
            currency=currency,
            first_billed_date=first_billed_date,
            is_possibly_older=is_possibly_older,
            last_billed_date=last_billed_date,
            owner_name=owner_name,
            owner_segment_id=owner_segment_id,
            owner_segment_name=owner_segment_name,
            is_tag_compliant=is_tag_compliant,
            savings_findings=savings_findings,
            filter_query=filter_query,
        )

        return billed_resource
