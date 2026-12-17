---
record_type: entry-record
id: cc-blender-skill
name_zh: "cc-blender-skill Blender 3D 创作技能插件"
name_en: "cc-blender-skill — Blender 3D Artistry Skill Plugin"
summary_zh: "30 个可链式加载的 Agent 技能，把「建模 + 三点布光出主视觉」这类自然语言需求变成 Blender Python，经官方 Blender Lab MCP 或 ahujasid blender-mcp 在 Blender 5.x 中执行；覆盖建模、材质、灯光、摄影机、渲染、动画、导出、线框转 3D 与参考图锁形重建。"
summary_en: "A 30-skill agent plugin turning natural-language requests into Blender Python via Blender Lab MCP or ahujasid blender-mcp: modeling, materials, lighting, cameras, rendering, animation and export."
category: design-creative
mode: install
tags: [3d-modeling, blender, agent-skills, skill-pack, claude-code, mcp]
languages: [python, markdown]
doc_languages: [en]
license: MIT
homepage: https://github.com/RobLe3/cc-blender-skill
repo: https://github.com/RobLe3/cc-blender-skill
tier: standard
metrics:
  stars: 255
  pushed_at: "2026-10-12T15:39:04Z"
  checked_at: "2026-12-17"
  archived: false
related: [mifblender, sculta, gamefactory-3a]
aliases: [cc-blender-skill, cc-blender, Blender Skill Plugin]
added_at: "2026-12-17"
updated_at: "2026-12-17"
risk_notes: "不只是装技能：必须先自备可用的 Blender 与一个 MCP 后端——官方 Blender Lab MCP（需 Blender ≥5.1、其插件与独立 MCP 进程）或 ahujasid blender-mcp（Blender ≥4.0）；仅启用插件不够。图像辅助脚本需 Python 3.9+ 及 opencv-python / numpy / scipy / Pillow。上游实测与覆盖有限：v1.4.0 在 Blender 5.1.1 上以 Codex 原生跑通 30 个技能、6 项宿主检查、12 项 Blender 导出检查与 35 项核心配方检查；Claude Code 的原生发现 / 自动路由 / 显式调用、225 条触发查询集、Unreal 碰撞 FBX 导入与烘焙笼法线、Blender 4.x 均未验证（作者在 README 邀测），4.x 兼容代码存在但未实测。质量边界作者自述：产出的是几何与功能正确的模型，造型审美（椅背弧度、腿型轮廓等）仍靠人；图元拼的「人脸」只是抽象头像，真人脸需雕刻或外部资产；薄金属高光易出现侧光条纹；数值校验通过不等于画面好看。仓库描述写「10 chain-loadable skills」，README 与 `plugin/skills/` 实际为 30 个技能，以目录为准。安装是 clone 后手动建软链（脚本拒绝覆盖同名目录），Windows 需 Git Bash / WSL 或手拷目录。2026-04-27 创建、最后推送 2026-10-12（v1.4.0），已约两个月无新提交，Issue 区为空。"
---

# cc-blender-skill Blender 3D 创作技能插件

> 让编码 Agent 像资深 3D 美术一样用 Blender：自然语言 → Blender Python。上游：[RobLe3/cc-blender-skill](https://github.com/RobLe3/cc-blender-skill) · 许可证：MIT

## 这是什么

一份**可移植的 Agent 技能包**（当前 v1.4.0，30 个可链式加载的 `SKILL.md`），运行在 Codex、Claude Code 等支持 Agent Skills 的宿主里，通过 Blender MCP 后端驱动 Blender。它不自造 MCP 工具，纯粹靠技能编排与配方库把用户意图变成 `bpy` 代码。

- **入口编排器 `text-to-blender`**：接收需求后按意图链式加载子技能（建模、材质、灯光、摄影机、渲染、动画、导出、线框转 3D、参考图锁形重建、UV / 贴图集、验证闭环、外观校准、技能协调器等）
- **两个 MCP 后端都支持**：官方 Blender Lab MCP（共享能力首选，需 Blender 5.1+）或 ahujasid `blender-mcp`（旧装法继续可用）；需要资产下载 / 生成类工具时一开始就选用 ahujasid，选定后整轮任务不切换
- **参考图锁形重建栈（v1.2.9 起）**：`reference-to-3d` + `contour-to-mesh` + `orthographic-registration` + `reference-analysis-validator` + `multiview-fit-loop` + `fit-repair-optimizer`——从模板 / 参考图 / 贴图包反推几何，用 mask、IoU、SSIM、bbox、质心与叠加图做「导出前失败」校验
- **质量自循环（v1.3.0 起）**：`quality-refinement-autoloop` 在产物不达标时先冻结产物、诊断失败维度、判断现有技能是否够用，再把教训脱敏成通用指引，最后修产物；另有关闭曲面 UV 覆盖率闸门与动画接触表 QA
- **专业工作流**：分阶段串起「白盒 → 摄影机 → 布光 → 体块 → 材质 → 细节 → 渲染 → 合成 → 导出」，按 Blender Studio 命名约定（`GEO-` / `MAT-` / `LGT-`）落地
- **Unreal 碰撞导出预检（v1.4.0）**：导出前检查碰撞体命名、evaluated geometry、闭合性、法线朝向、凸性与同文件选择；Multires 烘焙对准导出笼（level 0）

## 怎么安装

前置：兼容的 Agent 宿主（Codex / Claude Code 等）；**一个已配置好的 Blender MCP 后端**（官方 Blender Lab MCP 需 Blender ≥5.1 + 插件 + 独立 MCP 进程；ahujasid blender-mcp 需 Blender ≥4.0）；图像辅助脚本另需 Python 3.9+ 与 `opencv-python numpy scipy Pillow`。宿主配置细节见 `plugin/skills/text-to-blender/references/agent-hosts.md` 与 `mcp-backends.md`。

```bash
git clone https://github.com/RobLe3/cc-blender-skill.git
cd cc-blender-skill

# Codex 个人级安装：把 plugin/skills/* 软链进 ~/.agents/skills
# 项目级改为 <你的项目>/.agents/skills；脚本拒绝覆盖同名目录或链接
mkdir -p "$HOME/.agents/skills"
for skill in plugin/skills/*/; do
    name=$(basename "$skill")
    test ! -e "$HOME/.agents/skills/$name" && test ! -L "$HOME/.agents/skills/$name" || {
        echo "Refusing to replace $name" >&2; exit 1;
    }
done
for skill in plugin/skills/*/; do
    name=$(basename "$skill")
    ln -s "$(pwd)/$skill" "$HOME/.agents/skills/$name"
done
```

完整安装与验证步骤见仓库的 `plugin/README.md`；Claude Code 安装与项目级示例见 `plugin/skills/text-to-blender/references/agent-hosts.md`。Windows 若没有符号链接权限，可把 `plugin/skills/*` 直接复制到宿主技能目录。

## 怎么用

安装后直接用自然语言提需求，编排器会自动挑技能链：

```text
Make a 3D model of a teapot and render it with three-point lighting.
```

或显式点名技能：

```text
$wireframe-to-3d ./glasses_front.png
```

- 画线框 / 戴眼镜等线稿转 3D：`wireframe-to-3d`；有参考图 / 贴图包要严格锁形：`reference-to-3d` 系列
- 想指定材质、灯光或渲染器直接说，编排器会加载 `blender-materials` / `blender-lighting` / `blender-rendering` 等对应配方
- 输出不好别只说「重做」：把失败现象告诉 Agent 会走 `quality-refinement-autoloop` 或 `fit-repair-optimizer` 修
- 仓库自带测试证据（`docs/test-results/`）与原始研究（`knowledge/` 16 个领域）可查，便于排查「为什么这样建」

## 注意事项

- **实测范围窄**：仅 Blender 5.1.1 + Codex 走通全部检查；Claude Code 发现 / 路由、Blender 4.x、Unreal 导入行为、225 条触发集均未验证；4.x 兼容代码未实测。
- **设计质量 ≠ 构建正确**：生成件几何可用，但造型美观、真人脸与细金属高光不在自动能力范围内；人脸建议改走雕刻、外部资产或人工。
- **数字不一致**：仓库描述称 10 个技能，README 与 `plugin/skills/` 为 30 个（v1.4.0）；以目录为准。
- **需要外部后端**：没有可用 MCP 后端或 Blender 版本不满足时，技能无法执行；官方 MCP 与旧版插件不通用，按 `mcp-backends.md` 选一个并全程不切换。
- **安装是手动软链**：克隆后自建链接；升级时先删旧链接再重链。
- **维护状态**：2026-04-27 创建、最后推送 2026-10-12（v1.4.0），之后约两个月无提交，Issue 区为空；255 star，属小团队/个人维护。
