---
record_type: entry-record
id: clickstack
name_zh: "ClickStack 开源可观测性平台（原 HyperDX）"
name_en: "ClickStack — Open-Source Observability Platform (formerly HyperDX)"
summary_zh: "ClickHouse 官方开源的统一可观测性平台（原 HyperDX）：在任意 ClickHouse 集群上把日志、指标、链路追踪、会话回放与错误收进一处，内置 OpenTelemetry 采集、全文与属性检索、告警与仪表盘，另带终端 TUI/CLI。"
summary_en: "ClickHouse's open-source observability platform (formerly HyperDX): logs, metrics, traces, session replays and errors on any ClickHouse cluster, with OTel ingest, search, alerts and dashboards."
category: ops-automation
mode: deploy
tags: [self-hosted, monitoring, observability, opentelemetry, docker, clickhouse]
languages: [typescript, go, javascript]
doc_languages: [en]
license: MIT
homepage: https://clickhouse.com/clickstack
repo: https://github.com/ClickHouse/ClickStack
tier: standard
scope: ecosystem
ecosystem_group: dev-tools
metrics:
  stars: 10201
  pushed_at: "2026-12-31T11:13:17Z"
  checked_at: "2026-12-31"
  archived: false
related: [plane, kaneo]
aliases: [ClickStack, HyperDX, clickhouse-clickstack]
added_at: "2026-12-22"
updated_at: "2027-01-01"
risk_notes: "MIT 许可（仓库 LICENSE），可商用，第三方依赖与素材以各自许可为准。一体化镜像 `clickstack-all-in-one` 打包 ClickHouse、ClickStack UI、OpenTelemetry Collector 与 MongoDB，上游定位为快速试用 / 单容器本地验证（建议至少 4 GB 内存、2 核）；生产部署需按官方文档选择 Docker Compose / Kubernetes / 已有 ClickHouse 集群 / ClickHouse Cloud（托管为付费选项），并自行配置鉴权、TLS 与持久化。开源部署默认收集匿名使用数据，可设 `USAGE_STATS_ENABLED=false` 关闭。数据敏感：日志、trace、metrics 与会话回放可能包含用户隐私、凭据与业务数据，自托管须限制 UI（8080）、API（8000）与 OTLP（4317 / 4318）暴露面，开启会话回放前确认脱敏与录音 / 录制授权。代码贡献采用 Vouch 机制（首次 PR 需维护者背书后才审），属治理流程而非使用限制。当前最新 Release 为 CLI `@hyperdx/cli` v0.9.3（2026-12-14），UI 与后端随 monorepo 发版；仓库 2023-09 创建、前身 HyperDX，现由 ClickHouse 官方维护。"
---

# ClickStack 开源可观测性平台（原 HyperDX）

> 在任意 ClickHouse 上把日志、指标、链路、会话回放与错误收进一处。上游：[ClickHouse/ClickStack](https://github.com/ClickHouse/ClickStack) · 许可证：MIT · 官网：[clickhouse.com/clickstack](https://clickhouse.com/clickstack) · [文档](https://clickhouse.com/docs/use-cases/observability/clickstack/overview)

## 这是什么

ClickStack 是 ClickHouse 官方开源的统一可观测性平台，前身 HyperDX，常被类比为「面向 ClickHouse 的 Kibana」：把日志、指标、链路追踪（traces）、会话回放与错误集中搜索和可视化，直接跑在你已有的 ClickHouse 集群上，不要求固定 schema（schema agnostic）。

- **OpenTelemetry 开箱即用**：Collector 接收 OTLP（gRPC 4317 / HTTP 4318）；官方提供 Browser、Node.js、Python 等 SDK，任何支持 OTel 的语言 / 平台（Kubernetes、Java、Go、.NET、Rust 等）都可上报
- **搜索与可视化**：全文 + 属性检索语法（如 `level:err`），SQL 可选；JSON 原生查询；实时 tail 日志与链路；事件增量趋势分析；高基数事件仪表盘
- **告警与 APM**：几次点击配置告警；覆盖 HTTP 请求到数据库查询的健康与性能监控
- **一体化镜像**：`clickstack-all-in-one` 打包 ClickHouse、ClickStack UI、OpenTelemetry Collector 与 MongoDB，一条 `docker run` 即可试用
- **终端 TUI / CLI**：`@hyperdx/cli`（`hdx`）提供交互式全屏 TUI（类 vim 键位）与命令行，支持原始 SQL、NDJSON 输出与 Drain 日志模式挖掘，对 Agent 与脚本友好
- **部署形态**：一体化镜像、Docker Compose、Kubernetes / Helm、已有 ClickHouse 集群，或 ClickHouse Cloud 托管

## 怎么部署运行

```bash
# 最快起法：一体化镜像（内置 ClickHouse、ClickStack UI、OpenTelemetry Collector、MongoDB）
docker run -p 8080:8080 -p 4317:4317 -p 4318:4318 docker.clickhouse.com/clickhouse/clickstack-all-in-one

# 打开 http://localhost:8080 进入 ClickStack UI
# 应用侧将 OpenTelemetry SDK 的 OTLP 端点指向 http://localhost:4318

# 终端路线：安装 CLI（含 hdx TUI）
npm install -g @hyperdx/cli
hdx auth login
hdx tui
```

防火墙 / 安全组需按需放通 8080（UI）、8000（API）与 4318（OTel Collector）；一体化镜像本次映射了 8080、4317、4318。生产环境请按官方 deployment 文档选择部署方式。

## 怎么用

- 浏览器打开 `http://localhost:8080` 进入 ClickStack UI，按引导建立数据源连接（一体化镜像自带 ClickHouse）
- 应用接入：把 OpenTelemetry SDK 的 OTLP HTTP 端点指向 `http://localhost:4318`（gRPC 走 4317），或使用官方 Browser / Node.js / Python SDK
- 终端与 Agent：`hdx auth login` 后 `hdx tui` 交互检索，或直接用 `hdx` 子命令输出原始 SQL / NDJSON 供脚本消费
- 告警、仪表盘、会话回放与权限配置的完整步骤见[官方文档](https://clickhouse.com/docs/use-cases/observability/clickstack/overview)与 [deployment 文档](https://clickhouse.com/docs/use-cases/observability/clickstack/deployment)

## 注意事项

- **许可**：MIT（仓库 LICENSE）；可商用，第三方依赖与素材以各自许可为准
- **一体化镜像适合试用**：上游建议至少 4 GB 内存、2 核；生产需选 Docker Compose / Kubernetes / 托管 ClickHouse，并自行启用鉴权、TLS 与持久化
- **默认收集匿名使用数据**：开源部署默认上报，可用环境变量 `USAGE_STATS_ENABLED=false` 关闭
- **数据敏感**：日志、trace 与会话回放可能含用户隐私与凭据；自托管须收紧 UI / API / OTLP 端口暴露面，开启会话回放前确认脱敏与录制授权
- **版本与治理**：仓库 2023-09 创建（前身 HyperDX），现由 ClickHouse 官方维护；最新 Release 为 CLI `@hyperdx/cli` v0.9.3（2026-12-14），UI 随 monorepo 发版。外部 PR 采用 Vouch：首次贡献由维护者背书后才进入评审
- **CLI 是补充而非替代**：TUI 与 NDJSON 适合终端与 Agent；复杂图表与仪表盘仍回 Web UI 操作
