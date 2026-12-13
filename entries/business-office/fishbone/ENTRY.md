---
record_type: entry-record
id: fishbone
name_zh: "FishBone 个人开发者多项目管理工作台"
name_en: "FishBone — Multi-Project Workbench for Solo Developers"
summary_zh: "给个人开发者用的多项目管理工作台（Electron + React + SQLite）：项目、灵感、需求、BUG、版本迭代与 Obsidian 知识库收进同一个桌面窗口，并通过本地 MCP 端点把项目数据开放给 Claude Code / Codex / Cursor 等 Agent，数据不经过任何服务端。"
summary_en: "A desktop multi-project workbench for solo developers: projects, ideas, requirements, bugs, releases and an Obsidian vault in one window, with a local MCP endpoint for coding agents."
category: business-office
mode: deploy
tags: [office, project-management, mcp, ai-agent]
languages: [typescript]
doc_languages: [zh]
license: LicenseRef-FishBone-Non-Commercial-1.0
homepage: https://github.com/taokoplay/FishBone
repo: https://github.com/taokoplay/FishBone
tier: watch
metrics:
  stars: 24
  pushed_at: "2026-12-13T08:31:01Z"
  checked_at: "2026-12-13"
  archived: false
related: [codex-taskboard, plane]
aliases: [FishBone, fishbone, 鱼骨头]
added_at: "2026-12-13"
updated_at: "2026-12-13"
risk_notes: "非商业许可（FishBone Non-Commercial License v1.0，源码可见但非 OSI 开源）：个人学习 / 研究 / 教学与非商业项目可免费使用、修改与分发，须完整保留协议与版权声明；在公司团队日常经营、生产交付、收费产品或服务、SaaS / 托管 / 外包交付、商业衍生产品中使用，均须事先取得作者书面授权（83125654@qq.com），协议不授予商标与专利许可（FishBone 名称与标识不在授权范围）。平台完整性未对齐：macOS 安装包未签名，首次打开需右键或 xattr -dr com.apple.quarantine；Linux AppImage 上游标注「已配置目标，未在本仓库验证」。MCP 侧需注意权限收紧：端点只监听 127.0.0.1 且要 Bearer 令牌，「允许写入」默认关闭，收录提议先走右上角确认浮窗（默认 5 秒倒计时自动确认，可调或关闭），删除类操作移入 Vault 的 .trash，知识库权限可按文件 / 文件夹加禁止读写锁；双击开启自动确认前先确认信任来源。项目 2026-11-27 创建、★24，社区极小、属早期项目，接口与目录结构仍会变。"
---

# FishBone 个人开发者多项目管理工作台

> 把项目、需求、BUG、灵感、版本与 Obsidian 知识库收进一个窗口，并留一个 MCP 入口给 Agent。上游：[taokoplay/FishBone](https://github.com/taokoplay/FishBone) · 许可证：FishBone 非商业许可

## 这是什么

FishBone 是给**个人开发者**用的多项目管理工作台，Electron 39 + React 19 + better-sqlite3 打包成桌面应用。它解决的是「项目一多就散」的问题：需求、BUG、灵感、版本迭代与知识库原本散在多个工具里，这里合成一个本地应用，数据落在本机 SQLite 与自己的 Obsidian Vault。

- **多项目工作台**：项目按分类归档，可配图标、简介与支持设备；项目文件夹带 `.fishbone/project.json` 标识，丢失或不完整时能检测修复
- **灵感池**：随手记 + 月历 + 标签筛选，状态分存储中 / 已采纳 / 已放弃，未归属的留在全局池，可一键收进项目并转成需求（保留溯源）
- **需求与 BUG**：同一套表格与右侧抽屉，字段覆盖来源、优先级 / 严重程度、状态、分类、标签、版本、关联灵感与附件，分页 / 排序 / 筛选在数据层完成
- **版本迭代**：正式版 / 内测 / 公测双通道，测试包按正式版分组可拖拽排序，发布记录关联需求与 BUG 并生成三段式更新说明
- **知识库**：直接绑定 Obsidian Vault，Markdown 预览编辑、`[[双链]]`、标题导航、图片视频放大、HTML / PDF / Office 只读预览；文件仍归你，FishBone 只读不搬
- **MCP / Agent**：本地 HTTP 端点（Streamable HTTP，仅监听 `127.0.0.1` + Bearer 令牌），Claude Code / Codex / Cursor / DSH 等共用同一个 URL，不必各自拉起进程
- **本地优先**：SQLite、项目文件夹、Vault 都在本机，不经过任何服务端；安装包自带运行时，终端用户无需 Node 或数据库

## 怎么部署运行

```bash
# 从 Releases 取对应安装包（自带 Electron 运行时与 SQLite，无需 Node / 数据库）
#   https://github.com/taokoplay/FishBone/releases/latest
#   macOS  : FishBone-<版本>-arm64.dmg / FishBone-<版本>.dmg（Intel）
#   Windows: FishBone-<版本>-x64-setup.exe（NSIS）/ -x64-portable.exe / -win.zip
#   Linux  : FishBone-<版本>.AppImage（上游标注未验证）

# macOS 安装包未签名，首次打开：
xattr -dr com.apple.quarantine /Applications/FishBone.app
```

开启 MCP 端点后在客户端配置（设置 → MCP 生成令牌；端口与开关存于 `~/Library/Application Support/FishBone/mcp.json`）：

```json
{
  "mcpServers": {
    "fishbone": {
      "type": "http",
      "url": "http://127.0.0.1:47821/mcp",
      "headers": { "Authorization": "Bearer <设置页生成的令牌>" }
    }
  }
}
```

## 怎么用

1. 装好后先建项目，按分类与支持设备归档；项目文件夹交给 FishBone 管理（`.fishbone/project.json`）。
2. 灵感随手记进全局池，评估后一键收进项目或转成需求。
3. 需求与 BUG 用同一套表格管理，靠来源 / 优先级 / 版本字段串起来；版本迭代里维护正式 / 内测 / 公测通道并把需求与 BUG 归进版本。
4. 知识库绑定自己的 Obsidian Vault，直接在 Vault 目录读写；`⌘K` 全局搜索覆盖文档、需求、BUG 与版本。
5. 接 Agent：设置 → MCP 开启服务、生成令牌，按需打开「允许写入」；Agent 用「项目 + 相对路径」定位知识库文件，删除进 `.trash`。
6. 收紧权限：设置 → 集成 → 知识库权限里按文件 / 文件夹加「禁止读取」「禁止写入」两把锁（文件夹锁继承到子项，只约束 MCP）。

## 注意事项

- **非商业许可**：个人与非商业项目免费，公司 / 团队经营、生产交付、收费服务、SaaS 或外包交付都要先拿书面授权；协议不授予商标与专利许可。
- **平台完整度不一致**：macOS 包未签名需手动去 quarantine；Linux AppImage 上游自述「未在本仓库验证」，生产用别押在 Linux 上。
- **MCP 写入与自动确认要收紧**：「允许写入」默认关；收录提议的确认浮窗默认 5 秒倒计时自动确认，建议按需延长或关掉自动确认，避免 Agent 未经复核就落库。
- **社区极小**：2026-11-27 创建、★24，属早期项目，遇到问题基本只能自己看源码或提 Issue。
- **数据归属清楚**：SQLite 与 Vault 都在本机，卸载前自行备份；知识库只读不搬，不会复制你的笔记。
