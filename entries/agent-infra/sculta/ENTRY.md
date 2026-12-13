---
record_type: entry-record
id: sculta
name_zh: "Sculta 面向 Agent 的纯 Rust 无头 3D 建模引擎"
name_en: "Sculta — Pure-Rust Headless 3D Modeling Engine for AI Agents"
summary_zh: "纯 Rust 无头 3D 实体建模引擎（原生约 1.7 MB / WASM 约 0.8 MB），定位为 headless Blender 的轻量替代：声明式 Sculta-Pipe 管道语言配语义选择器，严格水密流形布尔、B-rep STEP 与 GLB / 3MF / STL 导出，零 GPU 四视图 PNG 与矢量工程蓝图，另带 MCP 服务与 CLI。"
summary_en: "Pure-Rust headless 3D modeling engine (~1.7 MB native / ~0.8 MB WASM): declarative pipe language, strict watertight booleans, B-rep STEP and GLB export, zero-GPU renders, plus MCP server and CLI."
category: agent-infra
mode: connect
tags: [3d-modeling, cad, mcp, cli, ai-agent]
languages: [rust, javascript]
doc_languages: [en]
license: GPL-3.0
homepage: https://github.com/wrong-nebula/sculta
repo: https://github.com/wrong-nebula/sculta
tier: watch
metrics:
  stars: 22310
  pushed_at: "2026-12-13T12:46:48Z"
  checked_at: "2026-12-13"
  archived: false
related: [gamefactory-3a, lightpanda]
aliases: [Sculta, sculta-3d, forma, Forma]
added_at: "2026-12-13"
updated_at: "2026-12-13"
risk_notes: "GPL-3.0-or-later（v0.4.2 起从 Apache 改为 GPL）：修改后分发须开源；以 GPL 而非 AGPL 授权，纯网络调用不触发额外义务，但把改动版嵌进闭源分发前须先看协议。项目 2026-12-02 才创建（收录时约 11 天）、当前 v0.4.6、pre-1.0 且发版频繁，语言特性与格式矩阵仍会变。README 的性能主张（冷启动 GLB 导出快 77–89 倍、完成 token 少 3.49 倍、通过率 95.5–100%、内存省 16–36 倍）均为上游自测、未独立复现，建议以小样件先对照自己的流水线。预编译原生二进制目前只见 Linux x86_64 / aarch64 musl 与 sandbox zip，macOS / Windows 需自行 cargo 构建或改走 npm WASM。仓库近期由 Forma 改名 Sculta：release 资产仍名 forma-*、README 写的 sculta-sandbox-linux-x86_64.zip 与实际资产名不符，检索时按 forma 一并找。WASM 版能力小于原生：不支持本地文件系统 load() 与 sculta inspect。内建 strict 模式下布尔运算若依赖工具位移会以 SCULTA_BOOLEAN_APPROXIMATE 退出（exit 3）且不写产物，需 --no-strict 检查后回滚或换干净快照。.blend 导出依赖可选本地 Blender bridge。上游 docs/agent-setup.md 会指导改写 ~/.claude.json、~/.cursor/mcp.json、~/.codex/config.toml 等客户端配置，执行前须逐条确认。"
---

# Sculta 面向 Agent 的纯 Rust 无头 3D 建模引擎

> 用约 1.7 MB 的单二进制替掉 953 MB 的 headless Blender + bpy 脚本。上游：[wrong-nebula/sculta](https://github.com/wrong-nebula/sculta) · 许可证：GPL-3.0

## 这是什么

Sculta 是 wrong-nebula 开源的**无头 3D 实体建模引擎**，用纯 Rust 写核心，明确对标「让 Agent 生成 3D 模型」这一场景下的 headless Blender：不装桌面全家桶、不写脆弱的 `bpy` 脚本，改用一个紧凑的声明式管道语言 + 严格几何校验 + 内建零 GPU 渲染。

- **声明式 `Sculta-Pipe` 语言**：图元与算子用管道串联（`box | bevel | shell | cut`），选择器是语义的（`vertical`、`top_rim`、`top`、`sides`），不用记整数顶点索引
- **严格水密几何**：双精度多面体网格内核、BVH 局部化布尔、共面简化、保持环的倒角、Catmull-Clark 细分，另提供 `pipe` / `loft` / 螺旋 `thread` / `sweep` / `text3d` / 线性与径向阵列
- **几何事实查询与工艺排查**：`features(part)` 抽平面 / 孔 / 凸台 / 对称性 / 壁厚分位，`clearance(a,b)` 三维间隙、`section(part,z)` 二维截面、`sculta lint` 做确定性的装配接触图（相交 / 接触 / 近隙 / 分离）
- **零 GPU 出图**：内建四视图（`quad`）或单视图 studio PNG（约 20–75 KB / 约 2.8 ms），另有带尺寸标注的 1200×900 矢量 SVG 工程蓝图（`sculta draw`）
- **格式覆盖**：导入 `.glb` / `.obj` / `.stl` 与 QEM 减面；导出 `.glb`（PBR + LSCM UV）、解析式 B-Rep ISO 10303-21 `.step` AP214、`.3mf` / `.stl` / `.obj` / `.svg` / `.png`，以及导出专用的 `.blend`（走可选 Blender bridge）
- **三种接入面**：`sculta` CLI、`sculta-mcp` 四工具 MCP 服务（`eval` / `inspect` / `tx` / `export`）、`sculta-3d` npm 包的 WASM 库；另有可选的 `sculta-server` HTTP worker crate

项目 2026-12-02 创建，目前 v0.4.6（2026-12-07 发版），已有 6 个 release。

## 怎么接入

```bash
# 路线一：零安装走 npm WASM（macOS / Linux / Windows 通用，需 Node ≥ 18）
npx -y sculta-3d --version
npx -y sculta-3d eval --strict --out flange.glb --render flange.png --draw flange.svg <<'EOF'
flange = box(4, 2, 0.4) | cut(cyl(0.5, 1))
EOF

# 路线二：原生 Rust 二进制（约 1.7 MB，支持本地文件 load() 与 sculta inspect）
git clone https://github.com/wrong-nebula/sculta.git
cd sculta && cargo build --release
./target/release/sculta eval --strict --out flange.glb <<'EOF'
flange = box(4, 2, 0.4) | cut(cyl(0.5, 1))
EOF

# Linux 可直接用 release 静态 musl 二进制（x86_64 / aarch64），无需工具链
```

MCP 客户端配置（Claude Code / Codex / Cursor 等通用 stdio 写法）：

```json
{
  "mcpServers": {
    "sculta": {
      "command": "npx",
      "args": ["-y", "-p", "sculta-3d", "sculta-mcp"]
    }
  }
}
```

作为库调用（JavaScript / TypeScript，ESM + WASM）：

```js
import { evalPipe, exportMesh, renderPng } from "sculta-3d";

const obs = await evalPipe(`flange = box(4, 2, 0.4) | cut(cyl(0.5, 1))`, { strict: true });
const glb = await exportMesh(`flange = box(4, 2, 0.4) | cut(cyl(0.5, 1))`, "glb");
const png = await renderPng(`flange = box(4, 2, 0.4) | cut(cyl(0.5, 1))`, 512);
```

也可以把整件事交给编码 Agent：让它拉取并执行上游 runbook
`https://raw.githubusercontent.com/wrong-nebula/sculta/main/docs/agent-setup.md`，
按提示选安装形态（npm WASM / 原生构建）、接入面（MCP / CLI / 两者）与默认单位（`mm` 或 `m`）。

## 怎么用

1. **先要语言速查**：`sculta spec` 输出约 485 token 的语言参考，比读整套文档便宜。
2. **建模**：用管道从图元搭件，靠语义选择器定位边面；要复用就存快照（`tx`），布尔失败可回滚。
3. **自检**：`sculta inspect part.stl` 看几何事实与不变量，`sculta lint --json script.sculta` 跑工艺接触图，干净时零 token 输出。
4. **出图**：`sculta render --out preview.png` 拿四视图，`sculta draw --out blueprint.svg` 拿带尺寸矢量蓝图。
5. **交付**：按需要 `--out model.glb` / `.step` / `.3mf`；STEP 走解析式 B-Rep，工程侧可直接读面类型。
6. **接 Agent**：MCP 模式下让模型「建模 → 渲染 → 看图 → 改件」闭环，四工具 schema 约 900 token。
7. **跨引擎**：上游给了一组同作者的配套引擎（Hullyeah 碰撞体 / BoneDry 绑定动画 / Jolteon 光照渲染），可用 `achieve` 目标规划器串成一条产线。

## 注意事项

- **协议是 GPL-3.0**（v0.4.2 起从 Apache 改过来）：修改后分发需开源；网络调用本身不触发 AGPL 式义务，但闭源嵌入前先评估。
- **非常新**：2026-12-02 创建、11 天即 22k star、v0.4.6、pre-1.0，接口与格式矩阵仍在快速变动，锁定版本使用。
- **性能数据是上游自测**：77–89 倍加速、token 少 3.49 倍、通过率 95.5–100%、内存省 16–36 倍均未独立复现，接入前用自己的一两个零件对照 Blender 跑一遍。
- **平台差异**：release 页只提供 Linux x86_64 / aarch64 的静态 musl 二进制与 sandbox zip；macOS / Windows 需自行 `cargo build --release` 或走 npm WASM。
- **改名遗留**：仓库从 Forma 改名为 Sculta，release 资产仍叫 `forma-*`，README 提到的 `sculta-sandbox-linux-x86_64.zip` 实际资产名不符——找下载件时按 `forma` 检索。
- **WASM ≠ 原生**：WASM 版不支持本地文件系统 `load()` 与 `sculta inspect`，需要读本地网格就上原生构建。
- **严格模式会硬失败**：布尔运算若依赖工具位移，strict 模式以 `SCULTA_BOOLEAN_APPROXIMATE` 退出（exit 3）且不写产物；用 `--no-strict` 检查结果后回滚该步或恢复干净快照，别为过测试而放宽校验。
- **`.blend` 导出需要本机 Blender**：走可选 bridge，纯 Agent 环境下可不装。
- **上手脚本会改客户端配置**：上游 `docs/agent-setup.md` 会指导编辑 `~/.claude.json` / `~/.cursor/mcp.json` / `~/.codex/config.toml`，按其自身规则也要先征得你同意再动手。
