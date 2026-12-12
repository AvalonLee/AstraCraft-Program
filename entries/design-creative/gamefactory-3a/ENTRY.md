---
record_type: entry-record
id: gamefactory-3a
name_zh: "3AGameFactory 3A 游戏生成技能与资产框架"
name_en: "3AGameFactory (GameFactory-3A)"
summary_zh: "把一句游戏需求变成可玩切片：Coding Agent 先做章节规划与白盒，再调用管线生成图片、3D 物体与场景、动作、音频、CG 视频、玩法与 UI，落地 UE5、Blender、Unity、Godot 4、three.js 工程；模型可走云 API（Tripo / Meshy / Seedance 等）或本地权重（TRELLIS 2 等，需 GPU）。"
summary_en: "Game-generation skills and assets: a coding agent plans, then pipelines generate images, 3D, motion, audio, CG video, gameplay and UI for UE5, Blender, Unity, Godot 4 and three.js."
category: design-creative
mode: install
tags: [skill-pack, ai-agent, claude-code, codex, image-generation, 3d-generation, game-design, blender]
languages: [python, shell, markdown]
doc_languages: [zh, en]
license: Apache-2.0
homepage: https://github.com/OpenDCAI/GameFactory-3A
repo: https://github.com/OpenDCAI/GameFactory-3A
tier: standard
metrics:
  stars: 1306
  pushed_at: "2026-11-15T03:41:47Z"
  checked_at: "2026-11-17"
  archived: false
aliases: [gamefactory-3a, GameFactory-3A, 3AGameFactory, GameFactory]
added_at: "2026-11-17"
updated_at: "2026-11-17"
risk_notes: "框架本身不含托管服务：需要可用的 Coding Agent（Codex / Claude Code / Gemini CLI 等）与模型额度；本地权重路线要 NVIDIA GPU、conda 与 CUDA 12.4（TRELLIS.2 安装脚本编译 Flash-Attention 等扩展），环境脚本以 bash 为主，Windows 仅部分引擎工具提供 .cmd；云 API 路线需自备 Tripo / Meshy / 火山方舟（Seedance / Seedream / SeedAudio）/ MiniMax 等 Key，按量计费且生成内容发给第三方；目标引擎（UE5 / Unity / Godot / Blender / three.js）需自行安装并完成插件 / 导入器配置；仓库创建于 2026-07、无 release / tag，README 预告重大改版与简化，目录结构可能变动；Apache-2.0 仅覆盖本仓库，第三方引擎、模型权重（如 Woosh 为 CC-BY-NC）与资产各有许可，生成内容的版权与商用合规自负；演示视频为上游录制，混合 Meshy / Hunyuan3D / Mixamo / 引擎资产库生产，未独立复现，效果依赖模型与预算。"
---

# 3AGameFactory 3A 游戏生成技能与资产框架

> 一句需求进，可玩切片出。上游：[OpenDCAI/GameFactory-3A](https://github.com/OpenDCAI/GameFactory-3A) · 许可证：Apache-2.0 · 中文文档：[README_zh.md](https://github.com/OpenDCAI/GameFactory-3A/blob/main/README_zh.md)

## 这是什么

3AGameFactory（仓库名 GameFactory-3A）把「做一个 3A 质感的游戏」拆给 Coding Agent 执行：Agent 读 `agent_skills/setting_overview.md` 后被路由到技能与管线，先做设计（章节、玩法、布局）并搭可玩白盒，再按需生成资产（图片与 T-pose、3D 物体、3D 场景、动作、音频、CG 视频）与玩法 / UI 代码，最后导入 UE5、Blender、Unity、Godot 4 或 three.js 工程反复验证。

- **四层资产链路**：`models/`（单模型封装，统一 load / infer / unload）→ `operators/`（任务语义与产物命名）→ `pipeline/`（批量入口与评测）→ `agent_skills/`（Agent 工作流、资产 QA 与引擎 API 上下文），依赖只向下
- **模型双路线**：云 API（Tripo / Meshy / Seedream / Seedance / SeedAudio / MiniMax 等，按量计费）或本地权重（TRELLIS 2、Qwen Image Edit、WorldMirror、Puppeteer + MoMask、Qwen3-TTS 等，需 GPU），同一切换点可换后端不改调用方
- **五个引擎适配器**：`engine_adapters/` 提供项目创建、素材导入与启动脚本；`scripts/engine_install/` 有各引擎的初始化入口（Godot 自动下载校验）
- **质量闭环**：白盒先跑通玩家循环，资产过结构与视觉 QA 后按稳定资产 ID 替换占位物，最后构建、启动、实玩、录像、复盘——编译成功不算完成
- **CPU 冒烟契约**：`test/harness` 用桩模型在无 GPU、无权重时跑通整条链，贡献模型 / 算子 / 管线者先过这关

仓库创建于 2026-07，演示视频覆盖 Unity / UE5 / Godot 4 / Blender / three.js 五个平台的格斗、FPS、赛车、RPG 等类型，另含 4 段 CG 视频（MiniMax H3 本地 720P 生成）。上游同时预告了「重大更新与简化」的改版。

## 怎么安装

前置：Git；可用的 Coding Agent（Codex / Claude Code / Gemini CLI 或其他兼容 Agent）；按资产路线二选一——**云 API** 自备 Key（`TRIPO_API_KEY` / `MESHY_API_KEY` / `ARK_API_KEY` / `SEED_AUDIO_API_KEY` / `MINIMAX_API_KEY` 等），**本地权重**要 NVIDIA GPU、conda 与 CUDA 12.4；目标引擎（UE5 / Unity / Godot / Blender / three.js）自行安装。

```bash
# 1) 克隆框架（技能、管线、模型封装与引擎适配器同仓）
git clone https://github.com/OpenDCAI/GameFactory-3A.git
cd GameFactory-3A

# 2) 按需安装资产环境——示例 A：本地 3D 物体 TRELLIS.2（需 GPU，自带 torch 2.6.0+cu124 与扩展编译）
bash scripts/asset_env_setup/3d_object/trellis2_install.sh

#    示例 B：云 API 路线（配好 MESHY_API_KEY / TRIPO_API_KEY 后）
bash scripts/asset_env_setup/3d_object/cloud_api_install.sh

#    图片 / 动作 / 音频 / CG 视频各有对应安装脚本，见 scripts/asset_env_setup/README.md

# 3) 在仓库根目录打开 Coding Agent
codex   # 或 claude / gemini
```

引擎侧：Godot 可 `bash scripts/engine_install/godot/install.sh --json` 自动安装（Windows 用 `install.cmd`）；UE5 需启用 Python Editor Script Plugin；Unity 需加 glTFast 包；three.js 用 `create_project.sh/.cmd` 建项目。细节见 `scripts/engine_install/README.md`。

## 怎么用

1. 在 Agent 里给出游戏需求（目标引擎、类型、玩家循环、平台、美术风格、验收标准），并要求它先读 `agent_skills/setting_overview.md`。
2. 它会先做章节规划与逐章任务清单，用简单几何与占位反馈搭可玩白盒，把场景、玩法、UI 与章节切换串成完整玩家循环。
3. 白盒跑通后按 TODO 生产资产：每类资产读对应 `agent_skills/asset_qa/*/SKILL.md`，云 API 与本地权重可换后端；生成物过 QA 后按稳定 ID 替换占位物，并记录来源与许可证据。
4. 玩法与 UI 代码走 `pipeline/code_gen/` 与所选引擎的 API 上下文；一次只选一个引擎，不混用 API。
5. 最后反复构建、启动、实玩、录像、复盘；未实玩的产物不算完成。

也可直接跑单条管线，例如 `python pipeline/assets_gen/gen_3d_object/run.py --backend meshy`（或 `trellis2` / `tripo`）；要加模型、算子或管线，按 `agent_skills/develop_harness/README.md` 的契约先过 CPU 冒烟。

## 注意事项

- **先有 Agent 与预算**：框架不含托管服务；长流程会消耗大量 token，云 API 按量计费，本地权重路线要 GPU、磁盘与编译时间。云 API 会把提示与图片发给对应服务商。
- **脚本以 bash 为主**：资产环境脚本假定 Linux / macOS（或 Windows 的 Git Bash / WSL + conda），仅 Godot / three.js 的引擎工具提供 `.cmd`；UE5 / Unity 的编辑器路径示例按 Windows 写。
- **无 release / tag，上游预告大改版**：仓库创建于 2026-07，README 开头挂出「重大更新与简化」预告，目录与技能结构可能变动，跟随时留意。
- **许可证分层**：仓库本体 Apache-2.0；第三方引擎、模型权重（如 Woosh 权重 CC-BY-NC）、演示素材与各云服务条款各自独立，商用前逐项核对；生成内容的知识产权与合规由使用者负责。
- **效果为上游演示**：游戏与 CG 演示为作者录制，多使用 Meshy / Hunyuan3D / Mixamo / 引擎资产库混合生产，未在本机独立复现；「3A 质感」依赖模型与预算，不等于开箱即得。
- **产物路径有约定**：生成物统一落在 `test_data/outputs/`（按游戏 / 运行 / 任务类型 / 任务 ID 组织），Agent 与贡献者应使用 `pipeline/common/paths.py`，不要手写输出路径。
