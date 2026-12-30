"""Generated from the Public API document. Do not edit."""

from __future__ import annotations

import builtins
import datetime
import decimal

from .._core import AsyncPages, AsyncResource, Operation, Pages, Resource, ResponseInfo
from .._values import sent_day, sent_decimal
from ..models.change_direction import ChangeDirection
from ..models.change_layout import ChangeLayout
from ..models.comparison_mode import ComparisonMode
from ..models.cost_basis import CostBasis
from ..models.cost_change import CostChange
from ..models.cost_change_dimension import CostChangeDimension
from ..models.cost_change_tree import CostChangeTree
from ..models.cost_data import CostData
from ..models.cost_data_point import CostDataPoint
from ..models.cost_dimension_value import CostDimensionValue
from ..models.cost_dimension_value_page import CostDimensionValuePage
from ..models.cost_forecast import CostForecast
from ..models.cost_measure import CostMeasure
from ..models.cost_summary import CostSummary
from ..models.date_range import DateRange
from ..models.granularity import Granularity
from ..types import UNSET, Unset

_GET_CHANGE: Operation[CostChange] = Operation(
    "costs.get_change", "GET", "/v1/costs/change", {200: CostChange.from_dict}
)
_GET_CHANGE_TREE: Operation[CostChangeTree] = Operation(
    "costs.get_change_tree",
    "GET",
    "/v1/costs/change-tree",
    {200: CostChangeTree.from_dict},
)
_GET_FORECAST: Operation[CostForecast] = Operation(
    "costs.get_forecast", "GET", "/v1/costs/forecast", {200: CostForecast.from_dict}
)
_GET_SUMMARY: Operation[CostSummary] = Operation(
    "costs.get_summary", "GET", "/v1/costs/summary", {200: CostSummary.from_dict}
)
_LIST_DIMENSION_VALUES: Operation[CostDimensionValuePage] = Operation(
    "costs.list_dimension_values",
    "GET",
    "/v1/costs/dimension-values",
    {200: CostDimensionValuePage.from_dict},
    largest_page=100,
)
_QUERY: Operation[CostData] = Operation(
    "costs.query",
    "GET",
    "/v1/costs",
    {200: CostData.from_dict},
    largest_page=5000,
    pins_data=True,
)


class CostsResource(Resource):
    """The operations of ``client.costs``."""

    def get_change(
        self,
        *,
        month: str,
        workspace_id: str | Unset = UNSET,
        group_by: CostChangeDimension | str | Unset = UNSET,
        limit: int | Unset = UNSET,
        cost_basis: CostBasis | str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> CostChange:
        """Get cost change.

        Explains one calendar month's cost against the same-length period before it, by service, resource,
        account or segment. For each billing currency it gives the totals, the largest changes with their type
        (`added`, `removed`, `increased` or `decreased`) and `otherChange`, all the rest added together. The
        changes add up to the total change. Each change also carries its split: more or less use, a different
        price per unit, a different mix and the part that could not be split, which add up to that change but
        for the rounding of each to eight decimal places. usageChange, rateChange and mixChange are null
        together where nothing could be split, such as cost whose source states no SKU or no quantity, and
        unsplitChange then holds the whole change. rateChange follows what was paid per unit, so discounts,
        commitments and free tiers move it as much as a list price does. Amounts are in their billing
        currency, on billed or effective cost, whichever `cost_basis` names or the workspace's reports default
        to, with tax and without credits and refunds. A month whose last days are still arriving, the running
        month always, is compared only through its last settled day, normally two days ago, against as many
        days before it; `end_date` says where. Part of change investigation: a plan without it is refused with
        403 plan_upgrade_required. Needs a token with `viewCosts` on the workspace.

        It sends `GET /v1/costs/change`.

        Args:
            month: The UTC calendar month to explain, as YYYY-MM. Any other form is refused with 400.
            workspace_id: The workspace whose cost is compared. Left out, it is the client's `workspace_id`.
            group_by: What the change is broken down by, as `GET /v1/costs` names a dimension: `serviceName`,
                `resourceName`, `subAccount` or `segment`.
            limit: How many of the largest changes to return. The rest are added together in `otherChange`.
                From 0 to 100.
            cost_basis: Which cost both periods add up: `billed`, or `effective`, which spreads a commitment's
                price over the usage it covers. Effective cost here is as the provider states it, before the
                organization's cost adjustments and without spreading commitment discounts. `list` and
                `contracted` are refused, since a change is not split on them. Left out, it is the workspace's
                report default, or effective cost where that default is one of those two.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _GET_CHANGE,
            query={
                "workspaceId": self._client._needed_workspace(workspace_id),
                "month": month,
                "groupBy": group_by,
                "limit": limit,
                "costBasis": cost_basis,
            },
            timeout=timeout,
            response_info=response_info,
        )

    def get_change_tree(
        self,
        *,
        group_by: builtins.list[str],
        workspace_id: str | Unset = UNSET,
        cost_report_id: None | str | Unset = UNSET,
        date_range: DateRange | str | None | Unset = UNSET,
        start_date: datetime.date | None | Unset = UNSET,
        end_date: datetime.date | None | Unset = UNSET,
        comparison_mode: ComparisonMode | str | None | Unset = UNSET,
        comparison_start_date: datetime.date | None | Unset = UNSET,
        comparison_end_date: datetime.date | None | Unset = UNSET,
        filter_: None | str | Unset = UNSET,
        saved_filter_id: None | str | Unset = UNSET,
        limit: int | Unset = UNSET,
        min_amount: decimal.Decimal | str | Unset = UNSET,
        min_percent: float | Unset = UNSET,
        direction: ChangeDirection | str | Unset = UNSET,
        layout: ChangeLayout | str | Unset = UNSET,
        include_credits: bool | None | Unset = UNSET,
        include_refunds: bool | None | Unset = UNSET,
        include_tax: bool | None | Unset = UNSET,
        cost_basis: CostBasis | str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> CostChangeTree:
        """Get cost change tree.

        A report's change as risers and fallers over one to four grouping slots, any a report takes (tags,
        virtual tags and segments included): the window against its comparison window, through the settled day
        as the report's change compares them, so level one sums to the report's change. Per direction, the
        `limit` largest level-one nodes past both thresholds and the three largest children of each that moved
        the same way; or, as a table, the `limit` largest rows of the deepest level. Name a saved report with
        `cost_report_id`, or give a `date_range`, or `start_date` and `end_date`; with neither the window is
        the last 30 days. A saved report is read with its own settings. Without one, `cost_basis`,
        `include_credits`, `include_refunds` and `include_tax` take the workspace's report defaults where they
        are left out. The answer says what counted. Part of change investigation: a plan without it is refused
        with 403 plan_upgrade_required. Needs a token with `viewCosts` on the workspace for every read, and
        `viewCostReports` too for a saved report named by costReportId or a saved filter named by
        savedFilterId.

        It sends `GET /v1/costs/change-tree`.

        Args:
            group_by: The tree's levels, one to four grouping slots repeated in order. A slot is one of
                `provider`, `providerName`, `subAccount`, `serviceName`, `region`, `resourceName`,
                `chargeCategory`, `segment`, `cluster`, `namespace`, `billingAccount`, `serviceCategory`,
                `serviceSubcategory`, `usageUnit`, `chargeClass`, `tagged`, `resourceId`, `commitmentStatus`,
                `commitmentType`, `pricingCategory`, `sku`, `commitmentId`, `operation`, `chargeDescription`,
                `resourceType`, `productFamily`, `skuId`, `invoiceId`, `invoiceIssuer`, `billingPeriod`,
                `resourceGroup`, `availabilityZone`, `chargeFrequency`, `marketplace`, `regionCountry`,
                `workload`, `nodePool`, `machineType`, `machineFamily`, `purchaseOption`, `connection`, or
                `tag:<key>` for a tag key, `virtualTag:<id>` for a virtual tag's id and
                `lookupColumn:<lookupTableId>.<column>` for a column of a lookup table. Names match in any
                case.
            workspace_id: The workspace whose cost is compared. Left out, it is the client's `workspace_id`.
            cost_report_id: A saved report of the workspace, read with its own filter, window, comparison and
                money settings.
            date_range: The days read, by name, such as `lastMonth`, or `custom` for `start_date` and
                `end_date`. A named range ends on the day the workspace's time zone shows now, and the answer
                holds the dates it stands for. Without it and without dates, the read covers `last30Days`.
                Refused with `cost_report_id`, which reads the report as saved.
            start_date: The first day read. Both dates are sent together, alone or with `dateRange=custom`,
                and refused with any other `date_range`. Refused with `cost_report_id`, which reads the report
                as saved.
            end_date: The last day read, itself included, not before `start_date`. Both dates are sent
                together, alone or with `dateRange=custom`, and refused with any other `date_range`. Refused
                with `cost_report_id`, which reads the report as saved.
            comparison_mode: What the window is compared with: `previousPeriod`, the same number of days
                before it (the default), `samePeriodLastYear`, or `custom` for the days of
                `comparison_start_date` and `comparison_end_date`. A tree always compares, so `none` is
                refused.
            comparison_start_date: The first day of a custom comparison. Required with `custom`, refused with
                any other `comparison_mode`.
            comparison_end_date: The last day of a custom comparison, itself included. Required with `custom`,
                refused with any other `comparison_mode`.
            filter_: The cost filter, as its JSON document or as CQL text. Omitted means no filter.
            saved_filter_id: A saved filter of the workspace to read through, for a filter too long for an
                address. Refused beside `filter_`. The token also needs `viewCostReports` on the workspace.
                Refused with `cost_report_id`, which reads the report as saved.
            limit: Level-one nodes per direction, or rows per direction in the table layout. From 5 to 50.
            min_amount: The smallest absolute change a node shows, in the presented currency, 0 or more.
            min_percent: The smallest absolute change a node shows, in percent of its previous cost, 0 or
                more; a value new in the window passes it.
            direction: Which changes are listed: `both`, `increases` or `decreases`.
            layout: `tree`: nested levels; `table`: the deepest level's rows by their full path.
            include_credits: Whether credits count. Left out, it is the workspace's report default. The answer
                says what counted. Refused with `cost_report_id`, which reads the report as saved.
            include_refunds: Whether refunds and corrections count. Left out, it is the workspace's report
                default. The answer says what counted. Refused with `cost_report_id`, which reads the report
                as saved.
            include_tax: Whether tax counts. Left out, it is the workspace's report default. The answer says
                what counted. Refused with `cost_report_id`, which reads the report as saved.
            cost_basis: Which cost counts: `billed`, `effective`, `list` or `contracted`. List and contracted
                cost count the rows whose source states them. Left out, it is the workspace's report default.
                The answer says what counted. Refused with `cost_report_id`, which reads the report as saved.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _GET_CHANGE_TREE,
            query={
                "workspaceId": self._client._needed_workspace(workspace_id),
                "costReportId": cost_report_id,
                "dateRange": date_range,
                "startDate": sent_day("start_date", start_date),
                "endDate": sent_day("end_date", end_date),
                "comparisonMode": comparison_mode,
                "comparisonStartDate": sent_day(
                    "comparison_start_date", comparison_start_date
                ),
                "comparisonEndDate": sent_day(
                    "comparison_end_date", comparison_end_date
                ),
                "filter": filter_,
                "savedFilterId": saved_filter_id,
                "groupBy": group_by,
                "limit": limit,
                "minAmount": sent_decimal("min_amount", min_amount),
                "minPercent": min_percent,
                "direction": direction,
                "layout": layout,
                "includeCredits": include_credits,
                "includeRefunds": include_refunds,
                "includeTax": include_tax,
                "costBasis": cost_basis,
            },
            timeout=timeout,
            response_info=response_info,
        )

    def get_forecast(
        self,
        *,
        workspace_id: str | Unset = UNSET,
        month_count: int | Unset = UNSET,
        include_accuracy: bool | Unset = UNSET,
        cost_basis: CostBasis | str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> CostForecast:
        """Get cost forecast.

        Returns the cost forecast of the current month and the months after it. Credits, refunds and tax count
        as the workspace's report defaults say, which the answer names. `lowerBound` and `upperBound` hold
        about four of five outcomes, measured on what earlier forecasts of the same cost missed. More than
        three months ahead they are a rough guide. Needs a token with `viewCosts` on the workspace.

        It sends `GET /v1/costs/forecast`.

        Args:
            workspace_id: The workspace whose cost is forecast. Left out, it is the client's `workspace_id`.
            month_count: How many months to answer, the current one first. From 1 to 12.
            include_accuracy: Also answer `accuracy`: how close the forecast of up to six past months came to
                what they cost.
            cost_basis: Which cost is forecast: `billed`, `effective`, `list` or `contracted`. List and
                contracted count the rows whose source states them, and `providers_without_cost_basis` names
                the rest. Left out, it is the workspace's report default. The answer says which was forecast.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _GET_FORECAST,
            query={
                "workspaceId": self._client._needed_workspace(workspace_id),
                "monthCount": month_count,
                "includeAccuracy": include_accuracy,
                "costBasis": cost_basis,
            },
            timeout=timeout,
            response_info=response_info,
        )

    def get_summary(
        self,
        *,
        date_range: DateRange | str | None | Unset = UNSET,
        start_date: datetime.date | None | Unset = UNSET,
        end_date: datetime.date | None | Unset = UNSET,
        workspace_id: str | Unset = UNSET,
        connection_ids: builtins.list[str] | None | Unset = UNSET,
        filter_: None | str | Unset = UNSET,
        saved_filter_id: None | str | Unset = UNSET,
        include_credits: bool | None | Unset = UNSET,
        include_refunds: bool | None | Unset = UNSET,
        include_tax: bool | None | Unset = UNSET,
        cost_basis: CostBasis | str | None | Unset = UNSET,
        include_estimates: bool | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> CostSummary:
        """Get cost summary.

        Returns aggregated cost summary with comparisons. A service's `percent` is its share of the window's
        total cost; with conversion off over several currencies, of the total in its own currency. The window
        is `start_date` and `end_date`, or a `date_range` such as `lastMonth`, or the last 30 days when none
        is sent; `start_date`, `end_date`, `date_range` and `time_zone` answer it. A named range ends on the
        day the workspace's time zone shows now, UTC's when no workspace is named, so its last days can run
        past `settled_through_date`, whose cost is still arriving and can still change. A read that names a
        workspace, or is made with a workspace token, takes that workspace's report defaults for `cost_basis`,
        `include_credits`, `include_refunds` and `include_tax` where they are left out, so its total is the
        console's. The answer says what counted. Needs a token with `viewCosts`; a workspace token lists its
        own workspace only. It also needs `viewCostReports` to read cost through a saved filter.

        It sends `GET /v1/costs/summary`.

        Args:
            date_range: The days read, by name, such as `lastMonth`, or `custom` for `start_date` and
                `end_date`. A named range ends on the day the workspace's time zone shows now, or UTC's when
                no workspace is named, and the answer holds the dates it stands for. Without it and without
                dates, the read covers `last30Days`.
            start_date: The first day read. Both dates are sent together, alone or with `dateRange=custom`,
                and refused with any other `date_range`.
            end_date: The last day read, itself included, not before `start_date`. Both dates are sent
                together, alone or with `dateRange=custom`, and refused with any other `date_range`.
            workspace_id: The workspace whose currency settings present the totals. Without one, every total
                stays in its billing currency, and a window that mixes currencies returns no combined total
                and one per currency in `currencyConversion.totalsByCurrency`. Left out, it is the client's
                `workspace_id`.
            connection_ids: Only the cost of these connections, by ID, the parameter repeated for each.
                Omitted means every connection the token reads. A Kubernetes cluster's rows, whose nodes a
                cloud connection already bills, then count only when a filter names Kubernetes. At most 100
                values.
            filter_: The cost filter, as its JSON document or as CQL text such as `costs.provider = 'aws' AND
                costs.region LIKE 'eu-%'`; the language is described in the documentation's guide Filter with
                CQL. Omitted means no filter.
            saved_filter_id: A saved filter of the workspace to read through, for a filter too long for an
                address. Refused beside `filter_` and without `workspace_id`. The token also needs
                `viewCostReports` on the workspace.
            include_credits: Whether credits count. Left out, it is the workspace's report default, and
                `false` when no workspace is named. The answer says what counted.
            include_refunds: Whether refunds and corrections count. Left out, it is the workspace's report
                default, and `false` when no workspace is named. The answer says what counted.
            include_tax: Whether tax counts. Left out, it is the workspace's report default, and `true` when
                no workspace is named. The answer says what counted.
            cost_basis: Which cost counts: `billed`, `effective`, `list` or `contracted`. List and contracted
                cost count the rows whose source states them. Left out, it is the workspace's report default,
                and effective cost when no workspace is named. The answer says what counted.
            include_estimates: Adds `total_estimated_cost`, the unbilled-day estimates of each source billed
                by the month: its last billed month's cost per day, carried onto each later day up to
                yesterday until the next bill replaces them. Every other figure stays billed. These are not
                the cost-of-change estimates of `/v1/cost-estimates`. Omitted or false, the response does not
                carry the field.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _GET_SUMMARY,
            query={
                "dateRange": date_range,
                "startDate": sent_day("start_date", start_date),
                "endDate": sent_day("end_date", end_date),
                "workspaceId": self._client._default_workspace(workspace_id),
                "connectionIds": connection_ids,
                "filter": filter_,
                "savedFilterId": saved_filter_id,
                "includeCredits": include_credits,
                "includeRefunds": include_refunds,
                "includeTax": include_tax,
                "costBasis": cost_basis,
                "includeEstimates": include_estimates,
            },
            timeout=timeout,
            response_info=response_info,
        )

    def list_dimension_values(
        self,
        *,
        dimension: str,
        workspace_id: str | Unset = UNSET,
        date_range: DateRange | str | None | Unset = UNSET,
        start_date: datetime.date | None | Unset = UNSET,
        end_date: datetime.date | None | Unset = UNSET,
        filter_: None | str | Unset = UNSET,
        search: None | str | Unset = UNSET,
        saved_filter_id: None | str | Unset = UNSET,
        include_credits: bool | None | Unset = UNSET,
        include_refunds: bool | None | Unset = UNSET,
        include_tax: bool | None | Unset = UNSET,
        cost_basis: CostBasis | str | None | Unset = UNSET,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> Pages[CostDimensionValue, CostDimensionValuePage]:
        """List cost dimension values.

        Lists the values of one dimension, such as the services or a tag key's values, ranked by what each
        cost over the window and filter, largest first, each with its cost in the workspace's currency and,
        for an account, its name. Without dates and without `date_range` the window is the workspace's last 30
        days. A read that names a workspace, or is made with a workspace token, takes that workspace's report
        defaults for `cost_basis`, `include_credits`, `include_refunds` and `include_tax` where they are left
        out, so its total is the console's. The answer says what counted. With conversion off over several
        currencies, no cost is added, so the values come by name with no cost and no currency. Needs a token
        with `viewCosts` on the workspace. It also needs `viewCostReports` to read cost through a saved
        filter.

        It sends `GET /v1/costs/dimension-values`.

        Args:
            dimension: The one slot whose values are listed, written as `groupBy` on `GET /v1/costs` writes
                it. A slot is one of `provider`, `providerName`, `subAccount`, `serviceName`, `region`,
                `resourceName`, `chargeCategory`, `segment`, `cluster`, `namespace`, `billingAccount`,
                `serviceCategory`, `serviceSubcategory`, `usageUnit`, `chargeClass`, `tagged`, `resourceId`,
                `commitmentStatus`, `commitmentType`, `pricingCategory`, `sku`, `commitmentId`, `operation`,
                `chargeDescription`, `resourceType`, `productFamily`, `skuId`, `invoiceId`, `invoiceIssuer`,
                `billingPeriod`, `resourceGroup`, `availabilityZone`, `chargeFrequency`, `marketplace`,
                `regionCountry`, `workload`, `nodePool`, `machineType`, `machineFamily`, `purchaseOption`,
                `connection`, or `tag:<key>` for a tag key, `virtualTag:<id>` for a virtual tag's id and
                `lookupColumn:<lookupTableId>.<column>` for a column of a lookup table. Names match in any
                case. `virtualTag` and `segment` have no value list.
            workspace_id: The workspace whose cost the values are read from. Left out, it is the client's
                `workspace_id`.
            date_range: The days read, by name, such as `lastMonth`, or `custom` for `start_date` and
                `end_date`. A named range ends on the day the workspace's time zone shows now, and the answer
                holds the dates it stands for. Without it and without dates, the read covers `last30Days`.
            start_date: The first day read. Both dates are sent together, alone or with `dateRange=custom`,
                and refused with any other `date_range`.
            end_date: The last day read, itself included, not before `start_date`. Both dates are sent
                together, alone or with `dateRange=custom`, and refused with any other `date_range`.
            filter_: The cost filter, as its JSON document or as CQL text such as `costs.provider = 'aws' AND
                costs.region LIKE 'eu-%'`; the language is described in the documentation's guide Filter with
                CQL. Omitted means no filter.
            search: Only values holding this text, in any case. An account's name on the bill may hold it
                instead, and for `connection` only the connection's name is searched, not its ID. At most 200
                characters.
            saved_filter_id: A saved filter of the workspace to read through, for a filter too long for an
                address. Refused beside `filter_`. The token also needs `viewCostReports` on the workspace.
            include_credits: Whether credits count. Left out, it is the workspace's report default. The answer
                says what counted.
            include_refunds: Whether refunds and corrections count. Left out, it is the workspace's report
                default. The answer says what counted.
            include_tax: Whether tax counts. Left out, it is the workspace's report default. The answer says
                what counted.
            cost_basis: Which cost counts: `billed`, `effective`, `list` or `contracted`. List and contracted
                cost count the rows whose source states them. Left out, it is the workspace's report default.
                The answer says what counted.
            page: The page to return, counted from 1. A page below 1 is refused; one past the last returns no
                items.
            limit: Items per page, from 1 to 100. A value outside that range is refused.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
        """
        return Pages(
            self._client,
            self._client._paged(
                _LIST_DIMENSION_VALUES,
                {
                    "workspaceId": self._client._needed_workspace(workspace_id),
                    "dimension": dimension,
                    "dateRange": date_range,
                    "startDate": sent_day("start_date", start_date),
                    "endDate": sent_day("end_date", end_date),
                    "filter": filter_,
                    "search": search,
                    "savedFilterId": saved_filter_id,
                    "includeCredits": include_credits,
                    "includeRefunds": include_refunds,
                    "includeTax": include_tax,
                    "costBasis": cost_basis,
                    "page": page,
                    "limit": limit,
                },
                (),
                timeout,
            ),
        )

    def query(
        self,
        *,
        date_range: DateRange | str | None | Unset = UNSET,
        start_date: datetime.date | None | Unset = UNSET,
        end_date: datetime.date | None | Unset = UNSET,
        workspace_id: str | Unset = UNSET,
        granularity: Granularity | str | Unset = UNSET,
        group_by: builtins.list[str] | None | Unset = UNSET,
        connection_ids: builtins.list[str] | None | Unset = UNSET,
        filter_: None | str | Unset = UNSET,
        saved_filter_id: None | str | Unset = UNSET,
        include_credits: bool | None | Unset = UNSET,
        include_refunds: bool | None | Unset = UNSET,
        include_tax: bool | None | Unset = UNSET,
        cost_basis: CostBasis | str | None | Unset = UNSET,
        measure: CostMeasure | str | None | Unset = UNSET,
        count_of: None | str | Unset = UNSET,
        data_version: None | str | Unset = UNSET,
        include_estimates: bool | Unset = UNSET,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> Pages[CostDataPoint, CostData]:
        """Get cost data.

        Returns cost data grouped by up to four ordered dimensions, filtered by the supplied cost filter. The
        latest date comes first, and the rows of one date are by their grouping values. A page holds up to
        5,000 rows, and paging reaches 100,000 rows (page × limit): a larger read splits its date window into
        shorter ranges. Each row's `dimensions` object holds one value per `group_by` slot, keyed by the slot
        as `group_by` writes it: `serviceName`, or with a colon and the key for a tag or virtual tag
        (`tag:team`, `virtualTag:vtag_...`). An ungrouped read has an empty `dimensions`. The window is
        `start_date` and `end_date`, or a `date_range` such as `lastMonth`, or the last 30 days when none is
        sent; `meta.startDate`, `meta.endDate`, `meta.dateRange` and `meta.timeZone` answer it. A named range
        ends on the day the workspace's time zone shows now, UTC's when no workspace is named, so its last
        days can run past `meta.settledThroughDate`, whose cost is still arriving and can still change. A read
        that names a workspace, or is made with a workspace token, takes that workspace's report defaults for
        `cost_basis`, `include_credits`, `include_refunds` and `include_tax` where they are left out, so its
        total is the console's. The answer says what counted. A named range's `links` send the dates it
        resolved to in place of `date_range`, so every page reads the first page's window. Needs a token with
        `viewCosts`; a workspace token lists its own workspace only. It also needs `viewCostReports` to read
        cost through a saved filter.

        It sends `GET /v1/costs`.

        Args:
            date_range: The days read, by name, such as `lastMonth`, or `custom` for `start_date` and
                `end_date`. A named range ends on the day the workspace's time zone shows now, or UTC's when
                no workspace is named, and the answer holds the dates it stands for. Without it and without
                dates, the read covers `last30Days`.
            start_date: The first day read. Both dates are sent together, alone or with `dateRange=custom`,
                and refused with any other `date_range`.
            end_date: The last day read, itself included, not before `start_date`. Both dates are sent
                together, alone or with `dateRange=custom`, and refused with any other `date_range`.
            workspace_id: The workspace whose currency settings present the figures. Without one, every figure
                stays in its billing currency, and a window that mixes currencies returns totals per currency
                and no combined total. Left out, it is the client's `workspace_id`.
            granularity: The bin each row covers; `cumulative` is daily points that each carry the window's
                running total. `hour` reads UTC hours, each row carrying its `hour`, from the connections with
                hourly cost on, over at most 31 days within the last 62; the connections without hours are
                named in `meta.connectionsWithoutHours`. Left out, it is `day`.
            group_by: Up to four grouping slots, repeated in order: `groupBy=serviceName&groupBy=tag:team`. A
                slot is one of `provider`, `providerName`, `subAccount`, `serviceName`, `region`,
                `resourceName`, `chargeCategory`, `segment`, `cluster`, `namespace`, `billingAccount`,
                `serviceCategory`, `serviceSubcategory`, `usageUnit`, `chargeClass`, `tagged`, `resourceId`,
                `commitmentStatus`, `commitmentType`, `pricingCategory`, `sku`, `commitmentId`, `operation`,
                `chargeDescription`, `resourceType`, `productFamily`, `skuId`, `invoiceId`, `invoiceIssuer`,
                `billingPeriod`, `resourceGroup`, `availabilityZone`, `chargeFrequency`, `marketplace`,
                `regionCountry`, `workload`, `nodePool`, `machineType`, `machineFamily`, `purchaseOption`,
                `connection`, or `tag:<key>` for a tag key, `virtualTag:<id>` for a virtual tag's id and
                `lookupColumn:<lookupTableId>.<column>` for a column of a lookup table. Names match in any
                case. A `segment`, `virtualTag` or `lookupColumn` slot needs `workspace_id`. A `segment` slot
                never splits shared cost: it stays under `Unallocated`, and a cost report's data divides it.
                The operation's description says how each row's `dimensions` is keyed.
            connection_ids: Only the cost of these connections, by ID, the parameter repeated for each.
                Omitted means every connection the token reads. A Kubernetes cluster's rows, whose nodes a
                cloud connection already bills, then count only when a filter or a grouping names Kubernetes.
                At most 100 values.
            filter_: The cost filter, as its JSON document or as CQL text such as `costs.provider = 'aws' AND
                costs.region LIKE 'eu-%'`; the language is described in the documentation's guide Filter with
                CQL. Omitted means no filter.
            saved_filter_id: A saved filter of the workspace to read through, for a filter too long for an
                address. Refused beside `filter_` and without `workspace_id`. The token also needs
                `viewCostReports` on the workspace.
            include_credits: Whether credits count. Left out, it is the workspace's report default, and
                `false` when no workspace is named. The answer says what counted.
            include_refunds: Whether refunds and corrections count. Left out, it is the workspace's report
                default, and `false` when no workspace is named. The answer says what counted.
            include_tax: Whether tax counts. Left out, it is the workspace's report default, and `true` when
                no workspace is named. The answer says what counted.
            cost_basis: Which cost counts: `billed`, `effective`, `list` or `contracted`. List and contracted
                cost count the rows whose source states them. Left out, it is the workspace's report default,
                and effective cost when no workspace is named. The answer says what counted.
            measure: What each row's `quantity` holds beside its cost: `usage`, the consumed quantity, with
                each row keyed by its `unit`, so no row adds two units; `normalizedUsage`, AWS EC2 and RDS
                instance hours times their size's normalization factor, in `normalized units`, other rows left
                out; `count`, the distinct resources, or the distinct values of `count_of`. With `cost`, or
                when omitted, a row's `quantity` and `unit` are null. Usage reads the rows that carry a unit
                and count the rows that carry a resource; the cost columns are those rows' cost.
            count_of: What `measure=count` counts in each row, written as one `group_by` slot is:
                `countOf=subAccount` for accounts, `countOf=tag:team` for the values of a tag key,
                `countOf=virtualTag:<id>` for a virtual tag's; never `segment`. Omitted, or `resourceId`,
                counts resources. Only with `measure=count`.
            data_version: The `meta.dataVersion` of an earlier page of the same read. With it, a page is
                refused with 409 when a sync changed the data the read covers since that page, rather than
                read from the changed data, whose rows can repeat or skip ones already read; read the window
                again from page 1. With `includeEstimates=true` a UTC midnight since that page changes the
                version too, since the new day takes an estimate. The `links` of a request that sends it carry
                it. Omitted, each page is read from whatever is committed when it is requested.
            include_estimates: Adds the unbilled-day estimates of each source billed by the month beside the
                billed cost: its last billed month's cost per day, carried onto each later day up to yesterday
                until the next bill replaces them. They are read apart, as `totalEstimatedCost` and each row's
                `estimatedCost`, and every other figure stays billed. These are not the cost-of-change
                estimates of `/v1/cost-estimates`. Omitted or false, the response carries neither field. A row
                of estimates alone, a day such a source has no bill for yet, reads `cost`, `listCost` and
                `effectiveCost` 0 and its estimate in `estimatedCost`; a row with nothing estimated reads
                `estimatedCost` 0, as every row of a `measure=usage`, `measure=count` or `granularity=hour`
                read does, which carry no estimate.
            page: The page to return, counted from 1. Paging reaches 100,000 rows (page × limit); a page past
                that is refused, and a longer read splits its date window instead.
            limit: Rows per page, from 1 to 5,000. A value outside that range is refused.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
        """
        return Pages(
            self._client,
            self._client._paged(
                _QUERY,
                {
                    "dateRange": date_range,
                    "startDate": sent_day("start_date", start_date),
                    "endDate": sent_day("end_date", end_date),
                    "workspaceId": self._client._default_workspace(workspace_id),
                    "granularity": granularity,
                    "groupBy": group_by,
                    "connectionIds": connection_ids,
                    "filter": filter_,
                    "savedFilterId": saved_filter_id,
                    "includeCredits": include_credits,
                    "includeRefunds": include_refunds,
                    "includeTax": include_tax,
                    "costBasis": cost_basis,
                    "measure": measure,
                    "countOf": count_of,
                    "dataVersion": data_version,
                    "includeEstimates": include_estimates,
                    "page": page,
                    "limit": limit,
                },
                (),
                timeout,
            ),
        )


class AsyncCostsResource(AsyncResource):
    """The operations of ``client.costs``."""

    async def get_change(
        self,
        *,
        month: str,
        workspace_id: str | Unset = UNSET,
        group_by: CostChangeDimension | str | Unset = UNSET,
        limit: int | Unset = UNSET,
        cost_basis: CostBasis | str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> CostChange:
        """Get cost change.

        Explains one calendar month's cost against the same-length period before it, by service, resource,
        account or segment. For each billing currency it gives the totals, the largest changes with their type
        (`added`, `removed`, `increased` or `decreased`) and `otherChange`, all the rest added together. The
        changes add up to the total change. Each change also carries its split: more or less use, a different
        price per unit, a different mix and the part that could not be split, which add up to that change but
        for the rounding of each to eight decimal places. usageChange, rateChange and mixChange are null
        together where nothing could be split, such as cost whose source states no SKU or no quantity, and
        unsplitChange then holds the whole change. rateChange follows what was paid per unit, so discounts,
        commitments and free tiers move it as much as a list price does. Amounts are in their billing
        currency, on billed or effective cost, whichever `cost_basis` names or the workspace's reports default
        to, with tax and without credits and refunds. A month whose last days are still arriving, the running
        month always, is compared only through its last settled day, normally two days ago, against as many
        days before it; `end_date` says where. Part of change investigation: a plan without it is refused with
        403 plan_upgrade_required. Needs a token with `viewCosts` on the workspace.

        It sends `GET /v1/costs/change`.

        Args:
            month: The UTC calendar month to explain, as YYYY-MM. Any other form is refused with 400.
            workspace_id: The workspace whose cost is compared. Left out, it is the client's `workspace_id`.
            group_by: What the change is broken down by, as `GET /v1/costs` names a dimension: `serviceName`,
                `resourceName`, `subAccount` or `segment`.
            limit: How many of the largest changes to return. The rest are added together in `otherChange`.
                From 0 to 100.
            cost_basis: Which cost both periods add up: `billed`, or `effective`, which spreads a commitment's
                price over the usage it covers. Effective cost here is as the provider states it, before the
                organization's cost adjustments and without spreading commitment discounts. `list` and
                `contracted` are refused, since a change is not split on them. Left out, it is the workspace's
                report default, or effective cost where that default is one of those two.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _GET_CHANGE,
            query={
                "workspaceId": self._client._needed_workspace(workspace_id),
                "month": month,
                "groupBy": group_by,
                "limit": limit,
                "costBasis": cost_basis,
            },
            timeout=timeout,
            response_info=response_info,
        )

    async def get_change_tree(
        self,
        *,
        group_by: builtins.list[str],
        workspace_id: str | Unset = UNSET,
        cost_report_id: None | str | Unset = UNSET,
        date_range: DateRange | str | None | Unset = UNSET,
        start_date: datetime.date | None | Unset = UNSET,
        end_date: datetime.date | None | Unset = UNSET,
        comparison_mode: ComparisonMode | str | None | Unset = UNSET,
        comparison_start_date: datetime.date | None | Unset = UNSET,
        comparison_end_date: datetime.date | None | Unset = UNSET,
        filter_: None | str | Unset = UNSET,
        saved_filter_id: None | str | Unset = UNSET,
        limit: int | Unset = UNSET,
        min_amount: decimal.Decimal | str | Unset = UNSET,
        min_percent: float | Unset = UNSET,
        direction: ChangeDirection | str | Unset = UNSET,
        layout: ChangeLayout | str | Unset = UNSET,
        include_credits: bool | None | Unset = UNSET,
        include_refunds: bool | None | Unset = UNSET,
        include_tax: bool | None | Unset = UNSET,
        cost_basis: CostBasis | str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> CostChangeTree:
        """Get cost change tree.

        A report's change as risers and fallers over one to four grouping slots, any a report takes (tags,
        virtual tags and segments included): the window against its comparison window, through the settled day
        as the report's change compares them, so level one sums to the report's change. Per direction, the
        `limit` largest level-one nodes past both thresholds and the three largest children of each that moved
        the same way; or, as a table, the `limit` largest rows of the deepest level. Name a saved report with
        `cost_report_id`, or give a `date_range`, or `start_date` and `end_date`; with neither the window is
        the last 30 days. A saved report is read with its own settings. Without one, `cost_basis`,
        `include_credits`, `include_refunds` and `include_tax` take the workspace's report defaults where they
        are left out. The answer says what counted. Part of change investigation: a plan without it is refused
        with 403 plan_upgrade_required. Needs a token with `viewCosts` on the workspace for every read, and
        `viewCostReports` too for a saved report named by costReportId or a saved filter named by
        savedFilterId.

        It sends `GET /v1/costs/change-tree`.

        Args:
            group_by: The tree's levels, one to four grouping slots repeated in order. A slot is one of
                `provider`, `providerName`, `subAccount`, `serviceName`, `region`, `resourceName`,
                `chargeCategory`, `segment`, `cluster`, `namespace`, `billingAccount`, `serviceCategory`,
                `serviceSubcategory`, `usageUnit`, `chargeClass`, `tagged`, `resourceId`, `commitmentStatus`,
                `commitmentType`, `pricingCategory`, `sku`, `commitmentId`, `operation`, `chargeDescription`,
                `resourceType`, `productFamily`, `skuId`, `invoiceId`, `invoiceIssuer`, `billingPeriod`,
                `resourceGroup`, `availabilityZone`, `chargeFrequency`, `marketplace`, `regionCountry`,
                `workload`, `nodePool`, `machineType`, `machineFamily`, `purchaseOption`, `connection`, or
                `tag:<key>` for a tag key, `virtualTag:<id>` for a virtual tag's id and
                `lookupColumn:<lookupTableId>.<column>` for a column of a lookup table. Names match in any
                case.
            workspace_id: The workspace whose cost is compared. Left out, it is the client's `workspace_id`.
            cost_report_id: A saved report of the workspace, read with its own filter, window, comparison and
                money settings.
            date_range: The days read, by name, such as `lastMonth`, or `custom` for `start_date` and
                `end_date`. A named range ends on the day the workspace's time zone shows now, and the answer
                holds the dates it stands for. Without it and without dates, the read covers `last30Days`.
                Refused with `cost_report_id`, which reads the report as saved.
            start_date: The first day read. Both dates are sent together, alone or with `dateRange=custom`,
                and refused with any other `date_range`. Refused with `cost_report_id`, which reads the report
                as saved.
            end_date: The last day read, itself included, not before `start_date`. Both dates are sent
                together, alone or with `dateRange=custom`, and refused with any other `date_range`. Refused
                with `cost_report_id`, which reads the report as saved.
            comparison_mode: What the window is compared with: `previousPeriod`, the same number of days
                before it (the default), `samePeriodLastYear`, or `custom` for the days of
                `comparison_start_date` and `comparison_end_date`. A tree always compares, so `none` is
                refused.
            comparison_start_date: The first day of a custom comparison. Required with `custom`, refused with
                any other `comparison_mode`.
            comparison_end_date: The last day of a custom comparison, itself included. Required with `custom`,
                refused with any other `comparison_mode`.
            filter_: The cost filter, as its JSON document or as CQL text. Omitted means no filter.
            saved_filter_id: A saved filter of the workspace to read through, for a filter too long for an
                address. Refused beside `filter_`. The token also needs `viewCostReports` on the workspace.
                Refused with `cost_report_id`, which reads the report as saved.
            limit: Level-one nodes per direction, or rows per direction in the table layout. From 5 to 50.
            min_amount: The smallest absolute change a node shows, in the presented currency, 0 or more.
            min_percent: The smallest absolute change a node shows, in percent of its previous cost, 0 or
                more; a value new in the window passes it.
            direction: Which changes are listed: `both`, `increases` or `decreases`.
            layout: `tree`: nested levels; `table`: the deepest level's rows by their full path.
            include_credits: Whether credits count. Left out, it is the workspace's report default. The answer
                says what counted. Refused with `cost_report_id`, which reads the report as saved.
            include_refunds: Whether refunds and corrections count. Left out, it is the workspace's report
                default. The answer says what counted. Refused with `cost_report_id`, which reads the report
                as saved.
            include_tax: Whether tax counts. Left out, it is the workspace's report default. The answer says
                what counted. Refused with `cost_report_id`, which reads the report as saved.
            cost_basis: Which cost counts: `billed`, `effective`, `list` or `contracted`. List and contracted
                cost count the rows whose source states them. Left out, it is the workspace's report default.
                The answer says what counted. Refused with `cost_report_id`, which reads the report as saved.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _GET_CHANGE_TREE,
            query={
                "workspaceId": self._client._needed_workspace(workspace_id),
                "costReportId": cost_report_id,
                "dateRange": date_range,
                "startDate": sent_day("start_date", start_date),
                "endDate": sent_day("end_date", end_date),
                "comparisonMode": comparison_mode,
                "comparisonStartDate": sent_day(
                    "comparison_start_date", comparison_start_date
                ),
                "comparisonEndDate": sent_day(
                    "comparison_end_date", comparison_end_date
                ),
                "filter": filter_,
                "savedFilterId": saved_filter_id,
                "groupBy": group_by,
                "limit": limit,
                "minAmount": sent_decimal("min_amount", min_amount),
                "minPercent": min_percent,
                "direction": direction,
                "layout": layout,
                "includeCredits": include_credits,
                "includeRefunds": include_refunds,
                "includeTax": include_tax,
                "costBasis": cost_basis,
            },
            timeout=timeout,
            response_info=response_info,
        )

    async def get_forecast(
        self,
        *,
        workspace_id: str | Unset = UNSET,
        month_count: int | Unset = UNSET,
        include_accuracy: bool | Unset = UNSET,
        cost_basis: CostBasis | str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> CostForecast:
        """Get cost forecast.

        Returns the cost forecast of the current month and the months after it. Credits, refunds and tax count
        as the workspace's report defaults say, which the answer names. `lowerBound` and `upperBound` hold
        about four of five outcomes, measured on what earlier forecasts of the same cost missed. More than
        three months ahead they are a rough guide. Needs a token with `viewCosts` on the workspace.

        It sends `GET /v1/costs/forecast`.

        Args:
            workspace_id: The workspace whose cost is forecast. Left out, it is the client's `workspace_id`.
            month_count: How many months to answer, the current one first. From 1 to 12.
            include_accuracy: Also answer `accuracy`: how close the forecast of up to six past months came to
                what they cost.
            cost_basis: Which cost is forecast: `billed`, `effective`, `list` or `contracted`. List and
                contracted count the rows whose source states them, and `providers_without_cost_basis` names
                the rest. Left out, it is the workspace's report default. The answer says which was forecast.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _GET_FORECAST,
            query={
                "workspaceId": self._client._needed_workspace(workspace_id),
                "monthCount": month_count,
                "includeAccuracy": include_accuracy,
                "costBasis": cost_basis,
            },
            timeout=timeout,
            response_info=response_info,
        )

    async def get_summary(
        self,
        *,
        date_range: DateRange | str | None | Unset = UNSET,
        start_date: datetime.date | None | Unset = UNSET,
        end_date: datetime.date | None | Unset = UNSET,
        workspace_id: str | Unset = UNSET,
        connection_ids: builtins.list[str] | None | Unset = UNSET,
        filter_: None | str | Unset = UNSET,
        saved_filter_id: None | str | Unset = UNSET,
        include_credits: bool | None | Unset = UNSET,
        include_refunds: bool | None | Unset = UNSET,
        include_tax: bool | None | Unset = UNSET,
        cost_basis: CostBasis | str | None | Unset = UNSET,
        include_estimates: bool | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> CostSummary:
        """Get cost summary.

        Returns aggregated cost summary with comparisons. A service's `percent` is its share of the window's
        total cost; with conversion off over several currencies, of the total in its own currency. The window
        is `start_date` and `end_date`, or a `date_range` such as `lastMonth`, or the last 30 days when none
        is sent; `start_date`, `end_date`, `date_range` and `time_zone` answer it. A named range ends on the
        day the workspace's time zone shows now, UTC's when no workspace is named, so its last days can run
        past `settled_through_date`, whose cost is still arriving and can still change. A read that names a
        workspace, or is made with a workspace token, takes that workspace's report defaults for `cost_basis`,
        `include_credits`, `include_refunds` and `include_tax` where they are left out, so its total is the
        console's. The answer says what counted. Needs a token with `viewCosts`; a workspace token lists its
        own workspace only. It also needs `viewCostReports` to read cost through a saved filter.

        It sends `GET /v1/costs/summary`.

        Args:
            date_range: The days read, by name, such as `lastMonth`, or `custom` for `start_date` and
                `end_date`. A named range ends on the day the workspace's time zone shows now, or UTC's when
                no workspace is named, and the answer holds the dates it stands for. Without it and without
                dates, the read covers `last30Days`.
            start_date: The first day read. Both dates are sent together, alone or with `dateRange=custom`,
                and refused with any other `date_range`.
            end_date: The last day read, itself included, not before `start_date`. Both dates are sent
                together, alone or with `dateRange=custom`, and refused with any other `date_range`.
            workspace_id: The workspace whose currency settings present the totals. Without one, every total
                stays in its billing currency, and a window that mixes currencies returns no combined total
                and one per currency in `currencyConversion.totalsByCurrency`. Left out, it is the client's
                `workspace_id`.
            connection_ids: Only the cost of these connections, by ID, the parameter repeated for each.
                Omitted means every connection the token reads. A Kubernetes cluster's rows, whose nodes a
                cloud connection already bills, then count only when a filter names Kubernetes. At most 100
                values.
            filter_: The cost filter, as its JSON document or as CQL text such as `costs.provider = 'aws' AND
                costs.region LIKE 'eu-%'`; the language is described in the documentation's guide Filter with
                CQL. Omitted means no filter.
            saved_filter_id: A saved filter of the workspace to read through, for a filter too long for an
                address. Refused beside `filter_` and without `workspace_id`. The token also needs
                `viewCostReports` on the workspace.
            include_credits: Whether credits count. Left out, it is the workspace's report default, and
                `false` when no workspace is named. The answer says what counted.
            include_refunds: Whether refunds and corrections count. Left out, it is the workspace's report
                default, and `false` when no workspace is named. The answer says what counted.
            include_tax: Whether tax counts. Left out, it is the workspace's report default, and `true` when
                no workspace is named. The answer says what counted.
            cost_basis: Which cost counts: `billed`, `effective`, `list` or `contracted`. List and contracted
                cost count the rows whose source states them. Left out, it is the workspace's report default,
                and effective cost when no workspace is named. The answer says what counted.
            include_estimates: Adds `total_estimated_cost`, the unbilled-day estimates of each source billed
                by the month: its last billed month's cost per day, carried onto each later day up to
                yesterday until the next bill replaces them. Every other figure stays billed. These are not
                the cost-of-change estimates of `/v1/cost-estimates`. Omitted or false, the response does not
                carry the field.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _GET_SUMMARY,
            query={
                "dateRange": date_range,
                "startDate": sent_day("start_date", start_date),
                "endDate": sent_day("end_date", end_date),
                "workspaceId": self._client._default_workspace(workspace_id),
                "connectionIds": connection_ids,
                "filter": filter_,
                "savedFilterId": saved_filter_id,
                "includeCredits": include_credits,
                "includeRefunds": include_refunds,
                "includeTax": include_tax,
                "costBasis": cost_basis,
                "includeEstimates": include_estimates,
            },
            timeout=timeout,
            response_info=response_info,
        )

    def list_dimension_values(
        self,
        *,
        dimension: str,
        workspace_id: str | Unset = UNSET,
        date_range: DateRange | str | None | Unset = UNSET,
        start_date: datetime.date | None | Unset = UNSET,
        end_date: datetime.date | None | Unset = UNSET,
        filter_: None | str | Unset = UNSET,
        search: None | str | Unset = UNSET,
        saved_filter_id: None | str | Unset = UNSET,
        include_credits: bool | None | Unset = UNSET,
        include_refunds: bool | None | Unset = UNSET,
        include_tax: bool | None | Unset = UNSET,
        cost_basis: CostBasis | str | None | Unset = UNSET,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> AsyncPages[CostDimensionValue, CostDimensionValuePage]:
        """List cost dimension values.

        Lists the values of one dimension, such as the services or a tag key's values, ranked by what each
        cost over the window and filter, largest first, each with its cost in the workspace's currency and,
        for an account, its name. Without dates and without `date_range` the window is the workspace's last 30
        days. A read that names a workspace, or is made with a workspace token, takes that workspace's report
        defaults for `cost_basis`, `include_credits`, `include_refunds` and `include_tax` where they are left
        out, so its total is the console's. The answer says what counted. With conversion off over several
        currencies, no cost is added, so the values come by name with no cost and no currency. Needs a token
        with `viewCosts` on the workspace. It also needs `viewCostReports` to read cost through a saved
        filter.

        It sends `GET /v1/costs/dimension-values`.

        Args:
            dimension: The one slot whose values are listed, written as `groupBy` on `GET /v1/costs` writes
                it. A slot is one of `provider`, `providerName`, `subAccount`, `serviceName`, `region`,
                `resourceName`, `chargeCategory`, `segment`, `cluster`, `namespace`, `billingAccount`,
                `serviceCategory`, `serviceSubcategory`, `usageUnit`, `chargeClass`, `tagged`, `resourceId`,
                `commitmentStatus`, `commitmentType`, `pricingCategory`, `sku`, `commitmentId`, `operation`,
                `chargeDescription`, `resourceType`, `productFamily`, `skuId`, `invoiceId`, `invoiceIssuer`,
                `billingPeriod`, `resourceGroup`, `availabilityZone`, `chargeFrequency`, `marketplace`,
                `regionCountry`, `workload`, `nodePool`, `machineType`, `machineFamily`, `purchaseOption`,
                `connection`, or `tag:<key>` for a tag key, `virtualTag:<id>` for a virtual tag's id and
                `lookupColumn:<lookupTableId>.<column>` for a column of a lookup table. Names match in any
                case. `virtualTag` and `segment` have no value list.
            workspace_id: The workspace whose cost the values are read from. Left out, it is the client's
                `workspace_id`.
            date_range: The days read, by name, such as `lastMonth`, or `custom` for `start_date` and
                `end_date`. A named range ends on the day the workspace's time zone shows now, and the answer
                holds the dates it stands for. Without it and without dates, the read covers `last30Days`.
            start_date: The first day read. Both dates are sent together, alone or with `dateRange=custom`,
                and refused with any other `date_range`.
            end_date: The last day read, itself included, not before `start_date`. Both dates are sent
                together, alone or with `dateRange=custom`, and refused with any other `date_range`.
            filter_: The cost filter, as its JSON document or as CQL text such as `costs.provider = 'aws' AND
                costs.region LIKE 'eu-%'`; the language is described in the documentation's guide Filter with
                CQL. Omitted means no filter.
            search: Only values holding this text, in any case. An account's name on the bill may hold it
                instead, and for `connection` only the connection's name is searched, not its ID. At most 200
                characters.
            saved_filter_id: A saved filter of the workspace to read through, for a filter too long for an
                address. Refused beside `filter_`. The token also needs `viewCostReports` on the workspace.
            include_credits: Whether credits count. Left out, it is the workspace's report default. The answer
                says what counted.
            include_refunds: Whether refunds and corrections count. Left out, it is the workspace's report
                default. The answer says what counted.
            include_tax: Whether tax counts. Left out, it is the workspace's report default. The answer says
                what counted.
            cost_basis: Which cost counts: `billed`, `effective`, `list` or `contracted`. List and contracted
                cost count the rows whose source states them. Left out, it is the workspace's report default.
                The answer says what counted.
            page: The page to return, counted from 1. A page below 1 is refused; one past the last returns no
                items.
            limit: Items per page, from 1 to 100. A value outside that range is refused.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
        """
        return AsyncPages(
            self._client,
            self._client._paged(
                _LIST_DIMENSION_VALUES,
                {
                    "workspaceId": self._client._needed_workspace(workspace_id),
                    "dimension": dimension,
                    "dateRange": date_range,
                    "startDate": sent_day("start_date", start_date),
                    "endDate": sent_day("end_date", end_date),
                    "filter": filter_,
                    "search": search,
                    "savedFilterId": saved_filter_id,
                    "includeCredits": include_credits,
                    "includeRefunds": include_refunds,
                    "includeTax": include_tax,
                    "costBasis": cost_basis,
                    "page": page,
                    "limit": limit,
                },
                (),
                timeout,
            ),
        )

    def query(
        self,
        *,
        date_range: DateRange | str | None | Unset = UNSET,
        start_date: datetime.date | None | Unset = UNSET,
        end_date: datetime.date | None | Unset = UNSET,
        workspace_id: str | Unset = UNSET,
        granularity: Granularity | str | Unset = UNSET,
        group_by: builtins.list[str] | None | Unset = UNSET,
        connection_ids: builtins.list[str] | None | Unset = UNSET,
        filter_: None | str | Unset = UNSET,
        saved_filter_id: None | str | Unset = UNSET,
        include_credits: bool | None | Unset = UNSET,
        include_refunds: bool | None | Unset = UNSET,
        include_tax: bool | None | Unset = UNSET,
        cost_basis: CostBasis | str | None | Unset = UNSET,
        measure: CostMeasure | str | None | Unset = UNSET,
        count_of: None | str | Unset = UNSET,
        data_version: None | str | Unset = UNSET,
        include_estimates: bool | Unset = UNSET,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> AsyncPages[CostDataPoint, CostData]:
        """Get cost data.

        Returns cost data grouped by up to four ordered dimensions, filtered by the supplied cost filter. The
        latest date comes first, and the rows of one date are by their grouping values. A page holds up to
        5,000 rows, and paging reaches 100,000 rows (page × limit): a larger read splits its date window into
        shorter ranges. Each row's `dimensions` object holds one value per `group_by` slot, keyed by the slot
        as `group_by` writes it: `serviceName`, or with a colon and the key for a tag or virtual tag
        (`tag:team`, `virtualTag:vtag_...`). An ungrouped read has an empty `dimensions`. The window is
        `start_date` and `end_date`, or a `date_range` such as `lastMonth`, or the last 30 days when none is
        sent; `meta.startDate`, `meta.endDate`, `meta.dateRange` and `meta.timeZone` answer it. A named range
        ends on the day the workspace's time zone shows now, UTC's when no workspace is named, so its last
        days can run past `meta.settledThroughDate`, whose cost is still arriving and can still change. A read
        that names a workspace, or is made with a workspace token, takes that workspace's report defaults for
        `cost_basis`, `include_credits`, `include_refunds` and `include_tax` where they are left out, so its
        total is the console's. The answer says what counted. A named range's `links` send the dates it
        resolved to in place of `date_range`, so every page reads the first page's window. Needs a token with
        `viewCosts`; a workspace token lists its own workspace only. It also needs `viewCostReports` to read
        cost through a saved filter.

        It sends `GET /v1/costs`.

        Args:
            date_range: The days read, by name, such as `lastMonth`, or `custom` for `start_date` and
                `end_date`. A named range ends on the day the workspace's time zone shows now, or UTC's when
                no workspace is named, and the answer holds the dates it stands for. Without it and without
                dates, the read covers `last30Days`.
            start_date: The first day read. Both dates are sent together, alone or with `dateRange=custom`,
                and refused with any other `date_range`.
            end_date: The last day read, itself included, not before `start_date`. Both dates are sent
                together, alone or with `dateRange=custom`, and refused with any other `date_range`.
            workspace_id: The workspace whose currency settings present the figures. Without one, every figure
                stays in its billing currency, and a window that mixes currencies returns totals per currency
                and no combined total. Left out, it is the client's `workspace_id`.
            granularity: The bin each row covers; `cumulative` is daily points that each carry the window's
                running total. `hour` reads UTC hours, each row carrying its `hour`, from the connections with
                hourly cost on, over at most 31 days within the last 62; the connections without hours are
                named in `meta.connectionsWithoutHours`. Left out, it is `day`.
            group_by: Up to four grouping slots, repeated in order: `groupBy=serviceName&groupBy=tag:team`. A
                slot is one of `provider`, `providerName`, `subAccount`, `serviceName`, `region`,
                `resourceName`, `chargeCategory`, `segment`, `cluster`, `namespace`, `billingAccount`,
                `serviceCategory`, `serviceSubcategory`, `usageUnit`, `chargeClass`, `tagged`, `resourceId`,
                `commitmentStatus`, `commitmentType`, `pricingCategory`, `sku`, `commitmentId`, `operation`,
                `chargeDescription`, `resourceType`, `productFamily`, `skuId`, `invoiceId`, `invoiceIssuer`,
                `billingPeriod`, `resourceGroup`, `availabilityZone`, `chargeFrequency`, `marketplace`,
                `regionCountry`, `workload`, `nodePool`, `machineType`, `machineFamily`, `purchaseOption`,
                `connection`, or `tag:<key>` for a tag key, `virtualTag:<id>` for a virtual tag's id and
                `lookupColumn:<lookupTableId>.<column>` for a column of a lookup table. Names match in any
                case. A `segment`, `virtualTag` or `lookupColumn` slot needs `workspace_id`. A `segment` slot
                never splits shared cost: it stays under `Unallocated`, and a cost report's data divides it.
                The operation's description says how each row's `dimensions` is keyed.
            connection_ids: Only the cost of these connections, by ID, the parameter repeated for each.
                Omitted means every connection the token reads. A Kubernetes cluster's rows, whose nodes a
                cloud connection already bills, then count only when a filter or a grouping names Kubernetes.
                At most 100 values.
            filter_: The cost filter, as its JSON document or as CQL text such as `costs.provider = 'aws' AND
                costs.region LIKE 'eu-%'`; the language is described in the documentation's guide Filter with
                CQL. Omitted means no filter.
            saved_filter_id: A saved filter of the workspace to read through, for a filter too long for an
                address. Refused beside `filter_` and without `workspace_id`. The token also needs
                `viewCostReports` on the workspace.
            include_credits: Whether credits count. Left out, it is the workspace's report default, and
                `false` when no workspace is named. The answer says what counted.
            include_refunds: Whether refunds and corrections count. Left out, it is the workspace's report
                default, and `false` when no workspace is named. The answer says what counted.
            include_tax: Whether tax counts. Left out, it is the workspace's report default, and `true` when
                no workspace is named. The answer says what counted.
            cost_basis: Which cost counts: `billed`, `effective`, `list` or `contracted`. List and contracted
                cost count the rows whose source states them. Left out, it is the workspace's report default,
                and effective cost when no workspace is named. The answer says what counted.
            measure: What each row's `quantity` holds beside its cost: `usage`, the consumed quantity, with
                each row keyed by its `unit`, so no row adds two units; `normalizedUsage`, AWS EC2 and RDS
                instance hours times their size's normalization factor, in `normalized units`, other rows left
                out; `count`, the distinct resources, or the distinct values of `count_of`. With `cost`, or
                when omitted, a row's `quantity` and `unit` are null. Usage reads the rows that carry a unit
                and count the rows that carry a resource; the cost columns are those rows' cost.
            count_of: What `measure=count` counts in each row, written as one `group_by` slot is:
                `countOf=subAccount` for accounts, `countOf=tag:team` for the values of a tag key,
                `countOf=virtualTag:<id>` for a virtual tag's; never `segment`. Omitted, or `resourceId`,
                counts resources. Only with `measure=count`.
            data_version: The `meta.dataVersion` of an earlier page of the same read. With it, a page is
                refused with 409 when a sync changed the data the read covers since that page, rather than
                read from the changed data, whose rows can repeat or skip ones already read; read the window
                again from page 1. With `includeEstimates=true` a UTC midnight since that page changes the
                version too, since the new day takes an estimate. The `links` of a request that sends it carry
                it. Omitted, each page is read from whatever is committed when it is requested.
            include_estimates: Adds the unbilled-day estimates of each source billed by the month beside the
                billed cost: its last billed month's cost per day, carried onto each later day up to yesterday
                until the next bill replaces them. They are read apart, as `totalEstimatedCost` and each row's
                `estimatedCost`, and every other figure stays billed. These are not the cost-of-change
                estimates of `/v1/cost-estimates`. Omitted or false, the response carries neither field. A row
                of estimates alone, a day such a source has no bill for yet, reads `cost`, `listCost` and
                `effectiveCost` 0 and its estimate in `estimatedCost`; a row with nothing estimated reads
                `estimatedCost` 0, as every row of a `measure=usage`, `measure=count` or `granularity=hour`
                read does, which carry no estimate.
            page: The page to return, counted from 1. Paging reaches 100,000 rows (page × limit); a page past
                that is refused, and a longer read splits its date window instead.
            limit: Rows per page, from 1 to 5,000. A value outside that range is refused.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
        """
        return AsyncPages(
            self._client,
            self._client._paged(
                _QUERY,
                {
                    "dateRange": date_range,
                    "startDate": sent_day("start_date", start_date),
                    "endDate": sent_day("end_date", end_date),
                    "workspaceId": self._client._default_workspace(workspace_id),
                    "granularity": granularity,
                    "groupBy": group_by,
                    "connectionIds": connection_ids,
                    "filter": filter_,
                    "savedFilterId": saved_filter_id,
                    "includeCredits": include_credits,
                    "includeRefunds": include_refunds,
                    "includeTax": include_tax,
                    "costBasis": cost_basis,
                    "measure": measure,
                    "countOf": count_of,
                    "dataVersion": data_version,
                    "includeEstimates": include_estimates,
                    "page": page,
                    "limit": limit,
                },
                (),
                timeout,
            ),
        )
