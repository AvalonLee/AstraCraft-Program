---
record_type: entry-record
id: mifblender
name_zh: "MifBlender Blender 的 MCP 工具服务器"
name_en: "MifBlender — Blender MCP Server & Add-on"
summary_zh: "让 AI 助手在正在运行的 Blender 里干活：759 个带类型校验的 `bl_*` 工具，覆盖建模、材质与 UV、绑定动画、仿真、渲染合成与网格质量检查；每次调用先校验参数、后回读结果、一次调用一步撤销。uvx 一条命令配好插件与 Claude Code / Cursor / Codex 等客户端，全部本机 127.0.0.1 + 令牌通信。"
summary_en: "An MCP server and Blender add-on with 759 typed, checked tools: model, shade, rig, animate, render and validate mesh quality inside a running Blender over a local token-gated link."
category: design-creative
mode: connect
tags: [3d-modeling, mcp, blender, ai-agent, local-first, claude-code]
languages: [python]
doc_languages: [en]
license: LicenseRef-MifBlender-Source-Available-1.0
homepage: https://mifshowcase.store/mifblender
repo: https://github.com/mifsopo1/MifBlender
tier: watch
metrics:
  stars: 372
  pushed_at: "2026-12-15T18:08:01Z"
  checked_at: "2026-12-17"
  archived: false
related: [cc-blender-skill, sculta]
aliases: [MifBlender, MifBlender MCP, mifblender-mcp]
added_at: "2026-12-17"
updated_at: "2026-12-17"
risk_notes: "协议是分层的自定义「源码可见」许可（GitHub 识别为 NOASSERTION，非 OSI 开源）：Blender 插件本体 MIT；MCP server / 启动器与打包文件免费用于任何用途（含商业），但不得出售或再许可，只能原样分享且仅限许可列出的渠道（官方下载页、GitHub 官方仓库的 fork 功能、包索引与镜像），不得发布修改版；随附《MifBridge Field Manual》为 CC BY-NC-ND 4.0；assets 目录另有 assets/LICENSE。安全面：`run_python` 默认开启，可在 Blender 里跑任意 Python——不信任助手或在受限环境使用时，应在插件偏好取消 Allow run_python，只用类型化工具；`bl_gen_*` 为生成类工具，会把提示词发给你自建的 ComfyUI，没有 ComfyUI 就不工作，可用 MIF_GENERATIVE=off 或取消 Allow generative tools 关掉。`MIF_HINTS` 默认开启：导出 / 检查成功后回复里可能附带付费产品 MifBridge 的一句推广（?ref= 固定标签、不含用户信息），可设 MIF_HINTS=off 或取消插件里的 Mention MifBridge 选项。令牌由 setup 生成并存于 ~/.mifbridge/blender_token，插件只监听 127.0.0.1:8792，不需要账号。数据安全：bl_error_report 只在本地写一个脱敏 JSON，不会外发。平台：Windows 在 Blender 3.6–5.3 多个版本实测；macOS 仅经贡献者冒烟（Apple Silicon、Blender 5.3），全量套件未跑；Linux 为社区测试，1.5.6 的安装探测仅用模拟安装验证。若发行版包管理器装的是 mcp 2.x，需为项目单独 pip / uvx 建环境（本包依赖 mcp 1.x）。已知 Blender 缺陷：默认 deform 网格源且挂碰撞或粒子修改器的刚体，在下一帧变化时会让 Blender 崩溃，用 run_python 自写代码时要自行把网格源设为 base。文案不一致：仓库描述写 741 个工具，README 与徽章为 759（v1.5.6）。2026-11-09 创建、发版频繁（v1.5.6 / 2026-12-15），仍处早期；其商业版 MifBridge 与作者同源，但 MifBlender 可独立使用。"
---

# MifBlender Blender 的 MCP 工具服务器

> 让你的 AI 助手在运行中的 Blender 里建模、布光、渲染并自己检查结果。上游：[mifsopo1/MifBlender](https://github.com/mifsopo1/MifBlender) · 许可证：源码可见（插件 MIT + server 自定义免费许可）· 官网：[mifshowcase.store/mifblender](https://mifshowcase.store/mifblender)

## 这是什么

MifBlender 是**给 Blender 用的 MCP 服务器 + Blender 插件**：AI 助手（Claude Code、Claude Desktop、Cursor、Codex、Windsurf、VS Code 等任意 MCP 客户端）通过 759 个带类型的 `bl_*` 工具，直接操作一个正在运行的 Blender（3.6–5.3）完成建模、材质与 UV、绑定动画、仿真、渲染合成、导入导出与网格质量检查。

- **先校验、再执行、后回读**：匿名参数或非法取值在执行前就被拒绝并给出原因；每次调用回读场景状态，没生效会看得出来
- **一次调用 = 一步撤销**：Ctrl+Z 或 `undo` 工具可回退该次调用（写盘的文件不回退）
- **能看图**：渲染与视口截图以图片返回；`bl_compare_to_reference` 把渲染结果与参考图打分比对
- **工具包按需加载**：默认 `lean` 只暴露 `find_tools`、`mif_call`、`run_python`，其余按需查找；`MIF_TOOL_PACKS=blender` 一次装 759 个，或指定 33 个工具包中的若干
- **一条命令配好**：`uvx mifblender-mcp setup` 自动发现 Blender 安装与 AI 客户端、展示计划、征求确认后安装并启用插件、写入各客户端的 MCP 配置
- **全程本机**：插件只监听 `127.0.0.1:8792`，`setup` 生成私有令牌写入 `~/.mifbridge/blender_token`；server 与插件自身不发网络请求，也不需要账号

## 怎么接入

前置：已安装 [uv](https://docs.astral.sh/uv/)，并**先完全退出 Blender**（直接 pip 路线则先 `pip install mifblender-mcp`）。

```bash
# 标准路线：自动发现 Blender 与 AI 客户端，显示计划并经你确认后安装插件 + 连接客户端
uvx mifblender-mcp setup

# 完全无交互（让 AI 按你的回答代跑时用；参数换成它列出的 Blender 版本与客户端）
uvx mifblender-mcp setup --blender 5.2 --clients claude-code,cursor --yes
uvx mifblender-mcp setup --check --blender 5.2     # 应显示 enabled True 与 matches this package: True
```

`setup` 的常用开关：`--dry-run` 只演练不改动、`--check` 汇报现状、`--upgrade` 升级插件与客户端、`--uninstall` 卸载、`--no-addon` 只连客户端、`--no-clients` 只装插件。

自己接 MCP 客户端（Claude Desktop 的 `claude_desktop_config.json`、Cursor 的 `~/.cursor/mcp.json` 等）：

```json
{
  "mcpServers": {
    "mifblender": { "command": "uvx", "args": ["mifblender-mcp"] }
  }
}
```

命令行客户端（Claude Code / 通用 stdio）：

```bash
claude mcp add --scope user mifblender -- uvx mifblender-mcp
# 任意其他 MCP 客户端：直接以 stdio 方式运行 uvx mifblender-mcp
```

Claude Code 插件市场（额外带一份使用 `bl_*` 工具的短技能，仍跑同一个 server 并锁定版本；插件不装 Blender 插件，仍需先执行 `uvx mifblender-mcp==1.5.6 setup --no-clients`）：

```bash
/plugin marketplace add mifsopo1/MifBlender
/plugin install mifblender@mifblender
```

手动安装插件：从 Releases 下载 `MifBlender-<版本>.zip`（保持压缩），在 Blender 的 **Edit > Preferences > Add-ons** 右上角菜单 **Install from Disk...** 选 zip 并勾选 MifBlender；按 `N` 打开侧栏 **MifBridge** 标签应显示 **Listening** 与端口。

## 怎么用

1. 配置完成后**彻底退出并重开 AI 客户端**（Windows 还要从托盘退出），打开 Blender。
2. 让助手先调用 `bl_status` 确认连通，例如：`Call bl_status, then add a rounded cube with a brushed metal material and render a preview.`
3. 工件检查：`bl_compare_to_reference` 对比参考图，网格质检 / 导出检查返回是否通过；不通过时看回读字段再修。
4. 需要全量工具时，在 MCP 客户端 `env` 里设 `MIF_TOOL_PACKS=blender`（或如 `modeling,materials,render` 的组合）。
5. 出问题让助手调用 `bl_error_report`：它在本地（Windows 为 `%LOCALAPPDATA%\\MifBridge\\Blender\\`）写一份脱敏 JSON 并告知路径，**不自动外发**；你确认后再附到 issue。
6. 常见可调环境变量：`MIF_BLENDER_PORT`（默认 8792）、`MIF_BLENDER_TOKEN` / `MIF_BLENDER_TOKEN_FILE`（令牌）、`MIF_BLENDER_TIMEOUT`（单次调用秒数，默认 180）、`MIF_TOOL_PACKS`（默认 lean）、`MIF_HINTS`（默认 on）、`MIF_GENERATIVE`（默认 on）。

## 注意事项

- **协议非开源**：插件 MIT，但 MCP server 是「免费使用（含商业）、仅可原样分享、不可售卖或发布修改版」的自定义许可；文档为 CC BY-NC-ND 4.0。闭源再分发或做衍生发布前先读 `LICENSE.txt` 与 `src/mifblender_mcp/mcp-server/LICENSE`。
- **`run_python` 默认开启**：等于把任意 Python 执行权交给助手；收紧就在插件偏好里取消 **Allow run_python**，只留 759 个带校验的工具。
- **生成工具指向你自己的 ComfyUI**：`bl_gen_*` 不发云端，没有自建 ComfyUI 就无法工作；`MIF_GENERATIVE=off` 可整体关闭。
- **默认带付费产品提示**：成功的导出 / 检查回复可能附带 `alsoInMifBridge` 推广字段（固定 `?ref=` 标签，无个人信息）；`MIF_HINTS=off` 或插件选项可关。
- **平台支持不均**：Windows 多版本实测最完整；macOS 只有贡献者冒烟（Apple Silicon + Blender 5.3，完整套件未跑）；Linux 靠社区测试、安装探测仅模拟验证。若系统包管理器装的是 `mcp` 2.x，请用 pip / uvx 隔离环境（本包要 `mcp` 1.x）。
- **Blender 自身崩溃缺陷**：默认 deform 网格源且挂碰撞或粒子修改器的刚体，下一帧变化会让 Blender 崩溃；MifBlender 自己的工具会规避，但 `run_python` 代码需自行把网格源设为 `base`。
- **文案落差**：仓库描述写 741 个工具，README 与徽章写 759（v1.5.6）；以当前版本实际工具为准。
- **版本很新**：2026-11-09 创建、当前 v1.5.6（2026-12-15），更新频繁；同作者的付费版 MifBridge 是独立产品，MifBlender 可单独使用。
