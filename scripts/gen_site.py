#!/usr/bin/env python3
"""AstraCraft Program（天工计划）静态预览站生成器。

扫描 entries/**/ENTRY.md，生成纯静态、零依赖的在线预览站素材：
  - site/data/skills.json      主库（scope=main）条目元数据（首页筛选 + 对外机器契约）
  - site/data/ecosystem.json   周边好物副清单（scope=ecosystem）元数据（不进推荐器）
  - site/skills/<id>.html      每个条目详情页（主库与副清单详情页都生成，URL 保持稳定）

index.html / assets/style.css / assets/app.js 为静态文件，由仓库直接提供，
本脚本只负责数据 + 详情页，与现有 scripts/gen_index.py 思路一致。

用法：
    python scripts/gen_site.py
    python scripts/gen_site.py --quiet
"""

from __future__ import annotations

import argparse
import html
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from _common import (  # noqa: E402
    CATEGORIES,
    ECOSYSTEM_GROUPS,
    ENTRY_FILE,
    MODE_HEADINGS,
    MODE_LABELS,
    REPO_ROOT,
    TIER_LABELS,
    discover_entries,
    extract_section_code,
    normalize_tags,
)

SITE_DIR = REPO_ROOT / "site"
DATA_DIR = SITE_DIR / "data"
SKILLS_DIR = SITE_DIR / "skills"
SNAPSHOT_PATH = REPO_ROOT / "verification" / "upstream-snapshot.json"
DATA_VERSION_PATH = REPO_ROOT / "data-version.json"
RAW_BASE = "https://raw.githubusercontent.com/AvalonLee/AstraCraft-Program/main"
SCHEMA_VERSION = 1
GEN_AT = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def load_dataset_version() -> dict:
    try:
        return json.loads(DATA_VERSION_PATH.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return {}


def load_verification() -> tuple[dict[str, dict], str | None]:
    """读上游核验快照；未核验的条目由调用方标记为 unverified。"""
    if not SNAPSHOT_PATH.exists():
        return {}, None
    try:
        snapshot = json.loads(SNAPSHOT_PATH.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return {}, None
    # 多个条目可以指向同一个上游仓库（如 anthropics/skills），只能按条目 id 对账
    return dict(snapshot.get("entries") or {}), snapshot.get("generated_at")


# ---------------------------------------------------------------------------
# 最小 Markdown -> HTML（仅覆盖 ENTRY.md 正文用到的构造）
# ---------------------------------------------------------------------------
def _inline(text: str) -> str:
    """行内元素：转义后处理 `code`、**粗体**、*斜体*、[文本](链接)。"""
    text = html.escape(text, quote=False)
    # 行内代码（优先于粗体/斜体，避免内部下划线被误伤）
    text = __replace_code(text)
    # 链接 [文本](url)
    import re

    text = re.sub(
        r"\[([^\]]+)\]\(([^)]+)\)",
        lambda m: f'<a href="{m.group(2)}" target="_blank" rel="noopener">{m.group(1)}</a>',
        text,
    )
    # 粗体 **x**
    text = __replace_bold(text)
    # 斜体 *x*（不含 ** 已处理）
    text = re.sub(r"(?<!\*)\*([^*\n]+)\*(?!\*)", r"<em>\1</em>", text)
    return text


def __replace_code(text: str) -> str:
    import re

    return re.sub(r"`([^`]+)`", r"<code>\1</code>", text)


def __replace_bold(text: str) -> str:
    import re

    return re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)


def _is_table_separator(line: str) -> bool:
    import re

    if not line.startswith("|"):
        return False
    cells = line.strip().strip("|").split("|")
    return all(re.fullmatch(r":?-+:?", c.strip()) for c in cells)


def _table_cells(line: str) -> list[str]:
    return [c.strip() for c in line.strip().strip("|").split("|")]


def _render_table(header: list[str], rows: list[list[str]]) -> str:
    # shortcut: 不解析分隔行里的对齐标记，表格一律左对齐；出现居中/右对齐需求时再补
    def tr(cells: list[str], tag: str) -> str:
        return "<tr>" + "".join(f"<{tag}>{_inline(c)}</{tag}>" for c in cells) + "</tr>"

    thead = f"<thead>{tr(header, 'th')}</thead>"
    tbody = f"<tbody>{''.join(tr(r, 'td') for r in rows)}</tbody>"
    return f"<table>{thead}{tbody}</table>"


def md_to_html(md: str) -> str:
    """将 ENTRY.md 正文（已去掉 frontmatter）转为 HTML 片段。"""
    lines = md.splitlines()
    out: list[str] = []
    i = 0
    n = len(lines)

    def flush_paragraph(buf: list[str]) -> None:
        if buf:
            out.append(f"<p>{_inline(' '.join(buf).strip())}</p>")
            buf.clear()

    para: list[str] = []
    while i < n:
        line = lines[i]
        stripped = line.strip()

        # 代码围栏
        if stripped.startswith("```"):
            flush_paragraph(para)
            lang = stripped[3:].strip()
            buf: list[str] = []
            i += 1
            while i < n and not lines[i].strip().startswith("```"):
                buf.append(lines[i])
                i += 1
            i += 1  # 跳过结束围栏
            code = html.escape("\n".join(buf)).strip("\n")
            cls = f' class="lang-{html.escape(lang)}"' if lang else ""
            out.append(f"<pre><code{cls}>{code}</code></pre>")
            continue

        # 标题
        if stripped.startswith("#"):
            flush_paragraph(para)
            level = len(stripped) - len(stripped.lstrip("#"))
            level = min(max(level, 1), 4)
            content = stripped.lstrip("#").strip()
            out.append(f"<h{level}>{_inline(content)}</h{level}>")
            i += 1
            continue

        # 分隔线
        if stripped in ("---", "***", "___"):
            flush_paragraph(para)
            out.append("<hr/>")
            i += 1
            continue

        # 管道表格：表头行 + 分隔行 + 数据行
        if stripped.startswith("|") and i + 1 < n and _is_table_separator(lines[i + 1].strip()):
            flush_paragraph(para)
            header = _table_cells(stripped)
            rows: list[list[str]] = []
            i += 2
            while i < n and lines[i].strip().startswith("|"):
                rows.append(_table_cells(lines[i].strip()))
                i += 1
            out.append(_render_table(header, rows))
            continue

        # 引用
        if stripped.startswith(">"):
            flush_paragraph(para)
            quote: list[str] = []
            while i < n and lines[i].strip().startswith(">"):
                quote.append(lines[i].strip().lstrip(">").strip())
                i += 1
            out.append(f"<blockquote>{_inline(' '.join(quote))}</blockquote>")
            continue

        # 无序列表（吸收缩进续行）
        if stripped.startswith(("- ", "* ", "+ ")):
            flush_paragraph(para)
            items: list[str] = []
            while i < n and lines[i].strip().startswith(("- ", "* ", "+ ")):
                item_text = lines[i].strip()[2:].strip()
                i += 1
                while (
                    i < n
                    and lines[i].strip()
                    and lines[i][:1] in (" ", "\t")
                    and not lines[i].strip().startswith(("#", ">", "- ", "* ", "+ "))
                ):
                    item_text += " " + lines[i].strip()
                    i += 1
                items.append(f"<li>{_inline(item_text)}</li>")
            out.append(f"<ul>{''.join(items)}</ul>")
            continue

        # 有序列表（吸收缩进续行）
        if stripped[:2].isdigit() and stripped[2:3] in (".", ")"):
            flush_paragraph(para)
            items = []
            while i < n and lines[i].strip()[:2].isdigit() and lines[i].strip()[2:3] in (".", ")"):
                item_text = lines[i].strip()[3:].strip()
                i += 1
                while (
                    i < n
                    and lines[i].strip()
                    and lines[i][:1] in (" ", "\t")
                    and not lines[i].strip().startswith(("#", ">", "- ", "* ", "+ "))
                ):
                    item_text += " " + lines[i].strip()
                    i += 1
                items.append(f"<li>{_inline(item_text)}</li>")
            out.append(f"<ol>{''.join(items)}</ol>")
            continue

        # 空行
        if stripped == "":
            flush_paragraph(para)
            i += 1
            continue

        # 普通段落行
        para.append(stripped)
        i += 1

    flush_paragraph(para)
    return "\n".join(out)


def extract_action(body: str, mode: str) -> str:
    """抽取条目前端预览用的首段上手命令。"""
    return extract_section_code(body, MODE_HEADINGS.get(mode, ()))


# ---------------------------------------------------------------------------
# 详情页模板
# ---------------------------------------------------------------------------
DETAIL_TEMPLATE = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>{title} · AstraCraft Program</title>
<link rel="stylesheet" href="../assets/style.css" />
<style>
  /* 详情正文排版：复用设计令牌，与首页视觉保持一致 */
  .detail-body { color: var(--text); font-size: 15px; line-height: 1.8; letter-spacing: -0.01em; }
  .detail-body h2 { font-size: 22px; font-weight: 680; letter-spacing: -0.03em; margin: 28px 0 12px; }
  .detail-body h3 { font-size: 18px; font-weight: 640; letter-spacing: -0.02em; margin: 22px 0 10px; }
  .detail-body p { margin: 0 0 14px; color: rgba(15, 23, 42, 0.78); }
  .detail-body ul, .detail-body ol { margin: 0 0 14px; padding-left: 22px; }
  .detail-body li { margin: 4px 0; }
  .detail-body a { color: var(--accent); text-decoration: underline; text-underline-offset: 2px; }
  .detail-body strong { font-weight: 680; }
  .detail-body blockquote { margin: 0 0 14px; padding: 10px 16px; border-left: 3px solid var(--accent); background: var(--surface-muted); border-radius: 0 10px 10px 0; color: var(--muted); }
  .detail-body hr { border: none; border-top: 1px solid var(--border); margin: 24px 0; }
  .detail-body pre { margin: 0 0 16px; padding: 16px 18px; background: #0b1220; border-radius: 12px; overflow: auto; }
  .detail-body pre code { font-family: "SF Mono", "IBM Plex Mono", "Menlo", monospace; font-size: 13px; line-height: 1.7; color: #e8edf7; }
  .detail-body code { font-family: "SF Mono", "IBM Plex Mono", "Menlo", monospace; font-size: 0.92em; background: rgba(15, 23, 42, 0.06); padding: 1px 6px; border-radius: 6px; color: #1d3fd8; }
  .detail-meta { margin-top: 10px; }
</style>
</head>
<body class="page-home">
<main class="page-shell">
  <header class="topbar">
    <div class="brand-lockup">
    <div class="brand-name">AstraCraft Program</div>
    <div class="brand-sub">天工计划 · AI 开源项目中文索引</div>
    </div>
    <nav class="nav-links">
      <a class="nav-link" href="../index.html">浏览条目</a>
      <a class="nav-link" href="https://github.com/AvalonLee/AstraCraft-Program" target="_blank" rel="noopener">GitHub</a>
    </nav>
  </header>

  <section class="hero-shell">
    <div class="eyebrow">{cat_name}</div>
    <div class="hero-copy-block">
      <h1 class="hero-title">{name_zh}</h1>
      <p class="hero-subtitle">{name_en}</p>
    </div>
    <div class="hero-actions">
      <a class="button button-primary" href="#body">阅读说明</a>
    </div>
  </section>

  <div class="card" style="margin-top:24px;">
    <div class="mini-tags">
      <span>{cat_name}</span><span>{tier_label}</span>{verify_badge}<span class="lic-badge lic-{license_bucket}" title="{license}">{license_bucket_label}</span><span>{mode_label}</span>
    </div>
    <p class="muted detail-meta">{summary_zh}</p>
    {upstream_line}
    {verify_note}
    <div class="link-row" style="margin-top:14px;">
      {repo_link}
      {homepage_link}
    </div>
    {quickstart_block}
  </div>

  <article id="body" class="content-panel detail-body" style="margin-top:24px;">
{body_html}
  </article>

  <p class="footer">收录于 {added_at} · 更新于 {updated_at} · AstraCraft Program 轻量索引</p>
</main>
<script src="../assets/copy.js"></script>
</body>
</html>
"""

# 协议直观分类（与 site/assets/app.js 的 LICENSE_BUCKETS / BUCKET_META 保持一致）
LICENSE_BUCKETS = {
    # 完全开源（宽松许可）：可商用、可闭源，仅需保留署名
    "MIT": "open", "MIT-0": "open", "BSD-2-Clause": "open", "BSD-3-Clause": "open",
    "Apache-2.0": "open", "ISC": "open", "Unlicense": "open", "0BSD": "open",
    "Zlib": "open", "BSL-1.0": "open", "CC0-1.0": "open", "BlueOak-1.0.0": "open",
    "Python-2.0": "open", "MS-PL": "open", "WTFPL": "open",
    "CC-BY-4.0": "open", "CC-BY-3.0": "open",
    # 部分开源（Copyleft / 衍生约束）
    "GPL-2.0": "copyleft", "GPL-3.0": "copyleft", "AGPL-3.0": "copyleft", "AGPL-3.0-only": "copyleft",
    "LGPL-2.1": "copyleft", "LGPL-3.0": "copyleft", "MPL-2.0": "copyleft",
    "EPL-2.0": "copyleft", "EPL-1.0": "copyleft", "OSL-3.0": "copyleft",
    "EUPL-1.2": "copyleft", "CDDL-1.0": "copyleft", "CeCILL-2.1": "copyleft",
    # 商用需授权（专有 / 源码可见但受限）
    "LicenseRef-Anthropic-Source-Available": "commercial",
    "LicenseRef-BeefTV-Source-Available-1.0": "commercial",
    "LicenseRef-BigBanana-Community-1.0": "commercial",
    "LicenseRef-cc-haha-Community-Source-1.1": "commercial",
    "LicenseRef-GSAP-Standard-No-Charge": "commercial",
    "LicenseRef-Hypit-Modified-Apache-2.0": "commercial",
    "LicenseRef-CreatorHub-Source-Available-NC": "commercial",
    "LicenseRef-MITNC-1.1": "commercial",
    "LicenseRef-Remotion-License": "commercial",
    "LicenseRef-MifBlender-Source-Available-1.0": "commercial",
    "LicenseRef-MIT-Commons-Clause": "commercial",
    "LicenseRef-NC-Learning": "commercial",
    "PolyForm-Noncommercial-1.0.0": "commercial",
    "Commercial": "commercial", "Proprietary": "commercial",
    "CC-BY-NC-4.0": "commercial", "CC-BY-NC-SA-4.0": "commercial",
    "BUSL-1.1": "commercial", "SSPL-1.0": "commercial",
    # 版权未声明
    "UNKNOWN": "unknown",
}
BUCKET_LABELS = {
    "open": "完全开源",
    "copyleft": "部分开源",
    "commercial": "商用需授权",
    "unknown": "版权未声明",
}


def license_bucket(spdx) -> str:
    if not spdx:
        return "unknown"
    return LICENSE_BUCKETS.get(str(spdx), "unknown")


VERIFY_BADGES = {
    "needs-review": ("待复核", "该条目待人工复核（许可证或分类需再确认），使用前先核对上游许可证。"),
    "blocked": ("暂不推荐", "该条目暂不推荐：上游已归档或核验未通过，使用前先看注意事项。"),
    "unverified": ("暂不推荐", "该条目尚未通过上游核验，使用前先自行核对。"),
}


def format_stars(stars) -> str:
    if not isinstance(stars, int):
        return ""
    return f"{stars / 1000:.1f}k" if stars >= 1000 else str(stars)


def build_detail(
    entry,
    cat_name: str,
    body_html: str,
    quickstart: str = "",
    verification_status: str = "verified",
    upstream: dict | None = None,
) -> str:
    meta = entry.meta
    repo = meta.get("repo") or ""
    homepage = meta.get("homepage") or ""
    repo_link = (
        f'<a class="button button-secondary" href="{repo}" target="_blank" rel="noopener">查看仓库 / 源码</a>'
        if repo
        else ""
    )
    homepage_link = (
        f'<a class="button button-ghost" href="{homepage}" target="_blank" rel="noopener">项目主页</a>'
        if homepage
        else ""
    )
    badge_label, note = VERIFY_BADGES.get(verification_status, ("", ""))
    verify_badge = (
        f'<span class="verify-badge verify-{verification_status}">{html.escape(badge_label)}</span>'
        if badge_label
        else ""
    )
    verify_note = (
        f'<p class="detail-verify-note">{html.escape(note)}</p>' if note else ""
    )
    upstream = upstream or {}
    parts = []
    if format_stars(upstream.get("stars")):
        parts.append(f"{format_stars(upstream.get('stars'))} stars")
    if upstream.get("checked_at") or upstream.get("snapshot_at"):
        parts.append(f"{upstream.get('checked_at') or upstream.get('snapshot_at')} 核验")
    if upstream.get("archived"):
        parts.append("已归档")
    upstream_line = (
        f'<p class="detail-upstream">上游状态：{" · ".join(parts)}</p>' if parts else ""
    )
    if quickstart.strip():
        quickstart_block = (
            '<div class="detail-quick">'
            '<p class="panel-label">上手命令</p>'
            '<div class="detail-quick-row">'
            f'<pre id="detail-quickstart-cmd"><code>{html.escape(quickstart.strip())}</code></pre>'
            '<button class="install-copy" type="button" data-copy-target="detail-quickstart-cmd">复制</button>'
            "</div></div>"
        )
    else:
        quickstart_block = ""
    # 手动替换占位符：避免 .format() 与模板内 <style> 的 CSS 花括号冲突
    fields = {
        "title": html.escape(str(meta.get("name_zh", entry.id))),
        "name_zh": html.escape(str(meta.get("name_zh", entry.id))),
        "name_en": html.escape(str(meta.get("name_en", ""))),
        "cat_name": html.escape(cat_name),
        "tier_label": html.escape("周边副清单" if entry.scope == "ecosystem" else TIER_LABELS.get(entry.tier, entry.tier)),
        "license": html.escape(str(meta.get("license", "未知"))),
        "license_bucket": license_bucket(meta.get("license")),
        "license_bucket_label": BUCKET_LABELS[license_bucket(meta.get("license"))],
        "mode_label": html.escape(MODE_LABELS.get(str(meta.get("mode", "")), str(meta.get("mode", "")))),
        "summary_zh": html.escape(str(meta.get("summary_zh", ""))),
        "repo_link": repo_link,
        "homepage_link": homepage_link,
        "verify_badge": verify_badge,
        "verify_note": verify_note,
        "upstream_line": upstream_line,
        "quickstart_block": quickstart_block,
        "added_at": html.escape(str(meta.get("added_at", ""))),
        "updated_at": html.escape(str(meta.get("updated_at", ""))),
        "body_html": body_html,
    }
    out = DETAIL_TEMPLATE
    for k, v in fields.items():
        out = out.replace("{" + k + "}", v)
    return out


def outputs_match(payload: dict, data_dir: Path, filename: str = "skills.json") -> bool:
    """详情页不再入库（部署时生成），漂移检查比对 JSON 数据产物（默认 skills.json）。"""
    data_file = data_dir / filename
    if not data_file.exists():
        return False
    try:
        current = json.loads(data_file.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return False
    current.pop("generated_at", None)
    expected = dict(payload)
    expected.pop("generated_at", None)
    return current == expected


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="生成 AstraCraft 静态预览站")
    parser.add_argument("--quiet", action="store_true")
    parser.add_argument("--check", action="store_true", help="检查生成产物是否漂移，不写盘")
    args = parser.parse_args(argv)
    quiet = args.quiet
    entries = discover_entries()
    verification, verified_at = load_verification()
    if not quiet:
        print(f"发现 {len(entries)} 个条目，核验快照 {len(verification)} 条")

    skills: list[dict] = []
    eco_items: list[dict] = []
    details: dict[str, str] = {}

    for entry in entries:
        meta = entry.meta
        cat_dir = entry.category_dir
        cat_name = CATEGORIES.get(cat_dir, (cat_dir,))[0]
        mode = str(meta.get("mode", ""))
        raw = entry.entry_file.read_text(encoding="utf-8")
        # 去 frontmatter
        body = raw.split("\n---", 1)[-1] if "\n---" in raw else raw
        body = body.lstrip("\n")
        body_html = md_to_html(body)
        quickstart = extract_action(body, mode)
        upstream = verification.get(entry.id)
        status = upstream.get("status") if upstream else "unverified"
        upstream_info = dict(upstream) if upstream else {}
        if verified_at:
            upstream_info.setdefault("checked_at", str(verified_at)[:10])

        detail_html = build_detail(
            entry, cat_name, body_html, quickstart=quickstart,
            verification_status=status, upstream=upstream_info,
        )
        details[f"{entry.id}.html"] = detail_html

        if entry.scope == "ecosystem":
            grp = entry.ecosystem_group
            eco_items.append(
                {
                    "id": entry.id,
                    "name_zh": meta.get("name_zh", entry.id),
                    "name_en": meta.get("name_en", ""),
                    "summary_zh": meta.get("summary_zh", ""),
                    "group": grp,
                    "group_label": ECOSYSTEM_GROUPS.get(grp, grp),
                    "mode": mode,
                    "mode_label": MODE_LABELS.get(mode, mode),
                    "license": meta.get("license", "未知"),
                    "license_bucket": license_bucket(meta.get("license")),
                    "repo": meta.get("repo", ""),
                    "homepage": meta.get("homepage", ""),
                    "stars": upstream.get("stars") if upstream else entry.stars(),
                    "archived": bool(upstream.get("archived")) if upstream else False,
                    "pushed_at": upstream.get("pushed_at") if upstream else "",
                    "verification_status": upstream.get("status") if upstream else "unverified",
                    "risk_notes": meta.get("risk_notes") or "",
                    "detail_url": f"skills/{entry.id}.html",
                    "source_url": f"{RAW_BASE}/{entry.rel_path}/{ENTRY_FILE}",
                }
            )
            continue

        skills.append(
            {
                "id": entry.id,
                "scope": entry.scope,
                "name_zh": meta.get("name_zh", entry.id),
                "name_en": meta.get("name_en", ""),
                "summary_zh": meta.get("summary_zh", ""),
                "summary_en": meta.get("summary_en", ""),
                "category_dir": cat_dir,
                "category_name": cat_name,
                "mode": mode,
                "mode_label": MODE_LABELS.get(mode, mode),
                "tags": normalize_tags(meta.get("tags"))[0],
                "languages": meta.get("languages") or [],
                "doc_languages": meta.get("doc_languages") or [],
                "license": meta.get("license", "未知"),
                "license_bucket": license_bucket(meta.get("license")),
                "homepage": meta.get("homepage", ""),
                "repo": meta.get("repo", ""),
                "tier": entry.tier,
                "tier_label": TIER_LABELS.get(entry.tier, entry.tier),
                "featured": bool(meta.get("featured", False)),
                "related": meta.get("related") or [],
                "aliases": meta.get("aliases") or [],
                "risk_notes": meta.get("risk_notes") or "",
                "added_at": str(meta.get("added_at", "")),
                "updated_at": str(meta.get("updated_at", "")),
                "verification_status": upstream.get("status") if upstream else "unverified",
                "health_score": upstream.get("health_score") if upstream else None,
                "stars": upstream.get("stars") if upstream else None,
                "checked_at": verified_at if upstream else None,
                "quickstart": quickstart,
                "detail_url": f"skills/{entry.id}.html",
                "source_url": f"{RAW_BASE}/{entry.rel_path}/{ENTRY_FILE}",
            }
        )
        if not quiet:
            print(f"  -> {entry.id}")

    # 主库为空的分类（如暂空的 ops-automation）不出现在首页分类筛选 chip 中
    categories = [
        {"dir": d, "name": n, "desc": desc}
        for d, (n, desc) in CATEGORIES.items()
        if any(s["category_dir"] == d for s in skills)
    ]
    payload = {
        "schema_version": SCHEMA_VERSION,
        "dataset_version": load_dataset_version().get("version"),
        "generated_at": GEN_AT,
        "count": len(skills),
        "modes": [
            {"value": mode, "label": MODE_LABELS[mode]}
            for mode in ("install", "connect", "deploy", "read")
        ],
        "categories": categories,
        "skills": skills,
    }
    eco_payload = {
        "generated_at": GEN_AT,
        "groups": [{"key": k, "label": v} for k, v in ECOSYSTEM_GROUPS.items()],
        "count": len(eco_items),
        "items": eco_items,
    }
    if args.check:
        if outputs_match(payload, DATA_DIR) and outputs_match(eco_payload, DATA_DIR, filename="ecosystem.json"):
            print(f"√ 站点产物与主库 {len(skills)} 条 + 副清单 {len(eco_items)} 条一致")
            return 0
        print("x 站点产物与条目数据已脱节。请执行 python scripts/gen_site.py")
        return 1

    DATA_DIR.mkdir(parents=True, exist_ok=True)
    SKILLS_DIR.mkdir(parents=True, exist_ok=True)
    for name, content in details.items():
        (SKILLS_DIR / name).write_text(content, encoding="utf-8", newline="\n")
    for stale in SKILLS_DIR.glob("*.html"):
        if stale.name not in details:
            stale.unlink()
    (DATA_DIR / "skills.json").write_text(
        json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8", newline="\n"
    )
    (DATA_DIR / "ecosystem.json").write_text(
        json.dumps(eco_payload, ensure_ascii=False, indent=2), encoding="utf-8", newline="\n"
    )

    if not quiet:
        print(f"\n生成完成：主库 {len(skills)} 条 + 副清单 {len(eco_items)} 条 -> site/data/ + site/skills/*.html")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
