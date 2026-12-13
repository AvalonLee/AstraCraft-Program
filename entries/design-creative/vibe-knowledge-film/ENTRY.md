---
record_type: entry-record
id: vibe-knowledge-film
name_zh: "Vibe 知识大赏短片 Skill（夜曲 / 寓言双画风）"
name_en: "vibe-knowledge-film — Knowledge Short-Film Skill"
summary_zh: "把抖音式「Vibe 知识大赏」短片用代码逐帧画出来的 Agent 技能：拆解两条爆款画风（夜曲 C 深色空间连续缩放 / 寓言 B 三层视差插画舞台），给选题或文案即排分镜，先出 30 秒样片再出全片，Canvas + 无头浏览器逐帧截帧 + FFmpeg 合成，音效按画面事件自动配。"
summary_en: "An agent skill that renders Douyin-style knowledge short films frame by frame in code: two viral art directions, a 30-second sample before the full cut, Canvas + headless Chrome + FFmpeg."
category: design-creative
mode: install
tags: [short-video, explainer, motion-design, agent-skills, video-production]
languages: [javascript, python]
doc_languages: [zh]
license: MIT
homepage: https://github.com/HeyChengC/vibe-knowledge-film
repo: https://github.com/HeyChengC/vibe-knowledge-film
tier: standard
metrics:
  stars: 1966
  pushed_at: "2026-12-02T16:08:13Z"
  checked_at: "2026-12-13"
  archived: false
related: [vibe-knowledge, huashu-art-motion]
aliases: [vibe-knowledge-film, 夜曲, 寓言]
added_at: "2026-12-13"
updated_at: "2026-12-13"
risk_notes: "MIT，但 LICENSE 末尾明确「参考片内容不在上述许可之内」——用于复刻的参考视频版权不随 MIT 授予，二次分发成片时自行确认素材来源。本地依赖较重：需已安装 Google Chrome 与 ffmpeg，另需 Python 依赖与 playwright 浏览器；字体为 SIL OFL，仓库不附带，首次必须联网跑 get_fonts.py 下载才能出字。只内置两条画风（C 夜曲 / B 寓言），选题按模板套，超出这两类的题材会明显吃力。工程目录必须建在用户自己的项目目录，不要建在 skill 目录内。2026-10-06 创建、2026-12-02 最后推送，脚本与引擎仍在演进。"
---

# Vibe 知识大赏短片 Skill（夜曲 / 寓言双画风）

> 用代码一帧一帧画出抖音爆款「知识大赏」短片。上游：[HeyChengC/vibe-knowledge-film](https://github.com/HeyChengC/vibe-knowledge-film) · 许可证：MIT

## 这是什么

一个**装进编码 Agent 的短片生产技能**：作者拆了市面上几条爆款知识短片，归纳出两种可复用的画风，把它做成「给选题或文案 → 出分镜 → 先看 30 秒样片 → 确认后出全片」的流程。

- **两种画风**：`C` **夜曲**——深色空间、连续缩放的摄影机、图形点阵演示抽象机制，适合科学原理与底层知识；`B` **寓言**——三层视差插画舞台、色块拼出的角色，适合心理与行为类逻辑
- **引擎**：Canvas + JavaScript 逐帧绘制，驱动本机 Chrome 无头截帧，FFmpeg 压成视频并混音；字体全用开源 SIL 字体
- **自动配音效**：按画面事件自动铺音效，BGM 由用户按需另加
- **可复刻**：`examples/` 里给出《折叠》（蛋白质折叠，夜曲）与《鸽子的迷信》（斯金纳 1948，寓言）两条样片的代码、拼图和前后对照

## 怎么安装

```bash
# 克隆进 Agent 的技能目录，文件夹名必须保持 vibe-knowledge-film
git clone https://github.com/HeyChengC/vibe-knowledge-film.git ~/.claude/skills/vibe-knowledge-film
cd ~/.claude/skills/vibe-knowledge-film

pip install -r requirements.txt
python -m playwright install     # 无头浏览器
python engine/get_fonts.py       # 字体不入库，必须联网拉一次

# 前置：本机已装 Google Chrome 与 ffmpeg
```

Claude Code 与 Codex 均可；也可以直接把仓库链接发给 Agent，让它按 README 自己装。

## 怎么用

1. 在 Claude Code / Codex 里直接把选题或写完的文案发给它，先定画风（`C` 夜曲 / `B` 寓言）与字幕稿。
2. 让它建工程并出 30 秒样片 + 关键帧拼图，确认节奏与画面后再放全片。
3. 手动建工程与预览（工程目录建在自己的项目里，不要建在 skill 目录内）：

```bash
python scripts/new_film.py <工程目录> --world C   # --world C 夜曲 / B 寓言
python engine/render.py <工程目录> --serve        # 浏览器实时预览
python engine/render.py <工程目录> --sheet 16     # 出 16 格关键帧拼图
```

4. 音效由引擎按画面事件自动配；BGM 需要时自行加入。

## 注意事项

- **MIT 不覆盖参考片素材**：LICENSE 末尾写明「参考片内容不在上述许可之内」，复刻时用的原始爆款视频版权另算。
- **本地依赖硬**：Chrome + ffmpeg + Python 依赖 + playwright 浏览器缺一不可；字体首次需联网下载。
- **画风只有两套**：题材与这两条画风不匹配时效果会打折扣，适合先按它擅长的类型试。
- **工程位置**：产物工程必须建在用户项目目录，建在 skill 目录内会污染技能本体。
- **迭代状态**：2026-10-06 创建、2026-12-02 最后推送，脚本接口仍可能调整。
