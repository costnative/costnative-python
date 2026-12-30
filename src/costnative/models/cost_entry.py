from __future__ import annotations

import datetime
import decimal
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_day, sent_decimal
from ..types import UNSET, Unset

T = TypeVar("T", bound="CostEntry")


@_attrs_define
class CostEntry:
    """
    Attributes:
        charge_period_start (datetime.date): The first day of the charge. No more than 13 months ago and no more than
            one month ahead.
        charge_category (str): What kind of charge it is: `Usage`, `Purchase`, `Tax`, `Credit` or `Adjustment`. `Fee`
            counts as a purchase, `Discount` as a credit and `Refund` as a correction.
        service_name (str): The name of the service the charge is for. At most 500 characters.
        billed_cost (decimal.Decimal | str): What was billed for the charge, in `billing_currency`. This and every other
            amount is below 10^26.
        billing_currency (str): The currency of the entry's amounts, as an ISO 4217 code such as `EUR`. Required.
        line_item_id (None | str | Unset): Your ID for the line. A later entry with the same one, on the same day and
            with the same dimensions, corrects this one, and entries with different ones add up. One that starts with
            `recurring-cost:` is refused. At most 255 characters.
        charge_period_end (datetime.date | None | Unset): The day after the last day of the charge: one for 1 September
            ends on 2 September. The cost is spread evenly over the days, at most three years of them. Left out, or the same
            day as `charge_period_start`, the charge lasts one day.
        service_category (None | str | Unset): The category of the service, such as `Compute`. Left out or empty, it is
            `Other`. At most 255 characters.
        resource_id (None | str | Unset): The ID of the resource the charge is for. At most 500 characters.
        resource_type (None | str | Unset): The type of the resource, such as `Virtual machine`.
        region_id (None | str | Unset): The ID of the region the charge arose in, such as `eu-central-1`.
        consumed_quantity (float | None | Unset): How much was used, in `consumed_unit`.
        consumed_unit (None | str | Unset): The unit the quantity is counted in, such as `Hours`. Required with
            `consumed_quantity`.
        tags (dict[str, str] | None | Unset): The tags of the charge, as names and values. At most 128.
        sub_account_id (None | str | Unset): The ID of the account within the billing account that the charge belongs
            to.
        sub_account_name (None | str | Unset): The name of that account.
        sku_id (None | str | Unset): The ID of the item on the provider's price list.
        effective_cost (decimal.Decimal | str | None | Unset): The charge after commitments and prepayments are spread
            over what they cover, in `billing_currency`. Left out, it is `billed_cost`.
        charge_description (None | str | Unset): What the charge is, in words. Left out or empty, it is `service_name`.
        commitment_discount_id (None | str | Unset): The ID of the commitment that discounts the charge, such as a
            reservation.
        commitment_discount_type (None | str | Unset): The type of that commitment, in the provider's words.
        resource_name (None | str | Unset): The name of the resource the charge is for.
        region_name (None | str | Unset): The name of the region the charge arose in.
        service_subcategory (None | str | Unset): The subcategory of the service, within its category.
        billing_account_id (None | str | Unset): The ID of the account the charge is billed to. Left out or empty, it is
            the custom provider's own.
        list_cost (decimal.Decimal | str | None | Unset): The charge at list price, in `billing_currency`. Left out, it
            is `billed_cost`.
        invoice_id (None | str | Unset): The ID of the invoice that bills the charge, which invoice reconciliation
            matches it by. At most 255 characters.
        availability_zone (None | str | Unset): The availability zone the charge arose in. At most 255 characters.
    """

    charge_period_start: datetime.date
    charge_category: str
    service_name: str
    billed_cost: decimal.Decimal | str
    billing_currency: str
    line_item_id: None | str | Unset = UNSET
    charge_period_end: datetime.date | None | Unset = UNSET
    service_category: None | str | Unset = UNSET
    resource_id: None | str | Unset = UNSET
    resource_type: None | str | Unset = UNSET
    region_id: None | str | Unset = UNSET
    consumed_quantity: float | None | Unset = UNSET
    consumed_unit: None | str | Unset = UNSET
    tags: dict[str, str] | None | Unset = UNSET
    sub_account_id: None | str | Unset = UNSET
    sub_account_name: None | str | Unset = UNSET
    sku_id: None | str | Unset = UNSET
    effective_cost: decimal.Decimal | str | None | Unset = UNSET
    charge_description: None | str | Unset = UNSET
    commitment_discount_id: None | str | Unset = UNSET
    commitment_discount_type: None | str | Unset = UNSET
    resource_name: None | str | Unset = UNSET
    region_name: None | str | Unset = UNSET
    service_subcategory: None | str | Unset = UNSET
    billing_account_id: None | str | Unset = UNSET
    list_cost: decimal.Decimal | str | None | Unset = UNSET
    invoice_id: None | str | Unset = UNSET
    availability_zone: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        charge_period_start = sent_day("charge_period_start", self.charge_period_start)

        charge_category = self.charge_category

        service_name = self.service_name

        billed_cost = sent_decimal("billed_cost", self.billed_cost)

        billing_currency = self.billing_currency

        line_item_id: None | str | Unset
        if isinstance(self.line_item_id, Unset):
            line_item_id = UNSET
        else:
            line_item_id = self.line_item_id

        charge_period_end: None | str | Unset
        if isinstance(self.charge_period_end, Unset):
            charge_period_end = UNSET
        elif isinstance(self.charge_period_end, datetime.date):
            charge_period_end = sent_day("charge_period_end", self.charge_period_end)

        else:
            charge_period_end = self.charge_period_end

        service_category: None | str | Unset
        if isinstance(self.service_category, Unset):
            service_category = UNSET
        else:
            service_category = self.service_category

        resource_id: None | str | Unset
        if isinstance(self.resource_id, Unset):
            resource_id = UNSET
        else:
            resource_id = self.resource_id

        resource_type: None | str | Unset
        if isinstance(self.resource_type, Unset):
            resource_type = UNSET
        else:
            resource_type = self.resource_type

        region_id: None | str | Unset
        if isinstance(self.region_id, Unset):
            region_id = UNSET
        else:
            region_id = self.region_id

        consumed_quantity: float | None | Unset
        if isinstance(self.consumed_quantity, Unset):
            consumed_quantity = UNSET
        else:
            consumed_quantity = self.consumed_quantity

        consumed_unit: None | str | Unset
        if isinstance(self.consumed_unit, Unset):
            consumed_unit = UNSET
        else:
            consumed_unit = self.consumed_unit

        tags: dict[str, str] | None | Unset
        if isinstance(self.tags, Unset):
            tags = UNSET
        else:
            tags = self.tags

        sub_account_id: None | str | Unset
        if isinstance(self.sub_account_id, Unset):
            sub_account_id = UNSET
        else:
            sub_account_id = self.sub_account_id

        sub_account_name: None | str | Unset
        if isinstance(self.sub_account_name, Unset):
            sub_account_name = UNSET
        else:
            sub_account_name = self.sub_account_name

        sku_id: None | str | Unset
        if isinstance(self.sku_id, Unset):
            sku_id = UNSET
        else:
            sku_id = self.sku_id

        effective_cost: None | str | Unset
        if isinstance(self.effective_cost, Unset):
            effective_cost = UNSET
        elif isinstance(self.effective_cost, (decimal.Decimal, float, int)):
            effective_cost = sent_decimal("effective_cost", self.effective_cost)

        else:
            effective_cost = self.effective_cost

        charge_description: None | str | Unset
        if isinstance(self.charge_description, Unset):
            charge_description = UNSET
        else:
            charge_description = self.charge_description

        commitment_discount_id: None | str | Unset
        if isinstance(self.commitment_discount_id, Unset):
            commitment_discount_id = UNSET
        else:
            commitment_discount_id = self.commitment_discount_id

        commitment_discount_type: None | str | Unset
        if isinstance(self.commitment_discount_type, Unset):
            commitment_discount_type = UNSET
        else:
            commitment_discount_type = self.commitment_discount_type

        resource_name: None | str | Unset
        if isinstance(self.resource_name, Unset):
            resource_name = UNSET
        else:
            resource_name = self.resource_name

        region_name: None | str | Unset
        if isinstance(self.region_name, Unset):
            region_name = UNSET
        else:
            region_name = self.region_name

        service_subcategory: None | str | Unset
        if isinstance(self.service_subcategory, Unset):
            service_subcategory = UNSET
        else:
            service_subcategory = self.service_subcategory

        billing_account_id: None | str | Unset
        if isinstance(self.billing_account_id, Unset):
            billing_account_id = UNSET
        else:
            billing_account_id = self.billing_account_id

        list_cost: None | str | Unset
        if isinstance(self.list_cost, Unset):
            list_cost = UNSET
        elif isinstance(self.list_cost, (decimal.Decimal, float, int)):
            list_cost = sent_decimal("list_cost", self.list_cost)

        else:
            list_cost = self.list_cost

        invoice_id: None | str | Unset
        if isinstance(self.invoice_id, Unset):
            invoice_id = UNSET
        else:
            invoice_id = self.invoice_id

        availability_zone: None | str | Unset
        if isinstance(self.availability_zone, Unset):
            availability_zone = UNSET
        else:
            availability_zone = self.availability_zone

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "chargePeriodStart": charge_period_start,
                "chargeCategory": charge_category,
                "serviceName": service_name,
                "billedCost": billed_cost,
                "billingCurrency": billing_currency,
            }
        )
        if line_item_id is not UNSET:
            field_dict["lineItemId"] = line_item_id
        if charge_period_end is not UNSET:
            field_dict["chargePeriodEnd"] = charge_period_end
        if service_category is not UNSET:
            field_dict["serviceCategory"] = service_category
        if resource_id is not UNSET:
            field_dict["resourceId"] = resource_id
        if resource_type is not UNSET:
            field_dict["resourceType"] = resource_type
        if region_id is not UNSET:
            field_dict["regionId"] = region_id
        if consumed_quantity is not UNSET:
            field_dict["consumedQuantity"] = consumed_quantity
        if consumed_unit is not UNSET:
            field_dict["consumedUnit"] = consumed_unit
        if tags is not UNSET:
            field_dict["tags"] = tags
        if sub_account_id is not UNSET:
            field_dict["subAccountId"] = sub_account_id
        if sub_account_name is not UNSET:
            field_dict["subAccountName"] = sub_account_name
        if sku_id is not UNSET:
            field_dict["skuId"] = sku_id
        if effective_cost is not UNSET:
            field_dict["effectiveCost"] = effective_cost
        if charge_description is not UNSET:
            field_dict["chargeDescription"] = charge_description
        if commitment_discount_id is not UNSET:
            field_dict["commitmentDiscountId"] = commitment_discount_id
        if commitment_discount_type is not UNSET:
            field_dict["commitmentDiscountType"] = commitment_discount_type
        if resource_name is not UNSET:
            field_dict["resourceName"] = resource_name
        if region_name is not UNSET:
            field_dict["regionName"] = region_name
        if service_subcategory is not UNSET:
            field_dict["serviceSubcategory"] = service_subcategory
        if billing_account_id is not UNSET:
            field_dict["billingAccountId"] = billing_account_id
        if list_cost is not UNSET:
            field_dict["listCost"] = list_cost
        if invoice_id is not UNSET:
            field_dict["invoiceId"] = invoice_id
        if availability_zone is not UNSET:
            field_dict["availabilityZone"] = availability_zone

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        charge_period_start = datetime.date.fromisoformat(d.pop("chargePeriodStart"))

        charge_category = d.pop("chargeCategory")

        service_name = d.pop("serviceName")

        billed_cost = d.pop("billedCost")

        billing_currency = d.pop("billingCurrency")

        def _parse_line_item_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        line_item_id = _parse_line_item_id(d.pop("lineItemId", UNSET))

        def _parse_charge_period_end(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                charge_period_end_type_0 = datetime.date.fromisoformat(data)

                return charge_period_end_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        charge_period_end = _parse_charge_period_end(d.pop("chargePeriodEnd", UNSET))

        def _parse_service_category(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        service_category = _parse_service_category(d.pop("serviceCategory", UNSET))

        def _parse_resource_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        resource_id = _parse_resource_id(d.pop("resourceId", UNSET))

        def _parse_resource_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        resource_type = _parse_resource_type(d.pop("resourceType", UNSET))

        def _parse_region_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        region_id = _parse_region_id(d.pop("regionId", UNSET))

        def _parse_consumed_quantity(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        consumed_quantity = _parse_consumed_quantity(d.pop("consumedQuantity", UNSET))

        def _parse_consumed_unit(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        consumed_unit = _parse_consumed_unit(d.pop("consumedUnit", UNSET))

        def _parse_tags(data: object) -> dict[str, str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(dict[str, str] | None | Unset, data)

        tags = _parse_tags(d.pop("tags", UNSET))

        def _parse_sub_account_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sub_account_id = _parse_sub_account_id(d.pop("subAccountId", UNSET))

        def _parse_sub_account_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sub_account_name = _parse_sub_account_name(d.pop("subAccountName", UNSET))

        def _parse_sku_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sku_id = _parse_sku_id(d.pop("skuId", UNSET))

        def _parse_effective_cost(data: object) -> decimal.Decimal | str | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(decimal.Decimal | str | None | Unset, data)

        effective_cost = _parse_effective_cost(d.pop("effectiveCost", UNSET))

        def _parse_charge_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        charge_description = _parse_charge_description(
            d.pop("chargeDescription", UNSET)
        )

        def _parse_commitment_discount_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        commitment_discount_id = _parse_commitment_discount_id(
            d.pop("commitmentDiscountId", UNSET)
        )

        def _parse_commitment_discount_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        commitment_discount_type = _parse_commitment_discount_type(
            d.pop("commitmentDiscountType", UNSET)
        )

        def _parse_resource_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        resource_name = _parse_resource_name(d.pop("resourceName", UNSET))

        def _parse_region_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        region_name = _parse_region_name(d.pop("regionName", UNSET))

        def _parse_service_subcategory(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        service_subcategory = _parse_service_subcategory(
            d.pop("serviceSubcategory", UNSET)
        )

        def _parse_billing_account_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        billing_account_id = _parse_billing_account_id(d.pop("billingAccountId", UNSET))

        def _parse_list_cost(data: object) -> decimal.Decimal | str | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(decimal.Decimal | str | None | Unset, data)

        list_cost = _parse_list_cost(d.pop("listCost", UNSET))

        def _parse_invoice_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invoice_id = _parse_invoice_id(d.pop("invoiceId", UNSET))

        def _parse_availability_zone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        availability_zone = _parse_availability_zone(d.pop("availabilityZone", UNSET))

        cost_entry = cls(
            charge_period_start=charge_period_start,
            charge_category=charge_category,
            service_name=service_name,
            billed_cost=billed_cost,
            billing_currency=billing_currency,
            line_item_id=line_item_id,
            charge_period_end=charge_period_end,
            service_category=service_category,
            resource_id=resource_id,
            resource_type=resource_type,
            region_id=region_id,
            consumed_quantity=consumed_quantity,
            consumed_unit=consumed_unit,
            tags=tags,
            sub_account_id=sub_account_id,
            sub_account_name=sub_account_name,
            sku_id=sku_id,
            effective_cost=effective_cost,
            charge_description=charge_description,
            commitment_discount_id=commitment_discount_id,
            commitment_discount_type=commitment_discount_type,
            resource_name=resource_name,
            region_name=region_name,
            service_subcategory=service_subcategory,
            billing_account_id=billing_account_id,
            list_cost=list_cost,
            invoice_id=invoice_id,
            availability_zone=availability_zone,
        )

        return cost_entry
