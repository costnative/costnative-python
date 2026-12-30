from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object
from ..models.chart_palette import ChartPalette
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.update_widget_changes_options_request import (
        UpdateWidgetChangesOptionsRequest,
    )
    from ..models.update_widget_chart_options_request import (
        UpdateWidgetChartOptionsRequest,
    )
    from ..models.update_widget_kpi_options_request import UpdateWidgetKpiOptionsRequest
    from ..models.update_widget_range_request import UpdateWidgetRangeRequest
    from ..models.update_widget_table_options_request import (
        UpdateWidgetTableOptionsRequest,
    )


T = TypeVar("T", bound="UpdateWidgetOptionsRequest")


@_attrs_define
class UpdateWidgetOptionsRequest:
    """
    Attributes:
        palette (ChartPalette | str | None | Unset): The colors the chart draws in: `default`, `muted`, `vivid` or
            `monochrome`. Null removes it. Left out, it stays as it is.
        table (None | Unset | UpdateWidgetTableOptionsRequest): How the table is laid out. A field left out stays as it
            is. Null removes it.
        range_ (None | Unset | UpdateWidgetRangeRequest): The window, bin and comparison the widget reads in place of
            the dashboard's. A field left out stays as it is. Null removes it, and the widget follows the dashboard again.
        use_dashboard_grouping (bool | None | Unset): Whether the widget is split by the dashboard's `groupBy` in place
            of its report's, where the dashboard has one. Null removes it. Left out, it stays as it is.
        chart (None | Unset | UpdateWidgetChartOptionsRequest): How the chart is drawn. A field left out stays as it is.
            Null removes it.
        kpi (None | Unset | UpdateWidgetKpiOptionsRequest): What the widget shows when drawn as `kpi`. A field left out
            stays as it is. Null removes it.
        changes (None | Unset | UpdateWidgetChangesOptionsRequest): What the widget shows when drawn as `changes`. A
            field left out stays as it is. Null removes it.
    """

    palette: ChartPalette | str | None | Unset = UNSET
    table: None | Unset | UpdateWidgetTableOptionsRequest = UNSET
    range_: None | Unset | UpdateWidgetRangeRequest = UNSET
    use_dashboard_grouping: bool | None | Unset = UNSET
    chart: None | Unset | UpdateWidgetChartOptionsRequest = UNSET
    kpi: None | Unset | UpdateWidgetKpiOptionsRequest = UNSET
    changes: None | Unset | UpdateWidgetChangesOptionsRequest = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.update_widget_changes_options_request import (
            UpdateWidgetChangesOptionsRequest,
        )
        from ..models.update_widget_chart_options_request import (
            UpdateWidgetChartOptionsRequest,
        )
        from ..models.update_widget_kpi_options_request import (
            UpdateWidgetKpiOptionsRequest,
        )
        from ..models.update_widget_range_request import UpdateWidgetRangeRequest
        from ..models.update_widget_table_options_request import (
            UpdateWidgetTableOptionsRequest,
        )

        palette: None | str | Unset
        if isinstance(self.palette, Unset):
            palette = UNSET
        else:
            palette = self.palette

        table: dict[str, Any] | None | Unset
        if isinstance(self.table, Unset):
            table = UNSET
        elif isinstance(self.table, (UpdateWidgetTableOptionsRequest, Mapping)):
            table = sent_object("table", self.table)

        else:
            table = self.table

        range_: dict[str, Any] | None | Unset
        if isinstance(self.range_, Unset):
            range_ = UNSET
        elif isinstance(self.range_, (UpdateWidgetRangeRequest, Mapping)):
            range_ = sent_object("range_", self.range_)

        else:
            range_ = self.range_

        use_dashboard_grouping: bool | None | Unset
        if isinstance(self.use_dashboard_grouping, Unset):
            use_dashboard_grouping = UNSET
        else:
            use_dashboard_grouping = self.use_dashboard_grouping

        chart: dict[str, Any] | None | Unset
        if isinstance(self.chart, Unset):
            chart = UNSET
        elif isinstance(self.chart, (UpdateWidgetChartOptionsRequest, Mapping)):
            chart = sent_object("chart", self.chart)

        else:
            chart = self.chart

        kpi: dict[str, Any] | None | Unset
        if isinstance(self.kpi, Unset):
            kpi = UNSET
        elif isinstance(self.kpi, (UpdateWidgetKpiOptionsRequest, Mapping)):
            kpi = sent_object("kpi", self.kpi)

        else:
            kpi = self.kpi

        changes: dict[str, Any] | None | Unset
        if isinstance(self.changes, Unset):
            changes = UNSET
        elif isinstance(self.changes, (UpdateWidgetChangesOptionsRequest, Mapping)):
            changes = sent_object("changes", self.changes)

        else:
            changes = self.changes

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if palette is not UNSET:
            field_dict["palette"] = palette
        if table is not UNSET:
            field_dict["table"] = table
        if range_ is not UNSET:
            field_dict["range"] = range_
        if use_dashboard_grouping is not UNSET:
            field_dict["useDashboardGrouping"] = use_dashboard_grouping
        if chart is not UNSET:
            field_dict["chart"] = chart
        if kpi is not UNSET:
            field_dict["kpi"] = kpi
        if changes is not UNSET:
            field_dict["changes"] = changes

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.update_widget_changes_options_request import (
            UpdateWidgetChangesOptionsRequest,
        )
        from ..models.update_widget_chart_options_request import (
            UpdateWidgetChartOptionsRequest,
        )
        from ..models.update_widget_kpi_options_request import (
            UpdateWidgetKpiOptionsRequest,
        )
        from ..models.update_widget_range_request import UpdateWidgetRangeRequest
        from ..models.update_widget_table_options_request import (
            UpdateWidgetTableOptionsRequest,
        )

        d = dict(src_dict)

        def _parse_palette(data: object) -> ChartPalette | str | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(ChartPalette | str | None | Unset, data)

        palette = _parse_palette(d.pop("palette", UNSET))

        def _parse_table(
            data: object,
        ) -> None | Unset | UpdateWidgetTableOptionsRequest:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                table_type_0 = UpdateWidgetTableOptionsRequest.from_dict(data)

                return table_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UpdateWidgetTableOptionsRequest, data)

        table = _parse_table(d.pop("table", UNSET))

        def _parse_range_(data: object) -> None | Unset | UpdateWidgetRangeRequest:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                range_type_0 = UpdateWidgetRangeRequest.from_dict(data)

                return range_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UpdateWidgetRangeRequest, data)

        range_ = _parse_range_(d.pop("range", UNSET))

        def _parse_use_dashboard_grouping(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        use_dashboard_grouping = _parse_use_dashboard_grouping(
            d.pop("useDashboardGrouping", UNSET)
        )

        def _parse_chart(
            data: object,
        ) -> None | Unset | UpdateWidgetChartOptionsRequest:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                chart_type_0 = UpdateWidgetChartOptionsRequest.from_dict(data)

                return chart_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UpdateWidgetChartOptionsRequest, data)

        chart = _parse_chart(d.pop("chart", UNSET))

        def _parse_kpi(data: object) -> None | Unset | UpdateWidgetKpiOptionsRequest:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                kpi_type_0 = UpdateWidgetKpiOptionsRequest.from_dict(data)

                return kpi_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UpdateWidgetKpiOptionsRequest, data)

        kpi = _parse_kpi(d.pop("kpi", UNSET))

        def _parse_changes(
            data: object,
        ) -> None | Unset | UpdateWidgetChangesOptionsRequest:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                changes_type_0 = UpdateWidgetChangesOptionsRequest.from_dict(data)

                return changes_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UpdateWidgetChangesOptionsRequest, data)

        changes = _parse_changes(d.pop("changes", UNSET))

        update_widget_options_request = cls(
            palette=palette,
            table=table,
            range_=range_,
            use_dashboard_grouping=use_dashboard_grouping,
            chart=chart,
            kpi=kpi,
            changes=changes,
        )

        return update_widget_options_request
