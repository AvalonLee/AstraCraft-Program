---
record_type: entry-record
id: creatorhub
name_zh: "CreatorHub 11 平台 AI 创作与矩阵运营工作台"
name_en: "CreatorHub — Local-First Multi-Platform AI Creation & Matrix Workbench"
summary_zh: "本地优先的 11 平台 AI 创作与矩阵运营工作台：覆盖抖音 / 小红书 / RedNote / 快手 / 视频号 / 哔哩哔哩 / TikTok / Instagram / X / Facebook / YouTube，打通推荐流采集、增长预警、三层文案提取与 AI 拆解、节点式生图生视频无限画布、跨平台错峰矩阵群发，内置流式 AI 助手与只读 MCP Server，数据全留本机。"
summary_en: "Local-first workbench for 11 platforms (Douyin, Xiaohongshu, RedNote, Kuaishou, Bilibili, TikTok, Instagram, X, YouTube): collection, growth alerts, AI breakdown, node-based canvas, read-only MCP."
category: research-intel
mode: deploy
tags: [social-media, web-crawler, mcp, ai-agent, short-video]
languages: [python, javascript]
doc_languages: [zh]
license: LicenseRef-CreatorHub-Source-Available-NC
homepage: https://3441293738.github.io/creatorhub/
repo: https://github.com/3441293738/creatorhub
tier: standard
metrics:
  stars: 5024
  pushed_at: "2026-12-13T14:08:32Z"
  checked_at: "2026-12-13"
  archived: false
aliases: [creatorhub, CreatorHub]
related: [mediacrawler, sherlock]
risk_notes: "协议是自定义「源码公开（Source-Available）非商业许可」，不是 OSI 开源：个人学习 / 研究 / 非商业日常内容管理可免费下载、运行、本地修改；企业、机构、工作室、MCN、代运营等商业场景或内部生产环境使用不收授权费，但须先联系作者取得书面确认（GitHub Issue、邮件或 README 公示微信），确认范围仅限内部自用、不可转让转授权。明确禁止：出售 / 付费分发 / 打包倒卖、去版权换皮套壳后分发、封装为商业 SaaS 或付费代管接口、冒用作者名义宣传。平台口径需与资产核对：README 徽章写「Windows x64 | macOS | Linux」，但 v0.12.0 的 Release 资产仍只有 Windows x64 安装包与增量包，macOS / Linux 实际只能源码运行（Python 3.10+ 与桌面环境）。平台能力依赖浏览器自动化与真实登录态，风控或页面改版会导致采集 / 发布失效，账号风险自担；视频号读取他人内容与下载需先在设置里连接本机已登录的桌面微信；TikTok 仅支持单视频发布、不支持图文与直播；AdsPower 指纹浏览器托管需自备第三方账号（按其条款计费）；飞书 / 钉钉 / Bark / Telegram / Webhook 推送需各自凭据；本地 MCP Server 为只读，发布等写入动作仍需在面板内操作；使用时须遵守各平台条款与所在地法律，尊重内容版权与个人隐私。"
added_at: "2026-11-16"
updated_at: "2026-12-13"
---

# CreatorHub 11 平台 AI 创作与矩阵运营工作台

> 采集 → 拆解 → 二创 → 矩阵群发，一条链路跑在自己的机器上。上游：[3441293738/creatorhub](https://github.com/3441293738/creatorhub) · 许可证：源码公开非商业许可 · 使用指南：[guide](https://3441293738.github.io/creatorhub/guide/)

## 这是什么

CreatorHub 是本地优先的**多平台 AI 创作与矩阵运营工作台**，用一套 Web 面板把十一个平台的账号、采集、监控、拆解、二创、群发与互动串成一条链路。相比 2026-11 收录时的「五平台内容管理面板」，它已扩展为「采集 → 洞察 → 二创 → 分发」的完整工作流。

| 模块 | 核心能力 |
|---|---|
| 采集与选题 | 11 平台关键词采集、首页个性化推荐流采集与选题去重、无水印视频 / 图集 / 原图与命令行下载 |
| 监控与增长预警 | 主页作品 / 评论 / 弹幕秒级监控、播放量与点赞量滑动窗口增长监控与预警、飞书 / 钉钉 / Bark / Telegram / Webhook 推送 |
| 文案提取与拆解 | 字幕直读 / ASR 语音转写 / 视觉 OCR 三层流水线，融合高赞评论输出结构化拆解，导出 TXT / SRT / Markdown / Excel |
| AI 二创与无限画布 | 节点式 AI 生图生视频无限画布（接入即梦 Seedance / 海螺 H3 / 可灵 / 中转网关）、角色与场景资产库、爆款结构复刻、FFmpeg GPU 编译与剪映草稿导出 |
| 矩阵群发与互动 | 11 平台一键 / 错峰矩阵群发、本地与平台双草稿箱、自定义封面、全平台聚合私信、自动评论先审后发 |
| 环境隔离与 AI | 独立 Profile、代理池、AdsPower 指纹浏览器免扫码托管、可配置风控中心、流式 AI 助手与本地只读 MCP Server |

平台覆盖：抖音、小红书、海外小红书（RedNote，四域名隔离）、快手、视频号、哔哩哔哩、TikTok、Instagram、X（Twitter）、Facebook、YouTube。技术栈为 Python + FastAPI + SQLite，浏览器侧走系统 Chrome/CDP 或隔离浏览器回退；账号登录态、数据库与媒体文件全部留在本机。

## 怎么部署运行

```bash
# 方式一：Windows 10/11 x64 安装包（推荐，无需装 Python）
#   从 https://github.com/3441293738/creatorhub/releases/latest
#   下载 CreatorHub-Setup-<版本>-windows-x64.exe，双击安装后用快捷方式启动
#   增量更新：CreatorHub-Delta-<旧版本>-to-<新版本>-windows-x64.zip

# 方式二：源码运行（macOS / Linux / 开发者，需 Python 3.10+ 与桌面环境）
git clone https://github.com/3441293738/creatorhub.git
cd creatorhub

# macOS / Linux
chmod +x start.sh && ./start.sh

# Windows（PowerShell / cmd）
.\start.cmd
```

首次运行会自动创建虚拟环境、安装 Python 依赖、下载浏览器组件并生成 `config.yaml`，随后打开 `http://127.0.0.1:8000`。安装与首次启动需保持联网。在线预览站只展示脱敏示例数据，真实登录、采集、二创与发布必须在本地运行。

## 怎么用

1. **接账号**：面板里按平台扫码登录，登录态存本地；多账号用独立 Profile / 代理池，或交给 AdsPower 指纹浏览器托管避免互踢。
2. **选题与采集**：按关键词或首页推荐流采集，先做选题去重，再把素材批量下载归档。
3. **盯增长**：对目标主页建监控任务（作品 / 评论 / 弹幕），设播放量与点赞量增长阈值，接通知渠道收预警。
4. **拆解与二创**：跑三层文案提取拿到字幕与结构化拆解，进无限画布做生图生视频与爆款结构复刻，需要时导出剪映草稿继续精修。
5. **矩阵分发**：排错峰矩阵群发，先存本地或平台草稿，自动评论走先审后发；私信在聚合面板统一处理。
6. **给 Agent 用**：开本地只读 MCP Server，让 Agent 读取账号、内容与监控数据做分析与选题建议（写入动作仍回面板）。

## 注意事项

- **不是开源协议**：源码公开但非商业许可，商业场景（含企业内生产环境）虽不收授权费，却必须先取得作者书面确认；出售、付费分发、套壳分发、商业 SaaS 封装均被禁止。
- **平台口径要与资产对账**：README 徽章声称支持 Windows / macOS / Linux，但 Release 里始终只有 Windows x64 安装包，macOS / Linux 实际走源码运行。
- **平台风控与合规**：采集、群发与互动都依赖浏览器自动化与真实登录态，页面改版或风控会导致失效，账号受限风险自担；须遵守各平台条款与当地法律。
- **平台能力有边界**：视频号读取他人内容与下载需先连本机桌面微信；TikTok 只支持单视频发布，不支持图文与直播。
- **第三方依赖自备**：AdsPower 指纹浏览器、各通知渠道（飞书 / 钉钉 / Bark / Telegram / Webhook）、即梦 / 海螺 / 可灵等生成服务都要自备账号与额度。
- **数据与备份**：默认数据在 `data/`（`creatorhub.db`、`media/`、`profiles/`），Windows 安装版用户数据在 `%LOCALAPPDATA%/CreatorHub/user-data/`；升级前备份 `config.yaml` 与 `data/`。
- **维护状态**：高频更新（最新 v0.12.0，2026-12-11 发布），功能与界面变动较快。
