# 上游自动核验策略

自动审核覆盖 GitHub 仓库身份、归档状态、HEAD、README、许可证、安装来源、分类置信度和维护健康分。普通 PR 使用固定 fixture，不依赖实时网络。

维护者主动刷新（覆盖 `entries/` 全部条目）：

```bash
python scripts/verify_upstreams.py --refresh --entries --snapshot verification/upstream-snapshot.json
```

状态含义：

- `verified`：自动强制检查通过，或经人工复核（见下）确认，可参与推荐。
- `needs-review`：许可证、分类或安装来源存在机器无法可靠判定的异常；不阻断快照生成，但进入人工异常处理通道。
- `blocked`：归档、安装来源错配或其他强制检查失败；刷新命令返回非零，不能参与推荐。

### 人工复核清单

`verification/manual-review.json` 记录「条目声明已核实、但上游许可机器读不出来」的判定：

- 每条记录 `license`、`evidence_path`、`evidence_sha`（证据文件的 git blob SHA）、`head_sha`（复核时的上游提交）、`reviewed_at` 与 `evidence`（指向复核时的提交，避免链接随分支漂移）。
- 判定按**证据文件内容**校验：条目声明与上游 HEAD 都未变直接通过；上游有新提交时，重新取证据文件（LICENSE / README）的 blob SHA，内容没变就继续有效，变了才退回 `needs-review` 等待重看。
- 只提升状态，不改写上游数据；快照里保留原始 `issues` 便于审计。
- 上游确实没有许可声明（`UNKNOWN`）的条目不得写入该清单。
- `evidence_path` 必须是上游仓库中真实存在的相对路径（含正确扩展名与子目录，如 `LICENSE.md`、`skills/docx/LICENSE.txt`），写错路径在下次上游推送后会静默失效；条目协议变更后也要同步清理旧记录。`tests/test_repo_consistency.py` 会校验清单无孤儿记录、记录协议与条目一致，以及快照与条目目录一一覆盖。

`site/data/skills.json` 会为每个条目带上 `verification_status` / `health_score` / `checked_at`；未出现在快照中的条目标为 `unverified`，不参与推荐。

### 指标回写与定期自动刷新（GitHub Actions）

快照生成后，用同步脚本把 `stars` / `pushed_at` / `checked_at` / `archived` 回写到各条目 frontmatter 的 `metrics` 块（单一事实源为快照，详情页与 `INDEX.md` Star 榜由此保持一致），并输出漂移报告：

```bash
python scripts/verify_upstreams.py --refresh --entries --snapshot verification/upstream-snapshot.json
python scripts/sync_upstream_metrics.py --report /tmp/upstream-report.md
python scripts/validate.py && python scripts/gen_index.py && python scripts/gen_site.py
```

同步规则：
- **归档**：`archived: true` 时自动把 `tier` 降为 `watch`，并在 `risk_notes` 与正文「注意事项」补「上游已归档（只读）」说明；条目保留不删。
- **疑似删库（HTTP 404）**：记 `E_REPO_NOT_FOUND` 与 `status: blocked`，正文补显著不可达说明，**不自动删除条目**（由维护者按 `admission-criteria.md` 移除机制确认下架）；`sync` 报告单独列出。
- **瞬时网络失败（非 404）**：记 `E_UPSTREAM_UNREACHABLE` / `needs-review`，**保留上次 stars / pushed_at / archived**，不再错误清零（`stars: 0` 占位已修复）。
- **改名/转移**：快照记录 `canonical_repo`（上游当前真实地址），报告列出未同步的改名；条目 `repo` 变更须同步改安装代码块内的仓库 URL，否则会触发 `E_INSTALL_SOURCE_MISMATCH`。

`.github/workflows/upstream-refresh.yml` 每周一 `06:30 UTC`（北京时间 14:30）及手动 `workflow_dispatch` 自动执行：刷新快照 → 回写 metrics / 重建 `INDEX.md` 与 `site/data/skills.json` / 递增 `data-version.json` → 跑校验与离线测试 → 用 `peter-evans/create-pull-request` 向受保护的 `dev` 分支创建或更新固定 PR（`chore/auto-upstream-refresh`），不会直推 `dev` / `main`，也不会自动发版到 `main`。若需立即上线，合并到 `dev` 后仍按 `dev` → `main` 发版流程走。

> GitHub 实测限制（2026-12-31 手动触发 run 52982451959 验证）：
> - 仓库设置需开启 **Settings → Actions → General → Workflow permissions → Allow GitHub Actions to create and approve pull requests**（对应 API `actions/permissions/workflow` 的 `can_approve_pull_request_reviews: true`），否则 `GITHUB_TOKEN` 推完分支后建 PR 报 `GitHub Actions is not permitted to create or approve pull requests`；`default_workflow_permissions` 保持 `read` 即可。
> - 默认 `GITHUB_TOKEN` 创建的机器人 PR，其关联的 `pull_request` 工作流会停在 **`action_required`**（待批准）：规则集认的是 PR `statusCheckRollup` 里的检查，而额外跑 `workflow_dispatch` 产生的检查不会计入 PR 必需检查。
> - 两种处理方式：**(A) 无人值守**：配置仓库 Secret `UPSTREAM_REFRESH_TOKEN`（PAT 或具备 `repo` 权限的 OAuth token），工作流里 `token: ${{ secrets.UPSTREAM_REFRESH_TOKEN || secrets.GITHUB_TOKEN }}` 会让 PR 以用户身份创建，常规 `pull_request` 检查自动运行无需审批；**(B) 不配 Secret**：每周机器人建好 PR 后，由维护者在 GitHub PR 页面点一次「Approve and run」（或调用 `POST /actions/runs/{run_id}/approve`）批准那两个 `action_required` 运行，约 30 秒后即可满足 5 项必需检查合并。
> - 另外，仓库连续 60 天无活动时 GitHub 会自动停用定时工作流，需到 Actions 页手动重新启用。

人工检查只用于 `needs-review` 及贡献者申诉，不再要求所有条目逐项人工批准。


