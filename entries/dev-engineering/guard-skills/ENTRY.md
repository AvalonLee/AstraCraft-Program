---
record_type: entry-record
id: guard-skills
name_zh: "Guard Skills 编码 Agent 二次把关技能集"
name_en: "guard-skills — Second-Pass Quality Gates for Coding Agents"
summary_zh: "五个给编码 Agent 的二次把关技能，在交付前按清单复查产物：clean-code-guard 抓 AI 代码坏味道与过度抽象、test-guard 抓无效与滥用 Mock 的测试、docs-guard 逐条核对文档与代码、wp-guard 查 WordPress 安全、woo-guard 查 WooCommerce 与 HPOS。"
summary_en: "Five second-pass review gates for coding agents: clean-code, test, docs, WordPress and WooCommerce guards that catch systematic AI-generated failure modes before shipping."
category: dev-engineering
mode: install
tags: [agent-skills, code-review, claude-code, codex, tdd, testing]
languages: [markdown, yaml]
doc_languages: [en]
license: MIT
homepage: https://skills.sh/amElnagdy/guard-skills
repo: https://github.com/amElnagdy/guard-skills
tier: standard
metrics:
  stars: 1345
  pushed_at: "2026-11-24T09:14:20Z"
  checked_at: "2026-12-17"
  archived: false
related: [wshobson-agents, open-code-review]
aliases: [guard-skills, Guard Skills, wp-guard, woo-guard]
added_at: "2026-12-17"
updated_at: "2026-12-17"
risk_notes: "纯提示词技能集（Markdown + `agents/openai.yaml`，全仓 38 个文件）：上游称无脚本、无网络调用、无 MCP 依赖与凭据，因此可审阅；但它是**建议性审查清单而非强制卡点**——需在交付前显式调用（`Use $clean-code-guard on the diff ...`），模型可以不遵循，不能替代 lint / CI / 安全审计。安装走 `npx skills add`（需 Node / Skills CLI），以复制方式装入 Agent，上游更新后要 `npx skills update` 才会生效；`--skill <name>` 可单装、`--agent <id>` 选 Agent、`--global` 全局装。领域边界：`wp-guard` 只针对 WordPress 插件 / 主题 / 区块 / REST / AJAX / 查询，`woo-guard` 只针对 WooCommerce 扩展与结账 / 订单 / HPOS（坐落在 wp-guard 之上，可配对）；非 WP / Woo 项目用不上这两个。技能引用的外部来源列在各 `references/sources.md`；其中 AI 代码 / 测试相关的研究口径仅作规则依据，技能本身不做自动验证。2026-06-06 创建、最后推送 2026-11-24（约 3 周前），1.3k star，单作者维护，默认分支为 `master`。"
---

# Guard Skills 编码 Agent 二次把关技能集

> Agent 干完活之后，先过一遍这些「守卫」再提交。上游：[amElnagdy/guard-skills](https://github.com/amElnagdy/guard-skills) · 许可证：MIT · 目录页：[skills.sh/amElnagdy/guard-skills](https://skills.sh/amElnagdy/guard-skills)

## 这是什么

一组面向编码 Agent 的 **第二道质量门（guard skills）**：让 Agent 先产出，再在交付 / 提交 / 合并前调用对应守卫，按清单复查 AI 生成的代码、测试与文档里最常见的系统性失效。它们刻意窄——不是流程框架，也不是全平台技能目录，而是五份可加载的审查清单（`SKILL.md` + `references/` 渐进披露）。

| 守卫 | 用在改动 | 主要抓什么 | 搭配 |
|---|---|---|---|
| `clean-code-guard` | 任意语言的业务代码 | AI 代码坏味道、过度抽象、宽泛吞错、命名与函数问题、SOLID / DRY / KISS / YAGNI 违背 | 领域类守卫 |
| `test-guard` | 测试代码 | 滥用 Mock、重复测试、断言实现细节、什么都抓不到的测试、AI 测试膨胀 | 测试工具链 |
| `docs-guard` | README、docstring、API 文档、changelog、教程 | 编造不存在的符号、样例跑不通、文档与代码漂移、无法验证的夸大表述 | 其余守卫 |
| `wp-guard` | WordPress 插件 / 主题 / 区块 / REST / AJAX / 短代码 / 查询 | 输出转义、净化、nonce 与权限、预处理查询、国际化、查询与缓存 | `clean-code-guard`；出现 Woo API 时配 `woo-guard` |
| `woo-guard` | WooCommerce 扩展、结账、订单、商品、网关、配送、HPOS | 直接操作订单 meta、HPOS 不兼容、缺少兼容性声明、绕过结账校验、金额处理错误 | `wp-guard` |

- **设计取向**：`SKILL.md` 保持小，只在需要时加载深层 `references/`；AI 专项规则（如吞错返回成功、编造 API、过早抽象）是普通规则包常漏的部分
- **可审计**：纯 Markdown + 轻量 YAML；无脚本、无网络调用、无敏感凭据

## 怎么安装

前置：Node 与 Skills CLI（`npx` 直接调用）；支持 Claude Code、Codex、Cursor、OpenCode 等 Skills CLI 支持的 Agent。

```bash
# 先看包内容
npx skills add amElnagdy/guard-skills --list

# 装整包（交互选择目标 Agent）或只装其中一个守卫
npx skills add amElnagdy/guard-skills
npx skills add amElnagdy/guard-skills --skill clean-code-guard
npx skills add amElnagdy/guard-skills --skill test-guard
npx skills add amElnagdy/guard-skills --skill docs-guard
npx skills add amElnagdy/guard-skills --skill wp-guard
npx skills add amElnagdy/guard-skills --skill woo-guard

# 指定 Agent / 全局安装
npx skills add amElnagdy/guard-skills --skill clean-code-guard --agent codex
npx skills add amElnagdy/guard-skills --skill '*' --agent cursor
npx skills add amElnagdy/guard-skills --global

# 技能按复制安装，上游有更新时手动刷新
npx skills update
npx skills update clean-code-guard --global
```

自检结构（在仓库目录执行，可列出全部技能与引用）：

```bash
npx skills add . --list --full-depth
```

## 怎么用

在 Agent 产出改动后，显式点名对应守卫（符号即 `$<skill-name>`）：

```text
Use $clean-code-guard on the diff you just produced.
Use $test-guard on the tests you just wrote.
Use $docs-guard on this README update before we ship it.
Use $wp-guard on this WordPress plugin change.
Use $woo-guard on this WooCommerce checkout change.
```

只有在确实想让约束在写作时就生效，才用在前置：

```text
Use $wp-guard while implementing this REST endpoint, then self-check before delivery.
```

- 跨层改动可以连用：WooCommerce 改动先 `$woo-guard` 再 `$wp-guard`；守卫给出「不建议合并」时按其逐条规则修复后再复查
- 安装后若 Agent 没发现技能，重开一个会话或核对技能目录

## 注意事项

- **是「建议」不是「强制」**：守卫只在被调用时生效，模型可能不按清单走；真正的卡点仍靠 lint / 测试 / CI / 安全扫描。
- **不要当通用规则书用**：五个守卫分工很窄，`wp-guard` / `woo-guard` 仅适用于 WordPress / WooCommerce 栈。
- **纯文档内容**：无脚本、无网络、无依赖；引用来源见各 `references/sources.md`。
- **更新需手动**：技能以复制方式安装，`npx skills update` 或重跑 `add` 才能拿到新版；仓库默认分支是 `master`。
- **维护状态**：2026-06-06 创建、最后推送 2026-11-24，1.3k star，单作者维护。
