from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object

if TYPE_CHECKING:
    from ..models.ai_usage_metric_query import AiUsageMetricQuery
    from ..models.amplitude_metric_query import AmplitudeMetricQuery
    from ..models.aws_metric_query import AwsMetricQuery
    from ..models.big_query_table_metric_query import BigQueryTableMetricQuery
    from ..models.click_house_cloud_metric_query import ClickHouseCloudMetricQuery
    from ..models.cursor_metric_query import CursorMetricQuery
    from ..models.datadog_metric_query import DatadogMetricQuery
    from ..models.gcp_metric_query import GcpMetricQuery
    from ..models.git_hub_metric_query import GitHubMetricQuery
    from ..models.google_sheets_metric_query import GoogleSheetsMetricQuery
    from ..models.langfuse_metric_query import LangfuseMetricQuery
    from ..models.lite_llm_metric_query import LiteLlmMetricQuery
    from ..models.metronome_metric_query import MetronomeMetricQuery
    from ..models.parquet_files_metric_query import ParquetFilesMetricQuery
    from ..models.snowflake_metric_query import SnowflakeMetricQuery
    from ..models.tsuga_metric_query import TsugaMetricQuery


T = TypeVar("T", bound="BusinessMetricSourceQuery")


@_attrs_define
class BusinessMetricSourceQuery:
    """
    Attributes:
        amplitude (AmplitudeMetricQuery | None): An Amplitude query: the users of a project, or one event.
        aws (AwsMetricQuery | None): An Amazon CloudWatch query: one metric's daily statistic, or an aggregate of many
            with Metrics Insights.
        big_query_table (BigQueryTableMetricQuery | None): The columns of a BigQuery table.
        click_house_cloud (ClickHouseCloudMetricQuery | None): A ClickHouse Cloud query endpoint.
        cursor (CursorMetricQuery | None): A usage metric Cursor reports.
        datadog (DatadogMetricQuery | None): A Datadog query: one metric, or the pipelines of CI Visibility.
        git_hub (GitHubMetricQuery | None): A usage metric GitHub reports.
        gcp (GcpMetricQuery | None): A Google Cloud Monitoring query: a time series by its filter, or PromQL.
        google_sheets (GoogleSheetsMetricQuery | None): The columns of a sheet.
        langfuse (LangfuseMetricQuery | None): The tokens or the cost Langfuse recorded, by feature.
        lite_llm (LiteLlmMetricQuery | None): A usage metric a LiteLLM proxy reports.
        metronome (MetronomeMetricQuery | None): What Metronome invoiced, or the usage it metered.
        parquet_files (None | ParquetFilesMetricQuery): The columns of Parquet files.
        snowflake (None | SnowflakeMetricQuery): The columns of a Snowflake table.
        tsuga (None | TsugaMetricQuery): A Tsuga query over metrics, logs or traces.
        ai_usage (AiUsageMetricQuery | None): The AI usage the workspace's own tools report.
    """

    amplitude: AmplitudeMetricQuery | None
    aws: AwsMetricQuery | None
    big_query_table: BigQueryTableMetricQuery | None
    click_house_cloud: ClickHouseCloudMetricQuery | None
    cursor: CursorMetricQuery | None
    datadog: DatadogMetricQuery | None
    git_hub: GitHubMetricQuery | None
    gcp: GcpMetricQuery | None
    google_sheets: GoogleSheetsMetricQuery | None
    langfuse: LangfuseMetricQuery | None
    lite_llm: LiteLlmMetricQuery | None
    metronome: MetronomeMetricQuery | None
    parquet_files: None | ParquetFilesMetricQuery
    snowflake: None | SnowflakeMetricQuery
    tsuga: None | TsugaMetricQuery
    ai_usage: AiUsageMetricQuery | None

    def to_dict(self) -> dict[str, Any]:
        from ..models.ai_usage_metric_query import AiUsageMetricQuery
        from ..models.amplitude_metric_query import AmplitudeMetricQuery
        from ..models.aws_metric_query import AwsMetricQuery
        from ..models.big_query_table_metric_query import BigQueryTableMetricQuery
        from ..models.click_house_cloud_metric_query import ClickHouseCloudMetricQuery
        from ..models.cursor_metric_query import CursorMetricQuery
        from ..models.datadog_metric_query import DatadogMetricQuery
        from ..models.gcp_metric_query import GcpMetricQuery
        from ..models.git_hub_metric_query import GitHubMetricQuery
        from ..models.google_sheets_metric_query import GoogleSheetsMetricQuery
        from ..models.langfuse_metric_query import LangfuseMetricQuery
        from ..models.lite_llm_metric_query import LiteLlmMetricQuery
        from ..models.metronome_metric_query import MetronomeMetricQuery
        from ..models.parquet_files_metric_query import ParquetFilesMetricQuery
        from ..models.snowflake_metric_query import SnowflakeMetricQuery
        from ..models.tsuga_metric_query import TsugaMetricQuery

        amplitude: dict[str, Any] | None
        if isinstance(self.amplitude, (AmplitudeMetricQuery, Mapping)):
            amplitude = sent_object("amplitude", self.amplitude)

        else:
            amplitude = self.amplitude

        aws: dict[str, Any] | None
        if isinstance(self.aws, (AwsMetricQuery, Mapping)):
            aws = sent_object("aws", self.aws)

        else:
            aws = self.aws

        big_query_table: dict[str, Any] | None
        if isinstance(self.big_query_table, (BigQueryTableMetricQuery, Mapping)):
            big_query_table = sent_object("big_query_table", self.big_query_table)

        else:
            big_query_table = self.big_query_table

        click_house_cloud: dict[str, Any] | None
        if isinstance(self.click_house_cloud, (ClickHouseCloudMetricQuery, Mapping)):
            click_house_cloud = sent_object("click_house_cloud", self.click_house_cloud)

        else:
            click_house_cloud = self.click_house_cloud

        cursor: dict[str, Any] | None
        if isinstance(self.cursor, (CursorMetricQuery, Mapping)):
            cursor = sent_object("cursor", self.cursor)

        else:
            cursor = self.cursor

        datadog: dict[str, Any] | None
        if isinstance(self.datadog, (DatadogMetricQuery, Mapping)):
            datadog = sent_object("datadog", self.datadog)

        else:
            datadog = self.datadog

        git_hub: dict[str, Any] | None
        if isinstance(self.git_hub, (GitHubMetricQuery, Mapping)):
            git_hub = sent_object("git_hub", self.git_hub)

        else:
            git_hub = self.git_hub

        gcp: dict[str, Any] | None
        if isinstance(self.gcp, (GcpMetricQuery, Mapping)):
            gcp = sent_object("gcp", self.gcp)

        else:
            gcp = self.gcp

        google_sheets: dict[str, Any] | None
        if isinstance(self.google_sheets, (GoogleSheetsMetricQuery, Mapping)):
            google_sheets = sent_object("google_sheets", self.google_sheets)

        else:
            google_sheets = self.google_sheets

        langfuse: dict[str, Any] | None
        if isinstance(self.langfuse, (LangfuseMetricQuery, Mapping)):
            langfuse = sent_object("langfuse", self.langfuse)

        else:
            langfuse = self.langfuse

        lite_llm: dict[str, Any] | None
        if isinstance(self.lite_llm, (LiteLlmMetricQuery, Mapping)):
            lite_llm = sent_object("lite_llm", self.lite_llm)

        else:
            lite_llm = self.lite_llm

        metronome: dict[str, Any] | None
        if isinstance(self.metronome, (MetronomeMetricQuery, Mapping)):
            metronome = sent_object("metronome", self.metronome)

        else:
            metronome = self.metronome

        parquet_files: dict[str, Any] | None
        if isinstance(self.parquet_files, (ParquetFilesMetricQuery, Mapping)):
            parquet_files = sent_object("parquet_files", self.parquet_files)

        else:
            parquet_files = self.parquet_files

        snowflake: dict[str, Any] | None
        if isinstance(self.snowflake, (SnowflakeMetricQuery, Mapping)):
            snowflake = sent_object("snowflake", self.snowflake)

        else:
            snowflake = self.snowflake

        tsuga: dict[str, Any] | None
        if isinstance(self.tsuga, (TsugaMetricQuery, Mapping)):
            tsuga = sent_object("tsuga", self.tsuga)

        else:
            tsuga = self.tsuga

        ai_usage: dict[str, Any] | None
        if isinstance(self.ai_usage, (AiUsageMetricQuery, Mapping)):
            ai_usage = sent_object("ai_usage", self.ai_usage)

        else:
            ai_usage = self.ai_usage

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "amplitude": amplitude,
                "aws": aws,
                "bigQueryTable": big_query_table,
                "clickHouseCloud": click_house_cloud,
                "cursor": cursor,
                "datadog": datadog,
                "gitHub": git_hub,
                "gcp": gcp,
                "googleSheets": google_sheets,
                "langfuse": langfuse,
                "liteLlm": lite_llm,
                "metronome": metronome,
                "parquetFiles": parquet_files,
                "snowflake": snowflake,
                "tsuga": tsuga,
                "aiUsage": ai_usage,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.ai_usage_metric_query import AiUsageMetricQuery
        from ..models.amplitude_metric_query import AmplitudeMetricQuery
        from ..models.aws_metric_query import AwsMetricQuery
        from ..models.big_query_table_metric_query import BigQueryTableMetricQuery
        from ..models.click_house_cloud_metric_query import ClickHouseCloudMetricQuery
        from ..models.cursor_metric_query import CursorMetricQuery
        from ..models.datadog_metric_query import DatadogMetricQuery
        from ..models.gcp_metric_query import GcpMetricQuery
        from ..models.git_hub_metric_query import GitHubMetricQuery
        from ..models.google_sheets_metric_query import GoogleSheetsMetricQuery
        from ..models.langfuse_metric_query import LangfuseMetricQuery
        from ..models.lite_llm_metric_query import LiteLlmMetricQuery
        from ..models.metronome_metric_query import MetronomeMetricQuery
        from ..models.parquet_files_metric_query import ParquetFilesMetricQuery
        from ..models.snowflake_metric_query import SnowflakeMetricQuery
        from ..models.tsuga_metric_query import TsugaMetricQuery

        d = dict(src_dict)

        def _parse_amplitude(data: object) -> AmplitudeMetricQuery | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                amplitude_type_0 = AmplitudeMetricQuery.from_dict(data)

                return amplitude_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AmplitudeMetricQuery | None, data)

        amplitude = _parse_amplitude(d.pop("amplitude"))

        def _parse_aws(data: object) -> AwsMetricQuery | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                aws_type_0 = AwsMetricQuery.from_dict(data)

                return aws_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AwsMetricQuery | None, data)

        aws = _parse_aws(d.pop("aws"))

        def _parse_big_query_table(data: object) -> BigQueryTableMetricQuery | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                big_query_table_type_0 = BigQueryTableMetricQuery.from_dict(data)

                return big_query_table_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BigQueryTableMetricQuery | None, data)

        big_query_table = _parse_big_query_table(d.pop("bigQueryTable"))

        def _parse_click_house_cloud(data: object) -> ClickHouseCloudMetricQuery | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                click_house_cloud_type_0 = ClickHouseCloudMetricQuery.from_dict(data)

                return click_house_cloud_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ClickHouseCloudMetricQuery | None, data)

        click_house_cloud = _parse_click_house_cloud(d.pop("clickHouseCloud"))

        def _parse_cursor(data: object) -> CursorMetricQuery | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                cursor_type_0 = CursorMetricQuery.from_dict(data)

                return cursor_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CursorMetricQuery | None, data)

        cursor = _parse_cursor(d.pop("cursor"))

        def _parse_datadog(data: object) -> DatadogMetricQuery | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                datadog_type_0 = DatadogMetricQuery.from_dict(data)

                return datadog_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DatadogMetricQuery | None, data)

        datadog = _parse_datadog(d.pop("datadog"))

        def _parse_git_hub(data: object) -> GitHubMetricQuery | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                git_hub_type_0 = GitHubMetricQuery.from_dict(data)

                return git_hub_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GitHubMetricQuery | None, data)

        git_hub = _parse_git_hub(d.pop("gitHub"))

        def _parse_gcp(data: object) -> GcpMetricQuery | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                gcp_type_0 = GcpMetricQuery.from_dict(data)

                return gcp_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GcpMetricQuery | None, data)

        gcp = _parse_gcp(d.pop("gcp"))

        def _parse_google_sheets(data: object) -> GoogleSheetsMetricQuery | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                google_sheets_type_0 = GoogleSheetsMetricQuery.from_dict(data)

                return google_sheets_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GoogleSheetsMetricQuery | None, data)

        google_sheets = _parse_google_sheets(d.pop("googleSheets"))

        def _parse_langfuse(data: object) -> LangfuseMetricQuery | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                langfuse_type_0 = LangfuseMetricQuery.from_dict(data)

                return langfuse_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(LangfuseMetricQuery | None, data)

        langfuse = _parse_langfuse(d.pop("langfuse"))

        def _parse_lite_llm(data: object) -> LiteLlmMetricQuery | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                lite_llm_type_0 = LiteLlmMetricQuery.from_dict(data)

                return lite_llm_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(LiteLlmMetricQuery | None, data)

        lite_llm = _parse_lite_llm(d.pop("liteLlm"))

        def _parse_metronome(data: object) -> MetronomeMetricQuery | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                metronome_type_0 = MetronomeMetricQuery.from_dict(data)

                return metronome_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MetronomeMetricQuery | None, data)

        metronome = _parse_metronome(d.pop("metronome"))

        def _parse_parquet_files(data: object) -> None | ParquetFilesMetricQuery:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                parquet_files_type_0 = ParquetFilesMetricQuery.from_dict(data)

                return parquet_files_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ParquetFilesMetricQuery, data)

        parquet_files = _parse_parquet_files(d.pop("parquetFiles"))

        def _parse_snowflake(data: object) -> None | SnowflakeMetricQuery:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                snowflake_type_0 = SnowflakeMetricQuery.from_dict(data)

                return snowflake_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SnowflakeMetricQuery, data)

        snowflake = _parse_snowflake(d.pop("snowflake"))

        def _parse_tsuga(data: object) -> None | TsugaMetricQuery:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                tsuga_type_0 = TsugaMetricQuery.from_dict(data)

                return tsuga_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TsugaMetricQuery, data)

        tsuga = _parse_tsuga(d.pop("tsuga"))

        def _parse_ai_usage(data: object) -> AiUsageMetricQuery | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                ai_usage_type_0 = AiUsageMetricQuery.from_dict(data)

                return ai_usage_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AiUsageMetricQuery | None, data)

        ai_usage = _parse_ai_usage(d.pop("aiUsage"))

        business_metric_source_query = cls(
            amplitude=amplitude,
            aws=aws,
            big_query_table=big_query_table,
            click_house_cloud=click_house_cloud,
            cursor=cursor,
            datadog=datadog,
            git_hub=git_hub,
            gcp=gcp,
            google_sheets=google_sheets,
            langfuse=langfuse,
            lite_llm=lite_llm,
            metronome=metronome,
            parquet_files=parquet_files,
            snowflake=snowflake,
            tsuga=tsuga,
            ai_usage=ai_usage,
        )

        return business_metric_source_query
