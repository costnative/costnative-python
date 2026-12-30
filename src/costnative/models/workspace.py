from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._values import sent_instant, sent_object
from ..models.exchange_rate_method import ExchangeRateMethod
from ..models.idle_capacity_spread import IdleCapacitySpread

if TYPE_CHECKING:
    from ..models.workspace_report_defaults import WorkspaceReportDefaults


T = TypeVar("T", bound="Workspace")


@_attrs_define
class Workspace:
    """
    Attributes:
        id (str): The workspace's ID.
        name (str): The workspace's name.
        currency (str): The workspace's currency, as an ISO 4217 code such as `EUR`: what every figure is converted into
            while conversion is on, and what a figure is shown in where none is billed while it is off.
        is_currency_conversion_enabled (bool): Whether every figure is converted into the workspace's `currency`. Off,
            figures keep their billing currency.
        conversion_method (ExchangeRateMethod | str): Which exchange rate converts a charge while conversion is on:
            `monthlyAverage`, the ECB average over the charge's month, or `transactionDate`, the ECB rate on the charge's
            day. An exchange rate policy agreed with Costnative decides in its place: `GET
            /v1/workspaces/{workspaceId}/exchange-rate-policy` answers the one that counts.
        is_collection_enabled (bool): Whether Costnative collects from the workspace's connections on its own schedule.
            Off, a connection is still collected on request, and on schedule while another workspace syncs it.
        spread_commitment_discounts (bool): Whether the workspace's effective cost figures spread AWS Savings Plan and
            Reserved Instance discounts evenly across each day's eligible usage. Billed figures, connection totals and
            commitment coverage stay the same.
        idle_capacity_spread (IdleCapacitySpread | str): How the workspace's figures show a Kubernetes cluster's idle
            capacity: `off` as a line of its own, `byCluster` and `byNode` shared each day among what ran on the cluster or
            the node, in proportion to its cost. A cluster's total and the Kubernetes efficiency figures stay the same.
        time_zone (str): The IANA time zone the workspace's calendar follows, such as `Europe/Berlin`: its "today", its
            budget and alert periods and the default of its report schedules.
        report_defaults (WorkspaceReportDefaults): What a new cost report in the workspace starts from for every part
            its request leaves out: what it counts, its window and how it splits the cost over time.
        default_dashboard_id (None | str): The workspace's default dashboard, which Costnative marks and lists ahead of
            the others. The one a team's members open after signing in is their team's own, on its workspace access. Null
            when there is none, or when the token may not see it.
        anomalies_exclude_marketplace (bool): Whether anomaly detection leaves out marketplace charges.
        anomalies_exclude_commitment_fees (bool): Whether anomaly detection leaves out commitment fees: reservation and
            Savings Plan purchases and their recurring fees.
        anomaly_notification_threshold (str): The smallest rise over the usual cost that notifies of an anomaly, for a
            lasting increase what it adds a month, in the currency the workspace shows its figures in. `0` notifies of every
            anomaly.
        is_anomaly_notification_enabled (bool): Whether anyone is notified of the workspace's anomalies. Off, they are
            still found and listed.
        anomaly_channel_ids (list[str]): The notification channels that hear of the workspace's anomalies. Empty when
            they are notified in Costnative alone.
        commitment_expiry_notice_days (int): How many days before its end a commitment counts as expiring and the
            workspace is notified. From 7 to 180.
        commitment_expiry_channel_ids (list[str]): The notification channels that hear of the workspace's expiring
            commitments. Empty when they are notified in Costnative alone.
        record_day (int): The day of the month, in the workspace's calendar, on which each saved cost report keeps a
            copy of the month before. The live figures go on following the providers' corrections. From 1 to 28.
        assistant_terms (None | str): What the workspace's words mean, such as which tag is the team, as an Owner wrote
            it in Costnative for every AI assistant connected to the workspace. No request changes it. Null when there is
            none, and always null in a list of workspaces.
        connection_count (int): How many connections the workspace has, those switched off in it included.
        created_at (datetime.datetime): When the workspace was created.
        updated_at (datetime.datetime | None): When the workspace last changed. Null before the first change.
    """

    id: str
    name: str
    currency: str
    is_currency_conversion_enabled: bool
    conversion_method: ExchangeRateMethod | str
    is_collection_enabled: bool
    spread_commitment_discounts: bool
    idle_capacity_spread: IdleCapacitySpread | str
    time_zone: str
    report_defaults: WorkspaceReportDefaults
    default_dashboard_id: None | str
    anomalies_exclude_marketplace: bool
    anomalies_exclude_commitment_fees: bool
    anomaly_notification_threshold: str
    is_anomaly_notification_enabled: bool
    anomaly_channel_ids: list[str]
    commitment_expiry_notice_days: int
    commitment_expiry_channel_ids: list[str]
    record_day: int
    assistant_terms: None | str
    connection_count: int
    created_at: datetime.datetime
    updated_at: datetime.datetime | None

    etag: str | None = _attrs_field(init=False, default=None, eq=False, repr=False)
    """The version this answer holds, for ``if_match``. ``None`` on one read from a list."""

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        currency = self.currency

        is_currency_conversion_enabled = self.is_currency_conversion_enabled

        conversion_method = self.conversion_method

        is_collection_enabled = self.is_collection_enabled

        spread_commitment_discounts = self.spread_commitment_discounts

        idle_capacity_spread = self.idle_capacity_spread

        time_zone = self.time_zone

        report_defaults = sent_object("report_defaults", self.report_defaults)

        default_dashboard_id: None | str
        default_dashboard_id = self.default_dashboard_id

        anomalies_exclude_marketplace = self.anomalies_exclude_marketplace

        anomalies_exclude_commitment_fees = self.anomalies_exclude_commitment_fees

        anomaly_notification_threshold = self.anomaly_notification_threshold

        is_anomaly_notification_enabled = self.is_anomaly_notification_enabled

        anomaly_channel_ids = self.anomaly_channel_ids

        commitment_expiry_notice_days = self.commitment_expiry_notice_days

        commitment_expiry_channel_ids = self.commitment_expiry_channel_ids

        record_day = self.record_day

        assistant_terms: None | str
        assistant_terms = self.assistant_terms

        connection_count = self.connection_count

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
                "name": name,
                "currency": currency,
                "isCurrencyConversionEnabled": is_currency_conversion_enabled,
                "conversionMethod": conversion_method,
                "isCollectionEnabled": is_collection_enabled,
                "spreadCommitmentDiscounts": spread_commitment_discounts,
                "idleCapacitySpread": idle_capacity_spread,
                "timeZone": time_zone,
                "reportDefaults": report_defaults,
                "defaultDashboardId": default_dashboard_id,
                "anomaliesExcludeMarketplace": anomalies_exclude_marketplace,
                "anomaliesExcludeCommitmentFees": anomalies_exclude_commitment_fees,
                "anomalyNotificationThreshold": anomaly_notification_threshold,
                "isAnomalyNotificationEnabled": is_anomaly_notification_enabled,
                "anomalyChannelIds": anomaly_channel_ids,
                "commitmentExpiryNoticeDays": commitment_expiry_notice_days,
                "commitmentExpiryChannelIds": commitment_expiry_channel_ids,
                "recordDay": record_day,
                "assistantTerms": assistant_terms,
                "connectionCount": connection_count,
                "createdAt": created_at,
                "updatedAt": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.workspace_report_defaults import WorkspaceReportDefaults

        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        currency = d.pop("currency")

        is_currency_conversion_enabled = d.pop("isCurrencyConversionEnabled")

        conversion_method = d.pop("conversionMethod")

        is_collection_enabled = d.pop("isCollectionEnabled")

        spread_commitment_discounts = d.pop("spreadCommitmentDiscounts")

        idle_capacity_spread = d.pop("idleCapacitySpread")

        time_zone = d.pop("timeZone")

        report_defaults = WorkspaceReportDefaults.from_dict(d.pop("reportDefaults"))

        def _parse_default_dashboard_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        default_dashboard_id = _parse_default_dashboard_id(d.pop("defaultDashboardId"))

        anomalies_exclude_marketplace = d.pop("anomaliesExcludeMarketplace")

        anomalies_exclude_commitment_fees = d.pop("anomaliesExcludeCommitmentFees")

        anomaly_notification_threshold = d.pop("anomalyNotificationThreshold")

        is_anomaly_notification_enabled = d.pop("isAnomalyNotificationEnabled")

        anomaly_channel_ids = cast(list[str], d.pop("anomalyChannelIds"))

        commitment_expiry_notice_days = d.pop("commitmentExpiryNoticeDays")

        commitment_expiry_channel_ids = cast(
            list[str], d.pop("commitmentExpiryChannelIds")
        )

        record_day = d.pop("recordDay")

        def _parse_assistant_terms(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        assistant_terms = _parse_assistant_terms(d.pop("assistantTerms"))

        connection_count = d.pop("connectionCount")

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

        workspace = cls(
            id=id,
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
            assistant_terms=assistant_terms,
            connection_count=connection_count,
            created_at=created_at,
            updated_at=updated_at,
        )

        return workspace
