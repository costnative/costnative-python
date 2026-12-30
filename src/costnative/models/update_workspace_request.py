from __future__ import annotations

import decimal
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_decimal, sent_object
from ..models.idle_capacity_spread import IdleCapacitySpread
from ..models.workspace_conversion_method import WorkspaceConversionMethod
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.update_workspace_report_defaults_request import (
        UpdateWorkspaceReportDefaultsRequest,
    )


T = TypeVar("T", bound="UpdateWorkspaceRequest")


@_attrs_define
class UpdateWorkspaceRequest:
    """
    Attributes:
        name (str | Unset): The workspace's name, which no other workspace of the organization has. Left out, it stays
            as it is. At most 200 characters.
        currency (str | Unset): The workspace's currency, as an ISO 4217 code such as `EUR`: what every figure is
            converted into while conversion is on, and what a figure is shown in where none is billed while it is off. One
            of `EUR`, `USD`, `GBP`, `JPY`, `AUD`, `CAD`, `CHF`, `CNY`, `INR` and `BRL`. A change restates past figures too.
            Left out, it stays as it is.
        is_currency_conversion_enabled (bool | Unset): Whether every figure is converted into the workspace's
            `currency`. Off, figures keep their billing currency. Left out, it stays as it is.
        conversion_method (WorkspaceConversionMethod | Unset): Which exchange rate converts a charge: `monthlyAverage`,
            the ECB average over the charge's month, or `transactionDate`, the ECB rate on the charge's day. Left out, it
            stays as it is.
        is_collection_enabled (bool | Unset): Whether Costnative collects from the workspace's connections on its own
            schedule. Off, a connection is still collected on request, and on schedule while another workspace syncs it.
            Left out, it stays as it is.
        spread_commitment_discounts (bool | Unset): Whether the workspace's effective cost figures spread AWS Savings
            Plan and Reserved Instance discounts evenly across each day's eligible usage. Billed figures, connection totals
            and commitment coverage stay the same. Left out, it stays as it is.
        idle_capacity_spread (IdleCapacitySpread | str | Unset): How the workspace's figures show a Kubernetes cluster's
            idle capacity: `off` as a line of its own, `byCluster` and `byNode` shared each day among what ran on the
            cluster or the node, in proportion to its cost. A cluster's total and the Kubernetes efficiency figures stay the
            same. Left out, it stays as it is.
        time_zone (str | Unset): The IANA time zone the workspace's calendar follows, such as `Europe/Berlin`: its
            "today", its budget and alert periods and the default of its report schedules. Left out, it stays as it is.
        report_defaults (UpdateWorkspaceReportDefaultsRequest | Unset): What a new cost report in the workspace starts
            from. A part left out stays as it is.
        default_dashboard_id (None | str | Unset): The workspace's default dashboard, which Costnative marks and lists
            ahead of the others. The one a team's members open after signing in is their team's own, on its workspace
            access. Null leaves the workspace without one, but one the token may not see stays. Left out, it stays as it is.
        anomalies_exclude_marketplace (bool | Unset): Whether anomaly detection leaves out marketplace charges. Left
            out, it stays as it is.
        anomalies_exclude_commitment_fees (bool | Unset): Whether anomaly detection leaves out commitment fees:
            reservation and Savings Plan purchases and their recurring fees. Left out, it stays as it is.
        anomaly_notification_threshold (decimal.Decimal | str | Unset): The smallest rise over the usual cost that
            notifies of an anomaly, for a lasting increase what it adds a month, in the currency the workspace shows its
            figures in. `0` notifies of every anomaly. 0 or more, below 10^20 and with at most 8 decimal places. Left out,
            it stays as it is.
        is_anomaly_notification_enabled (bool | Unset): Whether anyone is notified of the workspace's anomalies. Off,
            they are still found and listed. Left out, it stays as it is.
        anomaly_channel_ids (list[str] | Unset): The notification channels that hear of the workspace's anomalies. An
            empty list removes them all, which leaves the notifications in Costnative. Left out, they stay as they are. At
            most 20.
        commitment_expiry_notice_days (int | Unset): How many days before its end a commitment counts as expiring and
            the workspace is notified. Left out, it stays as it is. From 7 to 180.
        commitment_expiry_channel_ids (list[str] | Unset): The notification channels that hear of the workspace's
            expiring commitments. An empty list removes them all, which leaves the notifications in Costnative. Left out,
            they stay as they are. At most 20.
        record_day (int | Unset): The day of the month, in the workspace's calendar, on which each saved cost report
            keeps a copy of the month before. The live figures go on following the providers' corrections. Left out, it
            stays as it is. From 1 to 28.
    """

    name: str | Unset = UNSET
    currency: str | Unset = UNSET
    is_currency_conversion_enabled: bool | Unset = UNSET
    conversion_method: WorkspaceConversionMethod | Unset = UNSET
    is_collection_enabled: bool | Unset = UNSET
    spread_commitment_discounts: bool | Unset = UNSET
    idle_capacity_spread: IdleCapacitySpread | str | Unset = UNSET
    time_zone: str | Unset = UNSET
    report_defaults: UpdateWorkspaceReportDefaultsRequest | Unset = UNSET
    default_dashboard_id: None | str | Unset = UNSET
    anomalies_exclude_marketplace: bool | Unset = UNSET
    anomalies_exclude_commitment_fees: bool | Unset = UNSET
    anomaly_notification_threshold: decimal.Decimal | str | Unset = UNSET
    is_anomaly_notification_enabled: bool | Unset = UNSET
    anomaly_channel_ids: list[str] | Unset = UNSET
    commitment_expiry_notice_days: int | Unset = UNSET
    commitment_expiry_channel_ids: list[str] | Unset = UNSET
    record_day: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        currency = self.currency

        is_currency_conversion_enabled = self.is_currency_conversion_enabled

        conversion_method: str | Unset = UNSET
        if not isinstance(self.conversion_method, Unset):
            conversion_method = self.conversion_method.value

        is_collection_enabled = self.is_collection_enabled

        spread_commitment_discounts = self.spread_commitment_discounts

        idle_capacity_spread = self.idle_capacity_spread

        time_zone = self.time_zone

        report_defaults: dict[str, Any] | Unset = UNSET
        if not isinstance(self.report_defaults, Unset):
            report_defaults = sent_object("report_defaults", self.report_defaults)

        default_dashboard_id: None | str | Unset
        if isinstance(self.default_dashboard_id, Unset):
            default_dashboard_id = UNSET
        else:
            default_dashboard_id = self.default_dashboard_id

        anomalies_exclude_marketplace = self.anomalies_exclude_marketplace

        anomalies_exclude_commitment_fees = self.anomalies_exclude_commitment_fees

        anomaly_notification_threshold: str | Unset = UNSET
        if not isinstance(self.anomaly_notification_threshold, Unset):
            anomaly_notification_threshold = sent_decimal(
                "anomaly_notification_threshold", self.anomaly_notification_threshold
            )

        is_anomaly_notification_enabled = self.is_anomaly_notification_enabled

        anomaly_channel_ids: list[str] | Unset = UNSET
        if not isinstance(self.anomaly_channel_ids, Unset):
            anomaly_channel_ids = self.anomaly_channel_ids

        commitment_expiry_notice_days = self.commitment_expiry_notice_days

        commitment_expiry_channel_ids: list[str] | Unset = UNSET
        if not isinstance(self.commitment_expiry_channel_ids, Unset):
            commitment_expiry_channel_ids = self.commitment_expiry_channel_ids

        record_day = self.record_day

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if currency is not UNSET:
            field_dict["currency"] = currency
        if is_currency_conversion_enabled is not UNSET:
            field_dict["isCurrencyConversionEnabled"] = is_currency_conversion_enabled
        if conversion_method is not UNSET:
            field_dict["conversionMethod"] = conversion_method
        if is_collection_enabled is not UNSET:
            field_dict["isCollectionEnabled"] = is_collection_enabled
        if spread_commitment_discounts is not UNSET:
            field_dict["spreadCommitmentDiscounts"] = spread_commitment_discounts
        if idle_capacity_spread is not UNSET:
            field_dict["idleCapacitySpread"] = idle_capacity_spread
        if time_zone is not UNSET:
            field_dict["timeZone"] = time_zone
        if report_defaults is not UNSET:
            field_dict["reportDefaults"] = report_defaults
        if default_dashboard_id is not UNSET:
            field_dict["defaultDashboardId"] = default_dashboard_id
        if anomalies_exclude_marketplace is not UNSET:
            field_dict["anomaliesExcludeMarketplace"] = anomalies_exclude_marketplace
        if anomalies_exclude_commitment_fees is not UNSET:
            field_dict["anomaliesExcludeCommitmentFees"] = (
                anomalies_exclude_commitment_fees
            )
        if anomaly_notification_threshold is not UNSET:
            field_dict["anomalyNotificationThreshold"] = anomaly_notification_threshold
        if is_anomaly_notification_enabled is not UNSET:
            field_dict["isAnomalyNotificationEnabled"] = is_anomaly_notification_enabled
        if anomaly_channel_ids is not UNSET:
            field_dict["anomalyChannelIds"] = anomaly_channel_ids
        if commitment_expiry_notice_days is not UNSET:
            field_dict["commitmentExpiryNoticeDays"] = commitment_expiry_notice_days
        if commitment_expiry_channel_ids is not UNSET:
            field_dict["commitmentExpiryChannelIds"] = commitment_expiry_channel_ids
        if record_day is not UNSET:
            field_dict["recordDay"] = record_day

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.update_workspace_report_defaults_request import (
            UpdateWorkspaceReportDefaultsRequest,
        )

        d = dict(src_dict)
        name = d.pop("name", UNSET)

        currency = d.pop("currency", UNSET)

        is_currency_conversion_enabled = d.pop("isCurrencyConversionEnabled", UNSET)

        _conversion_method = d.pop("conversionMethod", UNSET)
        conversion_method: WorkspaceConversionMethod | Unset
        if isinstance(_conversion_method, Unset):
            conversion_method = UNSET
        else:
            conversion_method = WorkspaceConversionMethod(_conversion_method)

        is_collection_enabled = d.pop("isCollectionEnabled", UNSET)

        spread_commitment_discounts = d.pop("spreadCommitmentDiscounts", UNSET)

        idle_capacity_spread = d.pop("idleCapacitySpread", UNSET)

        time_zone = d.pop("timeZone", UNSET)

        _report_defaults = d.pop("reportDefaults", UNSET)
        report_defaults: UpdateWorkspaceReportDefaultsRequest | Unset
        if isinstance(_report_defaults, Unset):
            report_defaults = UNSET
        else:
            report_defaults = UpdateWorkspaceReportDefaultsRequest.from_dict(
                _report_defaults
            )

        def _parse_default_dashboard_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        default_dashboard_id = _parse_default_dashboard_id(
            d.pop("defaultDashboardId", UNSET)
        )

        anomalies_exclude_marketplace = d.pop("anomaliesExcludeMarketplace", UNSET)

        anomalies_exclude_commitment_fees = d.pop(
            "anomaliesExcludeCommitmentFees", UNSET
        )

        anomaly_notification_threshold = d.pop("anomalyNotificationThreshold", UNSET)

        is_anomaly_notification_enabled = d.pop("isAnomalyNotificationEnabled", UNSET)

        anomaly_channel_ids = cast(list[str], d.pop("anomalyChannelIds", UNSET))

        commitment_expiry_notice_days = d.pop("commitmentExpiryNoticeDays", UNSET)

        commitment_expiry_channel_ids = cast(
            list[str], d.pop("commitmentExpiryChannelIds", UNSET)
        )

        record_day = d.pop("recordDay", UNSET)

        update_workspace_request = cls(
            name=name,
            currency=currency,
            is_currency_conversion_enabled=is_currency_conversion_enabled,
            conversion_method=conversion_method,
            is_collection_enabled=is_collection_enabled,
            spread_commitment_discounts=spread_commitment_discounts,
            idle_capacity_spread=idle_capacity_spread,
            time_zone=time_zone,
            report_defaults=report_defaults,
            default_dashboard_id=default_dashboard_id,
            anomalies_exclude_marketplace=anomalies_exclude_marketplace,
            anomalies_exclude_commitment_fees=anomalies_exclude_commitment_fees,
            anomaly_notification_threshold=anomaly_notification_threshold,
            is_anomaly_notification_enabled=is_anomaly_notification_enabled,
            anomaly_channel_ids=anomaly_channel_ids,
            commitment_expiry_notice_days=commitment_expiry_notice_days,
            commitment_expiry_channel_ids=commitment_expiry_channel_ids,
            record_day=record_day,
        )

        return update_workspace_request
