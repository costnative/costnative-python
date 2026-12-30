from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object
from ..models.chart_palette import ChartPalette
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.widget_changes_options_request import WidgetChangesOptionsRequest
    from ..models.widget_chart_options_request import WidgetChartOptionsRequest
    from ..models.widget_kpi_options_request import WidgetKpiOptionsRequest
    from ..models.widget_range_request import WidgetRangeRequest
    from ..models.widget_table_options_request import WidgetTableOptionsRequest


T = TypeVar("T", bound="WidgetOptionsRequest")


@_attrs_define
class WidgetOptionsRequest:
    """
    Attributes:
        palette (ChartPalette | str | None | Unset): The colors the chart draws in: `default`, `muted`, `vivid` or
            `monochrome`.
        table (None | Unset | WidgetTableOptionsRequest): How the table is laid out.
        range_ (None | Unset | WidgetRangeRequest): The window, bin and comparison the widget reads in place of the
            dashboard's.
        use_dashboard_grouping (bool | None | Unset): Whether the widget is split by the dashboard's `groupBy` in place
            of its report's, where the dashboard has one.
        chart (None | Unset | WidgetChartOptionsRequest): How the chart is drawn.
        kpi (None | Unset | WidgetKpiOptionsRequest): What the widget shows when drawn as `kpi`.
        changes (None | Unset | WidgetChangesOptionsRequest): What the widget shows when drawn as `changes`.
    """

    palette: ChartPalette | str | None | Unset = UNSET
    table: None | Unset | WidgetTableOptionsRequest = UNSET
    range_: None | Unset | WidgetRangeRequest = UNSET
    use_dashboard_grouping: bool | None | Unset = UNSET
    chart: None | Unset | WidgetChartOptionsRequest = UNSET
    kpi: None | Unset | WidgetKpiOptionsRequest = UNSET
    changes: None | Unset | WidgetChangesOptionsRequest = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.widget_changes_options_request import WidgetChangesOptionsRequest
        from ..models.widget_chart_options_request import WidgetChartOptionsRequest
        from ..models.widget_kpi_options_request import WidgetKpiOptionsRequest
        from ..models.widget_range_request import WidgetRangeRequest
        from ..models.widget_table_options_request import WidgetTableOptionsRequest

        palette: None | str | Unset
        if isinstance(self.palette, Unset):
            palette = UNSET
        else:
            palette = self.palette

        table: dict[str, Any] | None | Unset
        if isinstance(self.table, Unset):
            table = UNSET
        elif isinstance(self.table, (WidgetTableOptionsRequest, Mapping)):
            table = sent_object("table", self.table)

        else:
            table = self.table

        range_: dict[str, Any] | None | Unset
        if isinstance(self.range_, Unset):
            range_ = UNSET
        elif isinstance(self.range_, (WidgetRangeRequest, Mapping)):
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
        elif isinstance(self.chart, (WidgetChartOptionsRequest, Mapping)):
            chart = sent_object("chart", self.chart)

        else:
            chart = self.chart

        kpi: dict[str, Any] | None | Unset
        if isinstance(self.kpi, Unset):
            kpi = UNSET
        elif isinstance(self.kpi, (WidgetKpiOptionsRequest, Mapping)):
            kpi = sent_object("kpi", self.kpi)

        else:
            kpi = self.kpi

        changes: dict[str, Any] | None | Unset
        if isinstance(self.changes, Unset):
            changes = UNSET
        elif isinstance(self.changes, (WidgetChangesOptionsRequest, Mapping)):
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
        from ..models.widget_changes_options_request import WidgetChangesOptionsRequest
        from ..models.widget_chart_options_request import WidgetChartOptionsRequest
        from ..models.widget_kpi_options_request import WidgetKpiOptionsRequest
        from ..models.widget_range_request import WidgetRangeRequest
        from ..models.widget_table_options_request import WidgetTableOptionsRequest

        d = dict(src_dict)

        def _parse_palette(data: object) -> ChartPalette | str | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(ChartPalette | str | None | Unset, data)

        palette = _parse_palette(d.pop("palette", UNSET))

        def _parse_table(data: object) -> None | Unset | WidgetTableOptionsRequest:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                table_type_0 = WidgetTableOptionsRequest.from_dict(data)

                return table_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | WidgetTableOptionsRequest, data)

        table = _parse_table(d.pop("table", UNSET))

        def _parse_range_(data: object) -> None | Unset | WidgetRangeRequest:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                range_type_0 = WidgetRangeRequest.from_dict(data)

                return range_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | WidgetRangeRequest, data)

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

        def _parse_chart(data: object) -> None | Unset | WidgetChartOptionsRequest:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                chart_type_0 = WidgetChartOptionsRequest.from_dict(data)

                return chart_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | WidgetChartOptionsRequest, data)

        chart = _parse_chart(d.pop("chart", UNSET))

        def _parse_kpi(data: object) -> None | Unset | WidgetKpiOptionsRequest:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                kpi_type_0 = WidgetKpiOptionsRequest.from_dict(data)

                return kpi_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | WidgetKpiOptionsRequest, data)

        kpi = _parse_kpi(d.pop("kpi", UNSET))

        def _parse_changes(data: object) -> None | Unset | WidgetChangesOptionsRequest:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                changes_type_0 = WidgetChangesOptionsRequest.from_dict(data)

                return changes_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | WidgetChangesOptionsRequest, data)

        changes = _parse_changes(d.pop("changes", UNSET))

        widget_options_request = cls(
            palette=palette,
            table=table,
            range_=range_,
            use_dashboard_grouping=use_dashboard_grouping,
            chart=chart,
            kpi=kpi,
            changes=changes,
        )

        return widget_options_request
