# 收录标准

一句话概括：**主库收 AI 原生与 Agent 原生接口项目，周边好物收优质非 AI 周边；来源可溯、文档能读、上手可循、协议标清。**

本仓库是**轻量索引库**，不收录源码快照。自 2027-01-01 起实行**主库 + 周边副清单双层结构**（frontmatter 字段 `scope` 区分）。

---

## 双层结构（`scope`）

### 主库（`scope: main`，不写即默认 main）

对外名称「AI 开源项目索引」，对应 `skills.json`、`INDEX.md`、首页主筛选与「天工精选」推荐器。

**进主库条件（满足其一且 AI/Agent 相关）**：
- **AI 原生核心**：由大模型 / 扩散 / 语音 / 视觉模型驱动核心任务的软件与平台；提供标准 `pip` / npm / SDK 推理包或 CLI 的开源模型；Agent 运行时、框架、技能包（Skill）、提示词库、MCP 服务端与 Agent 工作台。
- **Agent 原生接口**：非 AI 软件但以**官方 MCP Server、内置 Agent 技能（Claude Code / Codex 等）或专为 Agent 设计的 CLI / API** 为核心接口（例如给 Agent 读写 Office 的 CLI、给 Agent 查组件的 agent-ready 工具）。仅在规划中、尚未落地的 MCP 不算。

**周边副清单（`scope: ecosystem`）**

本体为非 AI 的优质周边项目：系统桌面工具、通用开发/运维软件、前端 UI 组件与动效库（装进 Web 项目源码而非装进 Agent 技能目录）、通用资源索引；或 AI/MCP 仅为可选附加模块 / 界面小组件的项目。

- **不删除、保留原文与链接**：文件仍放在 `entries/` 原目录下，只是标记 `scope: ecosystem` 并必填 `ecosystem_group`（四选一：`desktop-system` / `dev-tools` / `frontend-ui` / `general-resources`）。
- **隔离展示**：生成独立的 `docs/ecosystem.md`、`site/data/ecosystem.json` 与站点「周边好物」区块；**不进入主库 `skills.json`、不进 `INDEX.md` 主表、不参与推荐器**，副清单页面不展示 `core/standard/watch` 评级（保留 `tier` 字段只为 schema 兼容）。
- 主库与副清单互转只需维护者修改 `scope` 与 `ecosystem_group`（主库互转时按本页评级规则复核 `tier`）。

### 明确不收（两层都不收）

- 纯模型权重托管仓库、数据集（**例外**：像开源 TTS/视觉模型那样提供标准推理包/SDK/CLI 的开源模型可以收，按实际消费方式定 `mode`）
- 纯训练算法库、没有使用路径的论文 / benchmark 仓库
- 完全闭源或必须付费才能使用、且无任何可用开源免费层的项目（由 A1 排除）
- 已被下架并写入 `CHANGELOG.md` 已移除存档、且未重新核实整改的上游仓库

提示词库、awesome 集、资源合集可以收，`mode` 填 `read`（主库资源类仅限 AI / Agent 相关资源）。

---

## 准入项（A，主库与副清单通用）

### A1 可获取

- 项目公开可达，`repo` / `homepage` 是有效 URL（https）。
- 不接受：私有仓库、没有可用开源免费版且必须付费才能使用的内容。
- 上游分「社区版 / 开源版 + 付费增强版」的：只要开源版本身能完整独立部署/使用即可收录，付费边界必须写进 `risk_notes`。

### A2 文档可用

- 有能让人上手的说明：上游有 README 或等价文档。
- 没有说明的项目不收——收进来 Agent 也没法用。

### A3 上手可循

按 `mode` 能写出一条**明确指令**：

| `mode` | 含义与可写入的内容 |
|---|---|
| `install` | **装进 Agent 技能/插件目录**（复制到 skills 目录、`npx skills add`、Agent 插件市场安装等）；装进 Web 项目 `src/components` 的 UI 组件库不属于此类 |
| `connect` | MCP 配置、CLI 安装、API / SDK / npm / pip 包接入命令 |
| `deploy` | 能跑起来的最小部署命令（docker / npm / 安装包 / 桌面端安装） |
| `read` | 规范或资源入口链接 |

`mode` 判定顺序 **install > deploy > connect > read** 仅针对已按上述定义匹配的主模式；写不清“拿到之后怎么做”的条目不合格。

### A4 协议标注

- frontmatter 填 `license`：SPDX 标识符、`UNKNOWN`（无 LICENSE / 协议不明）或自定义 `LicenseRef-<名称>`。
- 自定义 / 非 OSI 开源协议（source-available、PolyForm Noncommercial、Commons Clause 等）允许收录，但必须在 `risk_notes` 与正文「注意事项」写明商用/再分发限制，并按 `gen_site.py` 分桶归入 `commercial`（商用需授权）。
- **主库硬规则**：主库条目 `license: UNKNOWN` 时，`tier` **只能是 `watch`**（协议不明默认观察档，由 `validate.py` 强制拦截）。副清单条目仍须如实标注 `license`，`UNKNOWN` 须加风险说明。

---

## 评级（tier，仅主库展示评级）

| 评级 | 含义 |
|---|---|
| `core` | 主推。AI/Agent 场景定位明确、社区公认或维护者实测验证，且协议为 OSI 开源、非 `commercial`（商用受限）桶（GPL/AGPL 属 copyleft，可进 core 但须提示网络/分发开源义务） |
| `standard` | 常规收录。可用，但可能未实测、尚在早期或存在需阅读的风险备注 |
| `watch` | 观察期。`UNKNOWN` 协议不明、存疑待验证、长期停维或上游已归档但有参考价值 |

---

## 移除机制

触发条件（任一即触发）：

| 条件 | 判定 |
|---|---|
| 链接失效 | 上游仓库 404 经人工核实非改名跳转；文档死链经全量复核确认失效 |
| 上游删库 | 目标 URL 404（核验快照记 `E_REPO_NOT_FOUND`，移除须维护者确认，自动流程不直接删） |
| 发现安全问题 | 上游被注入恶意代码、存在未修复的高危漏洞 |
| 长期无法使用 | 依赖的上游服务下线、API 废弃导致完全不可用 |

处理流程：

1. 删除 `entries/<分类>/<id>/` 目录（主库或副清单条目适用同一移除机制）
2. `docs/CHANGELOG.md` 记入「移除」，写明 id、原上游地址、日期、原因，并更新文末「已移除条目存档」
3. 更新 `INDEX.md` 与 `docs/ecosystem.md`（`python scripts/gen_index.py`）

**为什么保留移除记录**：避免同一个已被排除的项目被反复提交收录。
`validate.py` 会检查新增条目的 `repo` 是否出现在 CHANGELOG 的已移除名单中。

---

## 收录 Checklist（PR 用）

```markdown
### 条目前提
- [ ] A1 项目公开可达，有可用开源版本
- [ ] A2 上游有可上手的文档（README 或等价文档）
- [ ] A3 按 mode 定义写了一条明确的上手指令（install 仅用于装进 Agent 技能/插件）
- [ ] A4 frontmatter 已填 license，自定义受限协议已写风险备注
- [ ] scope 已按「AI/Agent 原生接口 vs 非 AI 周边」判定；主库 UNKNOWN 协议已放 watch

### 文件完整性与一致性
- [ ] ENTRY.md 的 id 等于目录名，category 等于一级分类目录名
- [ ] scope=ecosystem 时填写合法 ecosystem_group，且未混入 skills.json / 推荐器
- [ ] related 只填库内真实存在的条目 id（不填标签词、不自指）
- [ ] 正文与 summary 不写死星数（星数以快照渲染为准）
- [ ] python scripts/validate.py && python scripts/gen_index.py && python scripts/gen_site.py 通过且已提交生成物
```
