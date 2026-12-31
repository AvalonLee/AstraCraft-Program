#!/usr/bin/env python3
"""把上游核验快照同步回 ENTRY.md 的 metrics / 归档说明，并输出漂移摘要报告。"""

from __future__ import annotations

import argparse
import json
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import yaml

try:
    from scripts._common import MODE_HEADINGS, discover_entries, extract_section_code
    from scripts.upstream_verify import UpstreamFacts, licenses_agree, normalize_github_repo, verify_entry
    from scripts.verify_upstreams import MANUAL_REVIEW_PATH, _manual_override, load_manual_review
except ModuleNotFoundError:  # direct: python scripts/sync_upstream_metrics.py
    from _common import MODE_HEADINGS, discover_entries, extract_section_code  # type: ignore[assignment]
    from upstream_verify import UpstreamFacts, licenses_agree, normalize_github_repo, verify_entry  # type: ignore[assignment]
    from verify_upstreams import MANUAL_REVIEW_PATH, _manual_override, load_manual_review  # type: ignore[assignment]


ARCHIVED_NOTE_PREFIX = "- **上游已归档（只读）**"
NOT_FOUND_NOTE_PREFIX = "- **上游仓库不可达（HTTP 404）**"
STALE_DAYS = 180


def _split_frontmatter(text: str) -> tuple[str, str]:
    if not text.startswith("---\n") or "\n---\n" not in text:
        raise ValueError("ENTRY.md missing YAML frontmatter")
    rest = text[4:]
    end = rest.index("\n---\n")
    return rest[:end], rest[end + 5 :]


def _join_frontmatter(fm: str, body: str) -> str:
    return f"---\n{fm}\n---\n{body}"


def _set_scalar_line(lines: list[str], key: str, rendered: str) -> None:
    for i, line in enumerate(lines):
        if line.startswith(f"{key}:") and (len(line) == len(key) + 1 or line[len(key) + 1] in " \t"):
            lines[i] = rendered
            return


def _upsert_bullet(body: str, prefix: str, bullet: str) -> str:
    """在「## 注意事项」下幂等插入/替换指定前缀的条目要点；小节不存在则追加到末尾。"""
    marker = "## 注意事项"
    lines = body.splitlines()
    try:
        start = next(i for i, line in enumerate(lines) if line.strip() == marker)
    except StopIteration:
        if lines and lines[-1].strip():
            lines.append("")
        lines.extend([marker, "", bullet])
        return "\n".join(lines) + "\n"

    end = len(lines)
    for j in range(start + 1, len(lines)):
        if lines[j].startswith("## "):
            end = j
            break

    existing_idx = next(
        (i for i in range(start + 1, end) if lines[i].startswith(prefix)), None
    )
    if existing_idx is not None:
        lines[existing_idx] = bullet
        return "\n".join(lines) + "\n"

    insert_at = start + 1
    while insert_at < end and not lines[insert_at].strip():
        insert_at += 1
    lines[insert_at:insert_at] = [bullet, ""]
    return "\n".join(lines) + "\n"


def sync_entry_text(text: str, item: dict[str, Any], checked_date: str) -> str:
    """按快照项回写 metrics；归档自动降 watch 并补正文/risk_notes 说明；404 补不可达说明。"""
    fm, body = _split_frontmatter(text)
    lines = fm.splitlines()
    meta = yaml.safe_load(fm) or {}

    issues = set(item.get("issues") or [])
    archived = bool(item.get("archived"))
    stars = item.get("stars")
    pushed_at = str(item.get("pushed_at") or "")

    metrics_lines = [
        "metrics:",
        f"  stars: {int(stars) if isinstance(stars, int) and stars >= 0 else 'null'}",
        f"  pushed_at: {json.dumps(pushed_at, ensure_ascii=False)}",
        f"  checked_at: {json.dumps(checked_date, ensure_ascii=False)}",
        f"  archived: {'true' if archived else 'false'}",
    ]
    m_start = next((i for i, line in enumerate(lines) if line.startswith("metrics:")), None)
    if m_start is None:
        insert_at = next(
            (i for i, line in enumerate(lines) if line.startswith(("related:", "aliases:", "risk_notes:", "added_at:"))),
            len(lines),
        )
        lines[insert_at:insert_at] = metrics_lines
    else:
        m_end = m_start + 1
        while m_end < len(lines) and (not lines[m_end].strip() or lines[m_end][0] in " \t"):
            m_end += 1
        lines[m_start:m_end] = metrics_lines

    if archived and meta.get("tier") != "watch":
        _set_scalar_line(lines, "tier", "tier: watch")

    risk_notes = str(meta.get("risk_notes") or "")
    if archived and "已归档" not in risk_notes:
        pushed_day = pushed_at[:10] if pushed_at else "未知"
        new_risk = f"上游仓库已归档（GitHub Archived 只读，最后推送 {pushed_day}），官方停止维护；{risk_notes}"
        for i, line in enumerate(lines):
            if line.startswith("risk_notes:"):
                lines[i] = "risk_notes: " + json.dumps(new_risk, ensure_ascii=False)
                break

    new_fm = "\n".join(lines)
    new_body = body
    if archived:
        pushed_day = pushed_at[:10] if pushed_at else "未知"
        new_body = _upsert_bullet(
            new_body,
            ARCHIVED_NOTE_PREFIX,
            f"{ARCHIVED_NOTE_PREFIX}：上游 GitHub 仓库已设为 Archived（只读归档，最后推送 {pushed_day}），官方不再维护；本条目仅作参考保留，不建议新项目采用。",
        )
    if "E_REPO_NOT_FOUND" in issues:
        new_body = _upsert_bullet(
            new_body,
            NOT_FOUND_NOTE_PREFIX,
            f"{NOT_FOUND_NOTE_PREFIX}：本次核验（{checked_date}）上游返回 404，疑似已删库、改名无跳转或转为私有，clone / 安装指令可能已失效；待维护者按移除机制处置。",
        )

    if new_fm != fm or new_body != body:
        lines = new_fm.splitlines()
        _set_scalar_line(lines, "updated_at", f'updated_at: "{checked_date}"')
        new_fm = "\n".join(lines)

    return _join_frontmatter(new_fm, new_body)


def bump_data_version(data: dict[str, Any], today: str, entry_count: int) -> dict[str, Any]:
    """版本号规则：YYMMDD + 字母后缀；同日递增字母，跨日从 a 起。"""
    yymmdd = today[2:].replace("-", "")
    current = str(data.get("version") or "")
    version = f"{yymmdd}a"
    if current.startswith(yymmdd):
        suffix = current[len(yymmdd) :] or "a"
        if len(suffix) == 1 and suffix.isalpha():
            version = f"{yymmdd}{chr(ord(suffix) + 1)}"
    updated = dict(data)
    updated.update(
        {
            "version": version,
            "updated_at": today,
            "entry_count": entry_count,
        }
    )
    return updated


def recompute_snapshot_statuses(
    snapshot: dict[str, Any],
    manual_review: dict[str, dict] | None = None,
    manual_review_path: Path = MANUAL_REVIEW_PATH,
) -> dict[str, Any]:
    """ENTRY.md 的 license / tier / repo / 安装指令变化后，离线重算快照核验结论（不重打网络）。"""
    manual_review = manual_review if manual_review is not None else load_manual_review(manual_review_path)
    meta_by_id = {e.id: e for e in discover_entries()}
    new_entries: dict[str, dict] = {}
    old_entries = snapshot.get("entries") or {}

    # 只保留当前仍存在的条目键，清除 --merge 或下架留下的孤儿/重复键
    for eid, entry in sorted(meta_by_id.items()):
        item = old_entries.get(eid)
        if not item:
            continue
        record = dict(item)
        issues_set = set(record.get("issues") or [])
        if issues_set & {"E_UPSTREAM_UNREACHABLE", "E_REPO_NOT_FOUND"} or not record.get("head_sha"):
            new_entries[eid] = record
            continue

        raw_text = Path(entry.entry_file).read_text(encoding="utf-8")
        parts = raw_text.split("\n---\n", 1)
        fm = yaml.safe_load(parts[0][4:]) or {}
        body = parts[1] if len(parts) == 2 else ""
        install_text = extract_section_code(body, MODE_HEADINGS.get(str(fm.get("mode", "")), ()))
        cat_entry = {
            "id": eid,
            "category": fm.get("category"),
            "tags": fm.get("tags") or [],
            "repo": fm.get("repo"),
            "license": fm.get("license", "UNKNOWN"),
            "tier": fm.get("tier"),
            "risk_notes": fm.get("risk_notes") or "",
            "install_text": install_text,
        }
        spdx = str(record.get("license") or "UNKNOWN")
        facts = UpstreamFacts(
            repo=normalize_github_repo(str(record["repo"])),
            head_sha=str(record.get("head_sha") or ""),
            archived=bool(record.get("archived")),
            stars=int(record.get("stars") or 0),
            pushed_at=str(record.get("pushed_at") or ""),
            has_readme=bool(record.get("has_readme", True)),
            api_license=spdx,
            text_license=spdx,
            topics=list(record.get("topics") or []),
            description=str(record.get("description") or ""),
            canonical_repo=str(record.get("canonical_repo") or record.get("repo")),
        )
        result = verify_entry(cat_entry, facts)
        declared = str(cat_entry["license"])
        prior_mr = record.get("manual_review")
        override = None
        if prior_mr and (manual_review.get(eid) or {}).get("license") == declared:
            # 刷新阶段已在线核验证据文件 blob SHA 通过的人工复核，离线重算时保留覆盖
            override = {"reviewed_at": prior_mr.get("reviewed_at"), "evidence": prior_mr.get("evidence")}
        else:
            override = _manual_override(cat_entry, facts, manual_review, None)
        status = "verified" if override else result.status
        record.pop("manual_review", None)
        record["repo"] = normalize_github_repo(str(record["repo"]))
        record["status"] = status
        record["health_score"] = result.health_score
        record["max_tier"] = result.max_tier
        record["issues"] = list(result.issue_codes)
        if override:
            record["manual_review"] = {
                "reviewed_at": override.get("reviewed_at"),
                "evidence": override.get("evidence"),
            }
        new_entries[eid] = record

    updated = dict(snapshot)
    updated["entries"] = new_entries
    return updated


def build_report(snapshot: dict[str, Any], checked_date: str, stale_days: int = STALE_DAYS) -> str:
    entries = {e.id: e for e in discover_entries()}
    snap_entries: dict[str, dict] = snapshot.get("entries") or {}
    statuses = Counter(v.get("status", "missing") for v in snap_entries.values())
    archived: list[tuple[str, dict, dict]] = []
    not_found: list[tuple[str, dict]] = []
    unreachable: list[tuple[str, dict]] = []
    renamed: list[tuple[str, str, str]] = []
    license_diffs: list[tuple[str, str, str]] = []
    stale: list[tuple[str, str, int, str]] = []
    issue_counter: Counter[str] = Counter()

    now = datetime.fromisoformat(f"{checked_date}T00:00:00+00:00")
    for eid, entry in entries.items():
        item = snap_entries.get(eid) or {}
        meta = yaml.safe_load(Path(entry.entry_file).read_text(encoding="utf-8").split("\n---\n", 1)[0][4:]) or {}
        if item.get("status") != "verified":
            for code in item.get("issues") or []:
                issue_counter[code] += 1
        if item.get("archived"):
            archived.append((eid, meta, item))
        issues = set(item.get("issues") or [])
        if "E_REPO_NOT_FOUND" in issues:
            not_found.append((eid, item))
        if "E_UPSTREAM_UNREACHABLE" in issues:
            unreachable.append((eid, item))
        canonical = str(item.get("canonical_repo") or item.get("repo") or "")
        repo = str(item.get("repo") or meta.get("repo") or "")
        if canonical and repo and canonical.lower() != repo.lower():
            renamed.append((eid, repo, canonical))

        declared = str(meta.get("license") or "UNKNOWN")
        detected = str(item.get("license") or "UNKNOWN")
        if (
            declared != detected
            and detected not in {"", "UNKNOWN", "NOASSERTION"}
            and not licenses_agree(declared, detected)
        ):
            license_diffs.append((eid, declared, detected))

        pushed = str(item.get("pushed_at") or "")
        if pushed and not item.get("archived"):
            dt = datetime.fromisoformat(pushed.replace("Z", "+00:00"))
            days = (now - dt).days
            if days >= stale_days:
                stale.append((eid, str(meta.get("tier")), days, pushed[:10]))

    lines = [
        f"## 上游数据同步报告（核验日期 {checked_date}）",
        "",
        f"- 条目总数：**{len(entries)}**（快照记录 {len(snap_entries)} 条）",
        f"- 核验状态：`verified` **{statuses.get('verified', 0)}** / `needs-review` **{statuses.get('needs-review', 0)}** / `blocked` **{statuses.get('blocked', 0)}** / 缺失 **{len(entries) - sum(statuses.values())}**",
        f"- 异常码分布：{', '.join(f'`{k}` {v}' for k, v in issue_counter.most_common()) or '无'}",
        "",
        "### 已归档上游（GitHub Archived）",
        "",
    ]
    if archived:
        lines += ["| 条目 id | 上游仓库 | Stars | 最后推送 | 当前评级 |", "|---|---|---:|---|---|"]
        for eid, meta, item in sorted(archived):
            lines.append(f"| `{eid}` | {item.get('repo')} | {item.get('stars')} | {str(item.get('pushed_at') or '')[:10]} | {meta.get('tier')} |")
    else:
        lines.append("- 无")

    lines += ["", "### 疑似删库 / 转私有（HTTP 404）", ""]
    if not_found:
        for eid, item in sorted(not_found):
            lines.append(f"- **`{eid}`**：<{item.get('repo')}>（快照已标 `blocked` / `E_REPO_NOT_FOUND`，建议按移除机制下架或核实新地址）")
    else:
        lines.append("- 本轮未发现 404 删库条目。")

    if unreachable:
        lines += ["", "### 网络不可达（非 404，已保留上次指标）", ""]
        for eid, item in sorted(unreachable):
            lines.append(f"- `{eid}`：<{item.get('repo')}>（{item.get('issues')}）")

    lines += ["", "### 上游改名 / 转移（`canonical_repo` 与当前 URL 不同）", ""]
    if renamed:
        for eid, old_repo, new_repo in sorted(renamed):
            lines.append(f"- `{eid}`：`{old_repo}` → **{new_repo}**")
    else:
        lines.append("- 无未处理的改名/转移。")

    lines += ["", "### 许可证标注与上游 API 差异（需结合 LICENSE 原文判断）", ""]
    if license_diffs:
        for eid, declared, detected in sorted(license_diffs):
            lines.append(f"- `{eid}`：条目 `{declared}` vs 上游 API `{detected}`")
    else:
        lines.append("- 无。")

    lines += ["", f"### 超过 {stale_days} 天未推送且未归档", ""]
    if stale:
        for eid, tier, days, day in sorted(stale, key=lambda x: -x[2]):
            lines.append(f"- `{eid}`（评级 `{tier}`）：{days} 天未推送，最后推送 {day}")
    else:
        lines.append("- 无")

    lines.append("")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="同步上游快照指标到 ENTRY.md 并生成报告")
    parser.add_argument("--snapshot", type=Path, default=Path("verification/upstream-snapshot.json"))
    parser.add_argument("--checked-date", default=datetime.now(timezone.utc).strftime("%Y-%m-%d"))
    parser.add_argument("--data-version", type=Path, default=Path("data-version.json"))
    parser.add_argument("--no-bump-version", action="store_true")
    parser.add_argument("--report", type=Path, help="Markdown 摘要报告输出路径")
    parser.add_argument("--check", action="store_true", help="只检查是否有变更，不写入文件")
    args = parser.parse_args(argv)

    snapshot = json.loads(args.snapshot.read_text(encoding="utf-8"))
    snap_entries: dict[str, dict] = snapshot.get("entries") or {}
    changed = 0
    for entry in discover_entries():
        if entry.scope != "main":
            # 副清单（scope=ecosystem）的星数与详情页直接读快照，不重写 ENTRY.md 的 metrics
            continue
        item = snap_entries.get(entry.id)
        if not item:
            continue
        path = Path(entry.entry_file)
        old_text = path.read_text(encoding="utf-8")
        new_text = sync_entry_text(old_text, item, args.checked_date)
        if new_text != old_text:
            changed += 1
            if not args.check:
                path.write_text(new_text, encoding="utf-8", newline="\n")

    recompute_input = json.loads(json.dumps(snapshot))
    recomputed = recompute_snapshot_statuses(recompute_input)
    # 保留可达性失败条目的占位键，但剔除已不在目录中的旧键
    valid_ids = {e.id for e in discover_entries()}
    recomputed["entries"] = {k: v for k, v in recomputed["entries"].items() if k in valid_ids}

    all_discovered = discover_entries()
    main_count = sum(1 for e in all_discovered if e.scope == "main")
    eco_count = len(all_discovered) - main_count
    version_changed = False
    if args.data_version.exists():
        version_data = json.loads(args.data_version.read_text(encoding="utf-8"))
        should_bump = not args.no_bump_version and not args.check and changed > 0
        counts_changed = version_data.get("main_count") != main_count or version_data.get("ecosystem_count") != eco_count
        if should_bump or (counts_changed and not args.check):
            if should_bump:
                version_data = bump_data_version(version_data, args.checked_date, len(valid_ids))
                version_changed = True
            version_data["main_count"] = main_count
            version_data["ecosystem_count"] = eco_count
            if not args.check:
                args.data_version.write_text(
                    json.dumps(version_data, ensure_ascii=False, indent=2) + "\n",
                    encoding="utf-8",
                    newline="\n",
                )

    if not args.check:
        args.snapshot.write_text(
            json.dumps(recomputed, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
            newline="\n",
        )

    report = build_report(recomputed, args.checked_date)
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(report, encoding="utf-8", newline="\n")
    print(f"Synced metrics into {changed} entries (check={args.check}); version_bumped={version_changed}")
    print(report)
    return int(bool(changed)) if args.check else 0


if __name__ == "__main__":
    raise SystemExit(main())
