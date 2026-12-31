---
record_type: entry-record
id: theorem-os
name_zh: "TheoremOS Harness Lean 4 定理证明工作台"
name_en: "TheoremOS Harness — Lean 4 Proof Workbench & Agent Runtime"
summary_zh: "西湖大学 WestlakeNLP 开源的 Lean 4 数学研究工作台与 Agent 运行时：把自然语言、TeX 或 Lean 题目冻结在隔离工作树中，由 Codex 求解器或 2–8 人 Agent 团队搜索证明，宿主独立复核后才判定通过，含 Docker 网页工作台与 CLI。"
summary_en: "WestlakeNLP's Lean 4 proof workbench and agent runtime: freeze a problem in an isolated worktree, let a Codex solver or agent team search, and accept only after an independent host recheck."
category: agent-infra
mode: deploy
tags: [ai-agent, multi-agent, theorem-proving, formal-verification, self-hosted, docker]
languages: [lean, typescript, python]
doc_languages: [zh, en]
license: AGPL-3.0-only
homepage: https://theoremos.huggingmath.com/en/
docs_url: https://github.com/HuggingMath/theorem-os-harness/tree/main/docs
repo: https://github.com/HuggingMath/theorem-os-harness
tier: watch
metrics:
  stars: 8
  pushed_at: "2026-12-31T15:29:33Z"
  checked_at: "2026-12-31"
  archived: false
related: []
aliases: [TheoremOS, TheoremOS Harness, theorem-os-harness, HuggingMath/theorem-os-harness, HuggingMath/theorem-os]
added_at: "2026-12-31"
updated_at: "2026-12-31"
risk_notes: "许可：AGPL-3.0-only（项目自有源码与前端源码；产品仓 HuggingMath/TheoremOS 的网站、文档与品牌素材为 all rights reserved，归档证明保留各自条款），提供网络服务或分发修改版须按 AGPL 开源。部署门槛：仅支持 Linux（Git、Bun 1.4.0、Node.js 22+、Docker Engine / Compose），宿主须允许非特权 user namespaces 并提供 /dev/fuse，每个并发 Mathlib 运行预留约 30 GiB 磁盘；首次构建下载前端、Codex CLI、Lean 与 Mathlib。安全与费用：网页工作台容器挂载 /var/run/docker.sock 并据此启动求解容器，默认只监听 127.0.0.1:8787；模型求解需自备供应商 API Key（默认 Sub2API deepseek-flash）并按量计费，Codex 求解还要求 Codex CLI 0.180.0 与已认证配置；托管云工作台需内测资格与自备 Key。状态与更名：2026-10-08 创建，v0.1.0 研究预览，仓库已从 HuggingMath/theorem-os 更名为 HuggingMath/theorem-os-harness，核心仓库 8★（产品仓 52★），8 位贡献者；README 的 IMO 2026 6/6 为 official: false 的本地零 sorry 复核，未经第三方独立复现；接口与流程可能随预览版变化。"
---

# TheoremOS Harness Lean 4 定理证明工作台

> 把自然语言、TeX 或 Lean 题目交给独立的 Codex 求解器或 Agent 团队搜索证明，再由宿主独立复核验收。上游：[HuggingMath/theorem-os-harness](https://github.com/HuggingMath/theorem-os-harness) · 许可证：AGPL-3.0-only · 官网：[theoremos.huggingmath.com](https://theoremos.huggingmath.com/en/) · 产品仓：[HuggingMath/TheoremOS](https://github.com/HuggingMath/TheoremOS)

## 这是什么

TheoremOS 是西湖大学自然语言处理实验室（WestlakeNLP）开源的 **Lean 4 数学研究工作台与 Agent 证明运行时**，当前为 v0.1.0 研究预览。仓库 `HuggingMath/theorem-os-harness`（原 `HuggingMath/theorem-os`，已更名）包含 CLI、Codex Agent 团队求解器、独立核验器与 Web 后端；浏览器客户端、官网与公开证明档案在独立的产品仓 `HuggingMath/TheoremOS`，构建时按 `frontend-revision` 固定提交。

- **零信任验收流程**：把原题声明、可编辑文件、Lean 工具链（Lean 4.37.1）与研究 Skill 固定在隔离的 Git 工作树中；单 Agent（Codex）或 2–8 人 Agent 团队（每文件一个 writer）在 worktree 内改证明、读 Lean 诊断；writer 停止后由宿主独立复核每个原始目标，才输出 `evaluated_passed`。
- **多入口与形式化**：支持自然语言（≤32 KiB）、TeX 与 Lean 单文件 / 多文件项目；可先做陈述编译与题意反向翻译复核（formalization fidelity），也有反例检查（sanity）与 Lean 草稿复核。
- **检查点与恢复**：保存候选提交、诊断与用量，可 `--resume` 续跑；提供证明结构报告、讲解、LaTeX 导出与本地复核包（`lake build Submission`、`lake env lean Check.lean`）。
- **两条上手路径**：Docker 网页研究工作台（`apps/web`），或纯 CLI 的零 API Key 本地回放（康托尔定理两轮尝试：先失败、后修复，并由宿主复核）；官方另提供托管云工作台与 Rust CLI 发布。

## 怎么部署运行

```bash
# 网页研究工作台（Linux，需 Git、Bun 1.4.0、Node.js 22+、Docker Engine / Compose；
# 宿主机需允许非特权用户命名空间并提供 /dev/fuse；首次构建会下载前端、Codex CLI、Lean 与 Mathlib）
git clone https://github.com/HuggingMath/theorem-os-harness.git
cd theorem-os-harness
bun install --frozen-lockfile
bun run build:web                 # 先产出 out/web 与 out/web-report，再构建镜像
THEOREMOS_SOURCE_COMMIT=$(git rev-parse HEAD) docker compose -f apps/web/compose.yml build worker web tex
docker compose -f apps/web/compose.yml up -d web
docker compose -f apps/web/compose.yml ps    # 打开 http://127.0.0.1:8787

# 零 API Key 本地回放（另需 Elan、Bubblewrap、Git、Bun、Python 3）
elan toolchain install leanprover/lean4:v4.37.1
export THEOREMOS_REPLAY="$PWD/../theorem-os-runs/first-replay"
DEEPSCIENTIST_MATH_SANDBOX_BACKEND=bwrap bun run math example replay --dir "$THEOREMOS_REPLAY"
bun run math inspect --run "$THEOREMOS_REPLAY/result.json"
```

网页路线构建完成后在设置里选服务商、模型与 API Key；工作台默认只绑定 `127.0.0.1:8787`。不部署网页也可只用 CLI，细节见上游 `docs/web-workbench.md` 与 `examples/getting-started/README.md`。

## 怎么用

1. **提交题目**：在工作台输入自然语言 / TeX，或选择「检查 Lean 项目」提交单文件 `.lean` / Lake 项目；确认参与方式——自动推进、先审路线再开工，或只生成题面。预检会编译陈述并做反例检查。
2. **配置模型与预算**：默认服务商为 Sub2API 的 `deepseek-flash`；团队默认最多 4 人（可设 2–8），可限时、限 Token、限证明轮次；模型求解需 Codex CLI 0.180.0 与已认证的 Codex 配置。
3. **审阅与验收**：在「解题过程」查看声明、候选版本、Lean 诊断与回执；以 `result.json` 的 `evaluated_passed` 为准。可下载本地复核包按 `lake build Submission` + `lake env lean Check.lean` 复核，或用「从这一版继续」、只读分享链接与研究归档。
4. **零成本试跑**：先用上面的 `example replay` 看两轮预设证明如何被核验，再准备模型 Key 做真实求解。

## 注意事项

- **许可**：AGPL-3.0-only（项目源码与前端源码；产品仓站点与文档为 all rights reserved；归档证明保留原条款）。提供网络服务或分发修改版须按 AGPL 履行源码义务。
- **平台与资源**：仅支持 Linux（Windows / macOS 需 WSL2 或 Linux 虚拟机）；需要 Docker、user namespaces、`/dev/fuse`；每个并发 Mathlib 运行预留约 30 GiB 磁盘；首次构建下载前端、Codex CLI、Lean 与 Mathlib。
- **安全面**：网页工作台容器挂载 `/var/run/docker.sock` 并据此启动求解容器，权限很大，请只在本机或受控环境运行；默认只监听 `127.0.0.1:8787`，对外暴露前须自行加鉴权与 TLS。
- **费用**：模型求解按供应商计费，API Key 保存在本地配置；托管云工作台需要内测资格并自备模型 Key。
- **项目状态**：2026-10-08 创建，v0.1.0 研究预览；上游仓库已更名为 `theorem-os-harness`；核心仓库 8★、产品仓 52★、8 位贡献者；README 的 IMO 2026 6/6 是 `official: false` 的本地复核结果，未经第三方独立复现；接口与工作流可能变化，暂列观察档。
