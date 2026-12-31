#!/usr/bin/env python3
"""从各条目 ENTRY.md 的 frontmatter 聚合生成 INDEX.md。

生成七个视图：
  1. 全量总表
  2. 按分类分组
  3. 按消费方式
  4. 按标签倒排
  5. 按语言
  6. 按协议
  7. 按 star 排序 + 最近更新

用法：
    python scripts/gen_index.py            重新生成 INDEX.md
    python scripts/gen_index.py --check    只校验不写盘，与磁盘不一致则退出码 1
"""

from __future__ import annotations

import argparse
import sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from _common import (  # noqa: E402
    CATEGORIES,
    ECOSYSTEM_GROUPS,
    ENTRY_FILE,
    INDEX_PATH,
    MODE_LABELS,
    REPO_ROOT,
    TIER_LABELS,
    Entry,
    discover_entries,
    normalize_tags,
)

HEADER = """<!--
  ⚠️ 本文件由 scripts/gen_index.py 自动生成，请勿手动编辑。

  修改条目信息请编辑对应的 entries/<分类>/<id>/ENTRY.md（frontmatter），然后执行：
      python scripts/gen_index.py

  CI 会重新渲染并与本文件比对，不一致将导致构建失败。
-->

# 索引

AstraCraft Program（天工计划）全部收录条目的交叉检索表。七个视图对应七种找东西的方式：
知道大概用途就看[分类](#二按分类)，知道想怎么用就看[消费方式](#三按消费方式)，
有明确关键词就看[标签](#四按标签)，关心技术栈就看[语言](#五按语言)，在意合规就看[协议](#六按协议)。

图例：★ 主推 · ⚠️ 有风险备注

> 每个条目只有一个 `ENTRY.md`（介绍 + 上手指令）。Agent 点链接读取该文件，
> 即可快速定位并上手对应项目；本仓库**不收录上游源码快照**。
>
> 本索引只含**主库（`scope: main`）AI / Agent 精选条目**；非 AI 核心的系统工具、
> 开发周边与前端组件见 [周边好物副清单](docs/ecosystem.md)。
"""

ECOSYSTEM_PATH = INDEX_PATH.parent / "docs" / "ecosystem.md"


def esc(text: object) -> str:
    """转义 Markdown 表格里的管道符。"""
    return str(text if text is not None else "").replace("|", "\\|").replace("\n", " ")


def link(entry: Entry) -> str:
    return f"[{esc(entry.meta.get('name_zh'))}]({entry.rel_path}/{ENTRY_FILE})"


def badges(entry: Entry) -> str:
    marks = []
    if entry.tier == "core":
        marks.append("★")
    if entry.has_risk:
        marks.append("⚠️")
    return " ".join(marks)


def license_cell(entry: Entry) -> str:
    return esc(entry.meta.get("license"))


def view_all(entries: list[Entry]) -> list[str]:
    lines = [
        "## 一、全量总表",
        "",
        f"共 {len(entries)} 个条目，按分类与名称排序。",
        "",
        "| | 名称 | 分类 | 消费方式 | 协议 | 评级 | 简介 |",
        "|---|---|---|---|---|---|---|",
    ]
    for entry in entries:
        category_zh = CATEGORIES.get(entry.meta.get("category", ""), ("?", ""))[0]
        lines.append(
            "| {marks} | {name} | {cat} | {mode} | {lic} | {tier} | {summary} |".format(
                marks=badges(entry),
                name=link(entry),
                cat=category_zh,
                mode=MODE_LABELS.get(entry.meta.get("mode", ""), "?"),
                lic=license_cell(entry),
                tier=TIER_LABELS.get(entry.tier, "?"),
                summary=esc(entry.meta.get("summary_zh")),
            )
        )
    return lines


def view_by_category(entries: list[Entry]) -> list[str]:
    lines = ["## 二、按分类", ""]
    grouped: dict[str, list[Entry]] = defaultdict(list)
    for entry in entries:
        grouped[str(entry.meta.get("category"))].append(entry)

    lines.append("| 分类 | 定位 | 条目数 |")
    lines.append("|---|---|---|")
    for category, (name_zh, desc) in CATEGORIES.items():
        count = len(grouped.get(category, []))
        anchor = f"#{name_zh}"
        label = f"[{name_zh}]({anchor})" if count else name_zh
        lines.append(f"| {label} | {desc} | {count} |")
    lines.append("")

    for category, (name_zh, desc) in CATEGORIES.items():
        bucket = grouped.get(category, [])
        if not bucket:
            continue
        lines += [
            f"### {name_zh}",
            "",
            f"`entries/{category}/` —— {desc}",
            "",
            "| | 名称 | 消费方式 | 协议 | 简介 |",
            "|---|---|---|---|---|",
        ]
        for entry in bucket:
            lines.append(
                "| {marks} | {name} | {mode} | {lic} | {summary} |".format(
                    marks=badges(entry),
                    name=link(entry),
                    mode=MODE_LABELS.get(entry.meta.get("mode", ""), "?"),
                    lic=license_cell(entry),
                    summary=esc(entry.meta.get("summary_zh")),
                )
            )
        lines.append("")
    return lines


def view_by_mode(entries: list[Entry]) -> list[str]:
    grouped: dict[str, list[Entry]] = defaultdict(list)
    for entry in entries:
        grouped[str(entry.meta.get("mode"))].append(entry)

    lines = [
        "## 三、按消费方式",
        "",
        "一个项目只取一个主模式。想知道“拿到之后要做什么”，先看这里。",
        "",
        "| 消费方式 | 条目数 | 条目 |",
        "|---|---|---|",
    ]
    for mode in ("install", "connect", "deploy", "read"):
        bucket = grouped.get(mode, [])
        items = " · ".join(link(e) for e in bucket)
        lines.append(f"| {MODE_LABELS[mode]} | {len(bucket)} | {items} |")
    return lines


def view_by_tag(entries: list[Entry]) -> list[str]:
    grouped: dict[str, list[Entry]] = defaultdict(list)
    for entry in entries:
        for tag in normalize_tags(entry.meta.get("tags"))[0]:
            grouped[str(tag)].append(entry)

    lines = [
        "## 四、按标签",
        "",
        f"共 {len(grouped)} 个标签。标签是分类之外的交叉维度——一个条目只能属于一个分类，"
        "但可以有多个标签。",
        "",
        "| 标签 | 条目 |",
        "|---|---|",
    ]
    for tag in sorted(grouped):
        items = " · ".join(link(e) for e in grouped[tag])
        lines.append(f"| `{esc(tag)}` | {items} |")
    return lines


def view_by_language(entries: list[Entry]) -> list[str]:
    grouped: dict[str, list[Entry]] = defaultdict(list)
    for entry in entries:
        for lang in entry.meta.get("languages") or []:
            grouped[str(lang)].append(entry)

    lines = [
        "## 五、按语言",
        "",
        "实现语言。纯文档/提示词类条目标记为 `markdown`。",
        "",
        "| 语言 | 条目 |",
        "|---|---|",
    ]
    for lang in sorted(grouped):
        items = " · ".join(link(e) for e in grouped[lang])
        lines.append(f"| `{esc(lang)}` | {items} |")
    return lines


def view_by_license(entries: list[Entry]) -> list[str]:
    grouped: dict[str, list[Entry]] = defaultdict(list)
    for entry in entries:
        grouped[str(entry.meta.get("license"))].append(entry)

    lines = [
        "## 六、按协议",
        "",
        "协议仅作为判断能否商用的参考（本仓库不转载源码，因此不承担再分发义务）。",
        "",
        "| 协议 | 条目数 | 条目 |",
        "|---|---|---|",
    ]
    for license_id in sorted(grouped):
        bucket = grouped[license_id]
        items = " · ".join(link(e) for e in bucket)
        lines.append(f"| `{esc(license_id)}` | {len(bucket)} | {items} |")
    return lines


def view_ranked(entries: list[Entry]) -> list[str]:
    lines = [
        "## 七、排行",
        "",
        "star 数不参与收录判断，仅作为排序维度。`—` 表示尚未采集。",
        "",
        "### 按 star",
        "",
        "| # | 条目 | star | 最近提交 |",
        "|---|---|---|---|",
    ]
    by_stars = sorted(entries, key=lambda e: (-e.stars(), e.id))[:30]
    for i, entry in enumerate(by_stars, 1):
        stars = entry.stars()
        metrics = entry.meta.get("metrics") or {}
        lines.append(
            f"| {i} | {link(entry)} | {stars if stars >= 0 else '—'} "
            f"| {esc(metrics.get('pushed_at') or '—')} |"
        )

    lines += [
        "",
        "### 最近加入",
        "",
        "| 条目 | 加入日期 | 最后更新 |",
        "|---|---|---|",
    ]
    by_added = sorted(entries, key=lambda e: str(e.meta.get("added_at")), reverse=True)[:20]
    for entry in by_added:
        lines.append(
            f"| {link(entry)} | {esc(entry.meta.get('added_at'))} "
            f"| {esc(entry.meta.get('updated_at'))} |"
        )
    return lines


def render(entries: list[Entry]) -> str:
    main_entries = sorted(
        (e for e in entries if e.scope == "main"),
        key=lambda e: (str(e.meta.get("category")), str(e.meta.get("id"))),
    )
    eco_count = len(entries) - len(main_entries)
    blocks: list[str] = [HEADER.rstrip()]
    for view in (
        view_all,
        view_by_category,
        view_by_mode,
        view_by_tag,
        view_by_language,
        view_by_license,
        view_ranked,
    ):
        blocks.append("\n".join(view(main_entries)).rstrip())

    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    blocks.append(
        "---\n\n"
        f"由 `scripts/gen_index.py` 生成 · 最后更新 {stamp} · "
        f"主库共 {len(main_entries)} 个条目（另有周边副清单 {eco_count} 个见 docs/ecosystem.md）"
    )
    return "\n\n---\n\n".join(blocks) + "\n"


def _load_snapshot_info() -> dict[str, dict]:
    snap_path = REPO_ROOT / "verification" / "upstream-snapshot.json"
    try:
        import json
        data = json.loads(snap_path.read_text(encoding="utf-8"))
        return {str(k): dict(v) for k, v in (data.get("entries") or {}).items() if isinstance(v, dict)}
    except (OSError, ValueError):
        return {}


def render_ecosystem(entries: list[Entry], snap_info: dict[str, dict] | None = None) -> str:
    snap_info = snap_info if snap_info is not None else _load_snapshot_info()
    eco_entries = [e for e in entries if e.scope == "ecosystem"]
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    lines = [
        "# 周边好物 · 效率基建（副清单）",
        "",
        "<!--",
        "  ⚠️ 本文件由 scripts/gen_index.py 自动生成，请勿手动编辑。",
        "-->",
        "",
        "这里收录**非 AI 核心的优质周边开源项目**：系统桌面工具、开发运维周边、前端 UI 与动效基建、通用资源索引。",
        "",
        "- 副清单条目（frontmatter `scope: ecosystem`）**不参与主库分类计数、不进入 `site/data/skills.json`、不参与「天工精选」推荐器**。",
        "- 条目文件仍保留在原目录路径下（不移动、不删除），点击名称可阅读完整中文导读与上手说明；副清单不使用 `core/standard/watch` 评级。",
        "- 主库 AI / Agent 精选索引见 [INDEX.md](../INDEX.md)。",
        "",
        f"当前共 **{len(eco_entries)}** 个周边条目，分 {len(ECOSYSTEM_GROUPS)} 个子类：",
        "",
    ]
    for key, label in ECOSYSTEM_GROUPS.items():
        bucket = sorted(
            (e for e in eco_entries if e.ecosystem_group == key),
            key=lambda e: (-int(snap_info.get(e.id, {}).get("stars") or e.stars() or 0), e.id),
        )
        lines += [f"## {label}（{len(bucket)}）", ""]
        if bucket:
            lines += [
                "| 名称 | 消费方式 | 协议 | Stars | 简介 | 上游 |",
                "|---|---|---|---:|---|---|",
            ]
            for entry in bucket:
                title = f"[{esc(entry.meta.get('name_zh'))}](../{entry.rel_path}/{ENTRY_FILE})"
                archived_mark = "（已归档）" if snap_info.get(entry.id, {}).get("archived") else ""
                star_val = int(snap_info.get(entry.id, {}).get("stars", entry.stars()))
                stars = f"{star_val:,}{archived_mark}" if star_val >= 0 else "—"
                lines.append(
                    f"| {title} | {esc(MODE_LABELS.get(str(entry.meta.get('mode')), ''))} "
                    f"| {esc(entry.meta.get('license'))} | {stars} "
                    f"| {esc(entry.meta.get('summary_zh'))} | [GitHub]({esc(entry.meta.get('repo'))}) |"
                )
        else:
            lines.append("（暂无）")
        lines.append("")

    lines += ["---", "", f"由 `scripts/gen_index.py` 生成 · 最后更新 {stamp} · 副清单共 {len(eco_entries)} 个条目", ""]
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="生成 INDEX.md 与 docs/ecosystem.md")
    parser.add_argument(
        "--check",
        action="store_true",
        help="只校验不写盘；生成物与重新渲染的结果不一致时退出码 1",
    )
    args = parser.parse_args()

    entries = discover_entries()
    rendered = render(entries)
    rendered_eco = render_ecosystem(entries)
    main_count = sum(1 for e in entries if e.scope == "main")
    eco_count = len(entries) - main_count

    if args.check:
        drifted = []
        for label, path, content in (
            ("INDEX.md", INDEX_PATH, rendered),
            ("docs/ecosystem.md", ECOSYSTEM_PATH, rendered_eco),
        ):
            if not path.exists() or _strip_stamp(path.read_text(encoding="utf-8")) != _strip_stamp(content):
                drifted.append(label)
        if drifted:
            print(f"x {', '.join(drifted)} 与条目元数据脱节。请执行 python scripts/gen_index.py 重新生成并一并提交。")
            return 1
        print(f"√ INDEX.md（主库 {main_count} 条）与 docs/ecosystem.md（副清单 {eco_count} 条）与元数据一致")
        return 0

    INDEX_PATH.write_text(rendered, encoding="utf-8", newline="\n")
    ECOSYSTEM_PATH.write_text(rendered_eco, encoding="utf-8", newline="\n")
    print(f"√ 已生成 INDEX.md（主库 {main_count} 个条目）与 docs/ecosystem.md（副清单 {eco_count} 个条目）")
    return 0


def _strip_stamp(text: str) -> str:
    return "\n".join(
        line for line in text.splitlines() if "最后更新" not in line
    ).strip()


if __name__ == "__main__":
    raise SystemExit(main())
