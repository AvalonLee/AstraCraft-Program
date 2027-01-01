# 交接快照（2026-10-29 初版 / 2027-01-01 更新）

给下一位维护者的项目速览：现状、日常操作、发布链路、定期任务、未了项。细节文档见文末「文档地图」。

## 1. 项目现状一句话

AstraCraft Program（天工计划）= AI 开源项目中文索引（**主库 + 周边副清单双层**），**纯静态、零运行时**：Python 脚本扫 `entries/**/ENTRY.md`，生成 `INDEX.md`（主库人读）+ `docs/ecosystem.md`（副清单）+ `site/`（在线预览站 + `data/skills.json` 主库契约 + `data/ecosystem.json` 副清单），发布到 GitHub Pages。当前全目录 **165 条**（主库 `scope: main` **140 条**、周边副清单 `scope: ecosystem` **25 条**），数据版本 `270101e`。

## 2. 仓库结构速览

| 路径 | 是什么 |
|---|---|
| `entries/<分类>/<id>/ENTRY.md` | 条目数据（frontmatter + 四节正文），唯一手工维护的数据源 |
| `INDEX.md` | 生成物（主库七视图，`scope=main`），**要提交** |
| `docs/ecosystem.md` | 生成物（周边副清单四子类清单，`gen_index.py` 一并生成与校验），**要提交** |
| `site/data/skills.json` / `site/data/ecosystem.json` | 生成物（主库契约 / 副清单数据），**都要提交**；主库离线兜底靠 `skills.json` |
| `site/skills/*.html`、`site/index.html`、`site/assets/` | 预览站；详情页由部署时生成，**不提交**（已进 .gitignore）；`index.html`/`assets` 是手写静态文件 |
| `scripts/` | validate / gen_index / gen_site / verify_upstreams / recommender 等 |
| `verification/` | `upstream-snapshot.json`（核验快照）、`manual-review.json`（人工复核清单） |
| `docs/` | CONTRIBUTING、catalog-format、writing-skill-md、CHANGELOG |

## 3. 日常操作（本地三件套 + 门禁四件套）

```bash
# 本地校验 + 重建
python scripts/validate.py
python scripts/gen_index.py
python scripts/gen_site.py

# 本地预览站点
python -m http.server -d site   # 浏览器开 http://localhost:8000

# 门禁四件套（提交前必跑，CI 跑同样的）
python scripts/validate.py && python scripts/gen_index.py --check \
  && python scripts/gen_site.py --check && python -m pytest tests/ -q
```

新增条目流程见 [CONTRIBUTING.md](CONTRIBUTING.md)，踩过的坑：`summary_en` 有长度上限、tags 建议从 `scripts/schema/tag_vocabulary.json` 主标签表里挑（上限 8 个）、frontmatter `id` 必须等于目录名。

## 4. 发布链路（背下来再操作）

1. **特性分支 PR → `dev`**（dev 受保护，直推被拒）。
2. **发布 = PR `dev` → `main`**；合并后 `deploy.yml` 自动跑 gen_site 并 force_orphan 强推 `gh-pages`。**没有手动同步 pages 这一步**——等 workflow success，再抽验 gh-pages 上的 `data/skills.json` 即可。
3. **main 的合并提交必须回流 dev**：每次发完版检查 `git merge-base --is-ancestor origin/main origin/dev`，不是就补一个「main 基 + 惰性改动」的 PR 回 dev（见下条）。
4. ~~零路径差异的 PR 会永久卡死~~（2027-01-01 已根治）：`index-check.yml` 去掉 `paths` 过滤，所有 PR 都会完整跑 4 项必需检查，不再需要「注释锚点」绕过；若日后恢复路径过滤，要记得这个坑（任何未触发 workflow 的 PR 都会卡在 expected）。
5. 并行的收录/刷新 PR 会在 `data-version.json` / `docs/CHANGELOG.md` / `README.md`（entries 徽标）三处冲突，后合并方负责把版本号与条目计数归位。

## 5. 定期任务：上游指标刷新（每周一自动 + 本地手动）

- **GitHub 自动闭环（2026-12-31 升级）**：`upstream-refresh.yml` 每周一 `06:30 UTC`（北京时间 14:30）或手动 `workflow_dispatch` 自动跑快照 → `sync_upstream_metrics.py` 回写全部 `ENTRY.md` 的 `metrics`（归档自动降 `watch` 并补说明；404 标 `E_REPO_NOT_FOUND` 待人工下架，不自动删）→ 重建 `INDEX.md` / `site/data/skills.json` → 递增 `data-version.json` → 用 `peter-evans/create-pull-request@v7` 向 `dev` 创建/更新固定分支 PR（`chore/auto-upstream-refresh`）。需先在仓库 Workflow permissions 开启 `can_approve_pull_request_reviews`（2026-12-31 已开启）；默认 `GITHUB_TOKEN` 建的机器人 PR 检查会停在 `action_required`，本仓库已配置 Secret `UPSTREAM_REFRESH_TOKEN`（写入 gh OAuth token）使 PR 以用户身份创建、自动跑检查免审批；若日后失效/撤销，未配 Secret 时由维护者每周在 PR 页点一次「Approve and run」（注意 `workflow_dispatch` 跑出的检查不计入 PR 必需检查，已实测勿用）。PR 合入 `dev` 后仍需按 §4 发 `dev` → `main` 才上线 Pages。注意 GitHub 定时工作流只读默认分支 `main` 上的 workflow 文件。
- **本地手动刷新务必带认证**：`GITHUB_TOKEN="$(gh auth token)" python scripts/verify_upstreams.py --refresh --entries` → `python scripts/sync_upstream_metrics.py --report /tmp/upstream-report.md` → `gen_index.py` + `gen_site.py`。脚本读 `GITHUB_TOKEN` 环境变量而非 gh 登录态，匿名只有 60 次/小时限额，全量 165 条 × 3 请求会被限流卡死（2026-10-29 踩过）；代理环境下 REST 串行刷新较慢，也可 GraphQL 批量取数后经 `build_snapshot` 生成。瞬时非 404 失败现在会保留上次指标，不再写成 `stars: 0`。
- **改哪**：条目 frontmatter 的 `metrics` 块 + `verification/upstream-snapshot.json`；详情页「上游状态」行与 `skills.json` 的 `stars` 读快照，`INDEX.md` Star 榜读 `metrics`，`sync_upstream_metrics.py` 保证两边同源。
- **许可证判读**：一切以上游 **LICENSE 文件原文**为准（README 徽章可能过时）；GitHub API 返回 `NOASSERTION` = 有 LICENSE 但机器读不出（去人工复核清单登记），`UNKNOWN` 才是真没有。
- **人工复核清单**：`verification/manual-review.json` 按「证据文件 blob SHA」失效——证据内容变了才退回 needs-review，上游推新提交不失效。`evidence_path` 必须写上游真实相对路径（含扩展名/子目录）；`tests/test_repo_consistency.py` 守护清单无孤儿记录、记录协议与条目一致，以及快照与目录全覆盖。
- **收尾**：重建 + 门禁四件套 + `data-version.json` 升版本（`sync_upstream_metrics.py` 在有变更时自动递增 YYMMDD+字母后缀，同日连刷递增字母）。

## 6. 最近发生了什么（2026-10 → 2027-01）

- **2027-01-01 一致性补漏（`270101e`）**：新增 `tests/test_repo_consistency.py` 守护人工复核记录无孤儿/协议一致与快照全覆盖；`index-check.yml` 去掉 `paths` 过滤（任何 PR 都完整报告必需检查，消除零差异 PR 卡死）；PR 模板旧称「SKILL.md」与命令清单更新；`arcreel` 条目的 `support@arc-reel.com` 与 `CODE_OF_CONDUCT` 裸邮箱改 `mailto:` 链接；HANDOVER / verification-policy 同步。
- **2027-01-01 推荐器契约修复与死链检查收紧（`270101d`）**：`recommender.py` 的 `CATEGORY_MATCH` 字段失配修复（旧实现读 `category` 而发布契约是 `category_dir`，主库命中 0），新增 3 项契约回归测试；按全量基线清理 12 处 lychee 报错（裸邮箱、贴标点 URL、上游迁移链接、爬虫 403 忽略），`link-check.yml` 改为 `fail: true` 真正阻断 PR。PR #148 → `dev`（`a24447b`）、PR #149 → `main`（`c201c51`），`deploy.yml` run 53077307745 成功，`gh-pages` `5a6e357`。
- **2027-01-01 人工复核证据修复与孤儿记录清理（`270101b` / `270101c`）**：`remotion-skills` 证据路径 `LICENSE` → 实际 `LICENSE.md`、`beeftv` 证据哈希更新为上游新版（`270101b`，PR #142 → `dev` / PR #143 → `main`，deploy run 53001813910）；删除 `toolknit-desktop` 的 PolyForm 孤儿复核记录（条目协议已是 MIT，覆盖从未生效；`270101c`，PR #145 → `dev` / PR #146 → `main`，`gh-pages` `2369462`）。
- **2027-01-01 死链检查调优（数据版本不变，`270101d`）**：`link-check.yml` 两个 job 的 lychee 参数加 `--max-retries 3`；`weekly-full` 恢复非阻断告警（`continue-on-error: true` + `fail: true`，死链标红但不使工作流失败）；PR 必需检查仍严格阻断。PR #151 → `dev` / PR #152 → `main`（`fdaa765`），deploy run 53148805933 成功。
- **2027-01-01 主库 + 周边副清单双层定位落地与发版（`270101a`，全目录 165 条不变）**：25 条非 AI 核心条目加 `scope: ecosystem` 原地转副清单（4 子类，不进 skills.json/推荐器），4 条 UNKNOWN 主库条目降 watch，`meetily` 迁 `business-office`（ops-automation 暂空隐藏）；主库 140 条。`validate.py` 新增 scope/UNKNOWN/related 硬校验并清理 21 处假引用与 37 处硬编码星数。PR #139 → `dev`、PR #140 → `main`（`37bce29`），`deploy.yml` run 53000948996 成功，`gh-pages` `a79513e`，线上主库 140 / 副清单 25 抽验生效。

- **12 月 31 日全量上游刷新 + 自动刷新闭环发版（165 条不变，`261231a` → `261231c`）**：全量刷新 metrics（checked_at 统一 2026-12-31，0 删库、2 归档补说明），同步 8 处上游改名、9 处协议原文更正（anthropics-office-skills 转 Apache-2.0 升 standard）、5 条长期停维条目降 `watch`；核验 `152 verified / 13 needs-review / 0 blocked`。`upstream-refresh.yml` 升级为自动回写 metrics 并向 `dev` 提 PR 的闭环，新增 `scripts/sync_upstream_metrics.py`。PR #131 → `dev`、PR #132 → `main`（`df052ca`），`deploy.yml` 成功，`gh-pages` 至 `8030bc3`，线上 `261231c` 已抽验生效。
- **12 月 31 日 Issue #100/#101 收录 + 发版（163 → 165 条，`261231a`）**：收录 `agent-infra/agenterm`（Apache-2.0，Heming9 的远程电脑 Agent 协助，MCP + Rust CLI，mode deploy，tier standard）与 `agent-infra/theorem-os`（AGPL-3.0-only，西湖大学 WestlakeNLP 的 Lean 4 定理证明工作台与 Agent 运行时，mode deploy，tier watch；repo 指向更名后的 `HuggingMath/theorem-os-harness`）；2 条上游核验全部 `verified`（health 100）；`tag_vocabulary.json` primary 增补 `theorem-proving`、`formal-verification`。PR #128 合入 `dev`，PR #129 → `main`（`fe9d3ba`），`deploy.yml` 成功（`gh-pages 335d003`，`generated_at 2026-12-31T13:54:10Z`），线上 165 条 / `261231a` 已核验（2 条新详情页均 200）；回流 PR #130 归位。
- **12 月 28–31 日两批收录 + 发版（161 → 163 条，`261228a` → `261229a`）**：`261228a` 收录 `research-intel/deeptutor`（Apache-2.0，港大 HKUDS 的 Agent 原生终身学习工作台，deploy 自托管，并把 `education` 增补进 `tag_vocabulary.json` primary）；`261229a` 收录 `design-creative/cinetic`（MIT，Leonxlnx 的编码 Agent 电影级动态设计技能，install）。2 条上游核验全部 `verified`。PR #125 合入 `dev`，PR #126 → `main`（`17003db`），`deploy.yml` 成功（`gh-pages 40e5cd0`，`generated_at 2026-12-31T13:37:02Z`），线上 163 条 / `261229a` 已核验；回流 PR #127 归位。
- **12 月 23–26 日三批收录 + 脚本修复 + 发版（158 → 161 条，`261223a` → `261226a`）**：`261223a` 收录 `agent-infra/paperclip`（MIT，Paperclip Labs 开源 Agent 团队编排平台）；`261224a` 收录 `agent-infra/agent-hud`（Apache-2.0，Tauri 2 多 Agent 统一工作台与屏幕 HUD，覆盖 28 个编码 Agent）；`261226a` 收录 `ops-automation/smooth`（GPL-3.0，Rust + Windows 合成器的 Windows 11 桌面壳层：玻璃岛栏 + 胶囊面板，`--try` 可并排试用），并把 `monitoring` 增补进 `tag_vocabulary.json` primary。同期 `gen_site.py`（skills.json / 详情页）与 `verify_upstreams.py`（`write_snapshot_atomic`）补 `newline="\n"`，消除 Windows 下写出 CRLF 与 `eol=lf` 的偏差。3 条上游核验全部 `verified`（health 100）。PR #122 合入 `dev`，PR #123 → `main`（`5ac6194`），`deploy.yml` 成功（`gh-pages 7ceb4a1`，`generated_at 2026-12-26T14:23:58Z`），线上 161 条 / `261226a` 已核验；回流 PR #124 归位。
- **12 月 17 日第三批与 12 月 22 日批次收录 + 发版（150 → 158 条，`261217c` + `261222a`）**：`261217c` 收录 `agent-infra/openworker`（MIT，吴恩达团队桌面 AI 协作工作台 + Harness SDK）、`business-office/harness-anything`（MIT，Windows 闭源软件 COM CLI 操控集）；`261222a` 收录 `agent-infra/dsh-go`（AGPL-3.0，DeepSeek Harness 五端社区客户端）、`ops-automation/clickstack`（MIT，ClickHouse 官方可观测性平台，原 HyperDX）、`ops-automation/tailremote`（AGPL-3.0，0.5 MB 原生远程桌面宿主）、`ops-automation/argus`（AGPL-3.0-or-later，Rust + GPUI Windows 任务管理器）、`dev-engineering/rscode`（Apache-2.0，Rust 重写 VS Code 1.151.0）、`business-office/arke`（AGPL-3.0，Rust + GPUI Windows 文件资源管理器）。8 条上游核验全部 `verified`（health 100）。PR #119 合入 `dev`，PR #120 → `main`（`e7ae475`），`deploy.yml` 成功（`gh-pages 4fe5793`，`generated_at 2026-12-22T03:30:00Z`），线上 158 条 / `261222a` 已核验；回流 PR #121 归位。
- **12 月 17 日两批收录 + 发版（141 → 150 条，`261217b`）**：`261217a` 收录 `agent-infra/freefall`（MIT，macOS 语音 + 屏幕 Agent）、`design-creative/open-3d-skills`（MIT，9 个 3D 网页与动效技能）、`design-creative/cc-blender-skill`（MIT，30 技能 Blender MCP 插件）、`design-creative/mifblender`（自定义源码可见协议，登记 `manual-review.json`，watch）；`261217b` 收录 `agent-infra/freehand`（MIT，微软研究院极简 bash-only harness）、`writing-docs/learn-from-materials`（MIT，学习材料转学习网页技能）、`dev-engineering/skillspector`（Apache-2.0，NVIDIA 技能安全扫描器）、`agent-infra/headroom`（Apache-2.0，上下文压缩层）、`dev-engineering/guard-skills`（MIT，5 个二次把关技能）。9 条上游核验全部 `verified`；`scripts/gen_site.py` 登记 `LicenseRef-MifBlender-Source-Available-1.0` 分桶。PR #115 / #116 → `dev`，PR #117 → `main`，`deploy.yml` 成功（`gh-pages b95cbcf`，`generated_at 2026-12-17T07:20:32Z`），线上 150 条 / `261217b` 已核验；回流 PR #118 归位。
- **12 月 13–14 日批次（137 → 141 条）**：`261213a`–`261213j` 累计收录 6 条（`sculta` / `vibe-knowledge-film` / `huashu-art-motion` / `vibe-knowledge` / `hypit` / `fishbone`），`creatorhub` 扩为 11 平台并重判自定义非商业协议、`design-studio` 安装指令升 v0.6.1，`mediacrawler` 归档下架、`agent-skills-spec` 并入 `anthropics-office-skills`（142 → 141）；`261214a` 将 `orca` 升主推（core）、`creatorhub` 维持 standard，PR #113 发往 `main` 并由 PR #114 回流。

- **11 月持续增量收录 + 发版**（PR #81–#97，115 → 134 条）：四条目批次（`261104a`/115）、BoardUI + HeroUI / beUI / Libraries.dev / Bencho 批次（`261106b`/120）、BISHENG（`261106c`/121）、README 嵌套冲突修复与徽章更正（`261106c`/121，PR #93/#94）、13 条目大批次（`261116m`/134，PR #96/#97，含 CreatorHub / Sherlock / MonkeyCode / Design Studio / PilotDeck / Public APIs / Claude Code Game Studios / Lightpanda / FreeToken / sc-datav / NovelToGame / 江山时序 / OpenMausBot）。发版后 `main` 已回流 `dev`（PR #98）。
- **上游归档核验政策调整**（2026-11-03）：`deepseek-pp`、`openscreen` 上游归档导致 `upstream-refresh` 夜检连续失败；`scripts/upstream_verify.py` 改为「条目已处观察档时归档只记 needs-review、不阻断夜检」，非观察档仍判 `blocked`，并附回归测试。
- **12 月批次收录**（`261117a` → `261203a` → `261203b`，135 → 137 条）：`design-creative/gamefactory-3a`（Apache-2.0）、`agent-infra/openbot`（PolyForm Noncommercial 1.0.0）、`agent-infra/orca`（MIT）。三者均为「装进 Agent / 接入 Agent」型条目，`openbot` 因 NC 协议、`orca` 因自动改码提 PR 权限，risk_notes 已逐条注明。
- **目录重新界定**（PR #56/#57）：从「Agent Skill 索引」扩为「AI 开源项目索引」，`kind→mode` 四值（install > deploy > connect > read 判定），SKILL.md 改名 ENTRY.md，分类减到 8 个。
- **预览站体验 + 维护优化**（PR #59/#60）：详情页表格真渲染、上手命令快捷区+复制、核验状态标记、筛选/搜索进 URL、精选推荐；星数单一来源（快照渲染）、详情页停止入库、CI 触发路径补齐、Python 统一 3.13。
- **回流归位**（PR #61）：main 合并提交已回流 dev，链路可快进。
- **三个新条目收录 + 发布**（2026-10-29，PR #62/#63/#64 → 发版 PR #65）：GitNexus（dev-engineering，261029a）、Answer me with HTML（design-creative，261029b）、OpenCodeReview（dev-engineering，261029c）；三个 PR 并行冲突由后合并方按约定归位（97→98→99 条），dependabot setup-python @v5→@v7（PR #51）同批合入；发版后 main 已回流 dev（PR #66）。
- **六条目批次收录 + 核验快照刷新 + 发布**（2026-10-29，PR #67/#68 → 发版 PR #69 → 回流 PR #70）：house-plan-designer、wedraft、slate、beeftv、ruoyi-vue-pro、plane 六条新收录（261029d，105 条）；`verify_upstreams.py --refresh` 全量刷新后九个新条目全部 verified（261029e，verified 总数 97）；beeftv（自定义 Source Available，NOASSERTION）与 gitnexus（PolyForm 不可机器识别）按规范登记人工复核清单；零差异回流按锚点注释模式处理。

## 7. 未了项（接手先看这里）

| 事项 | 状态 | 下一步 |
|---|---|---|
| PR #51（dependabot：actions/setup-python 5→7） | ✅ 已合并（2026-10-29） | checkout 仍是 @v5，dependabot 之后会另开 PR，到时审一下 |
| gh-pages / 线上站 | ✅ 已核对（2027-01-01 第四次发版 `270101d`：`gh-pages 5a6e357` / 主库 140 + 副清单 25 / 详情页 165；线上 `data/skills.json`、`data/ecosystem.json` 与修订条目详情页均 200） | 每次发版后等 `deploy.yml` success，再抽验 `gh-pages:data/skills.json` 与线上 URL（带 cache-buster） |
| `main` / `dev` 分支关系 | ✅ 已归位（2026-12-31 回流 PR #130：`origin/main` fe9d3ba 是 `dev` 祖先） | 每次发版后仍按 §4.3 复查 `git merge-base --is-ancestor origin/main origin/dev` |

当前无阻塞未了项；周一 `upstream-refresh.yml` 会自动向 `dev` 提交/更新上游刷新 PR（已配置 `UPSTREAM_REFRESH_TOKEN` 自动跑 5 项必需检查免审批；需合并进 `dev` 并按需发版到 `main` 后，线上指标才会更新）。注意主副分层后自动刷新只回写**主库** `metrics`，但快照覆盖全部 165 条（含副清单）；副清单星数由快照直接驱动。

## 8. 文档地图

- [README.md](../README.md)：项目门面、收录边界、贡献三步
- [CONTRIBUTING.md](CONTRIBUTING.md)：完整贡献流程 + PR 拒收原因表
- [catalog-format.md](catalog-format.md)：ENTRY.md frontmatter 必填字段与 mode 判定
- [writing-skill-md.md](writing-skill-md.md)：正文写作指南
- [CHANGELOG.md](CHANGELOG.md)：所有条目增减与结构变更（变更前先读「结构」节能省很多考古）
- `.github/workflows/`：index-check（所有 PR 必跑的 4 项门禁）、deploy（发站）、upstream-refresh（每周快照）、link-check（PR 上失败即阻断；每周全量加 `--max-retries 3` 仅标红告警不阻断）
