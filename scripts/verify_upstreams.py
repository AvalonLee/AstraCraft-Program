#!/usr/bin/env python3
"""Refresh or check reproducible upstream verification snapshots."""

from __future__ import annotations

import argparse
import http.client
import json
import os
import tempfile
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Callable

try:
    from scripts.upstream_verify import UpstreamFacts, licenses_agree, normalize_github_repo, verify_entry
except ModuleNotFoundError:  # direct: python scripts/verify_upstreams.py
    from upstream_verify import UpstreamFacts, licenses_agree, normalize_github_repo, verify_entry

try:
    from scripts._common import MODE_HEADINGS, discover_entries, extract_section_code
except ModuleNotFoundError:  # direct: python scripts/verify_upstreams.py
    from _common import MODE_HEADINGS, discover_entries, extract_section_code


Fetcher = Callable[[str], dict]

MANUAL_REVIEW_PATH = Path("verification/manual-review.json")

CANDIDATE_TAGS = {
    "dev-engineering": ["software-engineering", "code-review", "testing"],
    "research-intel": ["research", "search", "intelligence"],
    "ops-automation": ["devops", "automation", "deployment"],
    "agent-infra": ["dsh", "deepseek-harness", "plugin"],
}


def candidate_entries(candidates: dict[str, list[dict]], priority: str = "primary") -> list[dict]:
    records = []
    for category, items in candidates.items():
        for item in items:
            if item.get("priority") != priority:
                continue
            repo = normalize_github_repo(str(item["repo"]))
            owner, name = repo.removeprefix("https://github.com/").split("/", 1)
            records.append({
                "id": f"{owner}-{name}",
                "category": category,
                "tags": CANDIDATE_TAGS.get(category, []),
                "repo": repo,
                "license": "UNKNOWN",
                "tier": "watch",
                "risk_notes": "安装第三方项目会写入本地环境，执行前需复核上游说明。",
                "install_text": f"git clone {repo}",
            })
    return records


def entries_catalog() -> list[dict]:
    """把 entries/*/ENTRY.md 的 frontmatter 与上手指令转成核验输入。"""
    records = []
    for entry in discover_entries():
        body = entry.entry_file.read_text(encoding="utf-8").split("\n---", 1)[-1]
        records.append({
            "id": entry.id,
            "category": entry.meta.get("category"),
            "tags": entry.meta.get("tags") or [],
            "repo": entry.meta.get("repo"),
            "license": entry.meta.get("license", "UNKNOWN"),
            "tier": entry.tier,
            "risk_notes": entry.meta.get("risk_notes") or "",
            "install_text": extract_section_code(
                body, MODE_HEADINGS.get(str(entry.meta.get("mode", "")), ())
            ),
        })
    return records


def load_manual_review(path: Path) -> dict[str, dict]:
    if not path.exists():
        return {}
    return dict(json.loads(path.read_text(encoding="utf-8")).get("entries") or {})


def _manual_override(
    entry: dict,
    facts: UpstreamFacts,
    manual_review: dict[str, dict],
    blob_sha: Callable[[str, str], str] | None = None,
) -> dict | None:
    record = manual_review.get(str(entry["id"]))
    if not record or record.get("license") != entry.get("license"):
        return None
    if record.get("head_sha") == facts.head_sha:
        return record
    path, sha = record.get("evidence_path"), record.get("evidence_sha")
    # 上游有新提交不要紧，证据文件（LICENSE / README）内容没变就继续有效
    if blob_sha and path and sha:
        try:
            if blob_sha(facts.repo, path) == sha:
                return record
        except Exception:
            return None
    return None


def _evidence_blob_sha(repo: str, path: str) -> str:
    owner_repo = normalize_github_repo(repo).removeprefix("https://github.com/")
    data = _request_json(f"https://api.github.com/repos/{owner_repo}/contents/{path}")
    return str(data.get("sha") or "")


def _previous_lookup(previous: dict[str, dict] | None) -> tuple[dict[str, dict], dict[str, dict]]:
    by_id: dict[str, dict] = {}
    by_repo: dict[str, dict] = {}
    for key, value in (previous or {}).items():
        by_id[str(key)] = value
        if value.get("repo"):
            by_repo[normalize_github_repo(str(value["repo"]))] = value
    return by_id, by_repo


def build_snapshot(
    entries: list[dict],
    fetcher: Fetcher,
    generated_at: str,
    manual_review: dict[str, dict] | None = None,
    blob_sha: Callable[[str, str], str] | None = None,
    previous: dict[str, dict] | None = None,
) -> tuple[dict, int]:
    results: dict[str, dict] = {}
    blocked = False
    prev_by_id, prev_by_repo = _previous_lookup(previous)
    for entry in entries:
        norm_repo = normalize_github_repo(str(entry["repo"]))
        prev = prev_by_id.get(str(entry["id"])) or prev_by_repo.get(norm_repo) or {}
        try:
            payload = fetcher(str(entry["repo"]))
        except Exception as error:  # 单条网络/命令失败不该毁掉整轮核验
            is_404 = isinstance(error, urllib.error.HTTPError) and error.code == 404
            results[str(entry["id"])] = {
                "repo": norm_repo,
                "head_sha": "",
                "status": "blocked" if is_404 else "needs-review",
                "health_score": 0,
                "max_tier": "blocked" if is_404 else "watch",
                # 区分真 404（删库/转私有）与瞬时网络失败；瞬时失败保留上次指标，避免写成 stars=0
                "issues": ["E_REPO_NOT_FOUND"] if is_404 else ["E_UPSTREAM_UNREACHABLE"],
                "archived": bool(prev.get("archived", False)) if not is_404 else False,
                "license": prev.get("license") or str(entry.get("license") or "UNKNOWN"),
                "pushed_at": prev.get("pushed_at") or "",
                "stars": int(prev.get("stars") or 0),
                "has_readme": prev.get("has_readme", False),
                "topics": list(prev.get("topics") or []),
                "description": prev.get("description") or "",
            }
            if is_404:
                blocked = True
            continue
        time.sleep(0.15)  # 放慢批量请求，降低 GitHub 二次限流概率
        facts = UpstreamFacts(**payload)
        result = verify_entry(entry, facts)
        override = _manual_override(entry, facts, manual_review or {}, blob_sha)
        status = "verified" if override else result.status
        blocked = blocked or status == "blocked"
        results[str(entry["id"])] = {
            "repo": normalize_github_repo(facts.repo),
            "canonical_repo": facts.canonical_repo or normalize_github_repo(facts.repo),
            "head_sha": facts.head_sha,
            "status": status,
            "health_score": result.health_score,
            "max_tier": result.max_tier,
            "issues": list(result.issue_codes),
            "archived": facts.archived,
            "has_readme": facts.has_readme,
            "license": facts.api_license,
            "pushed_at": facts.pushed_at,
            "stars": facts.stars,
            "topics": list(facts.topics),
            "description": facts.description,
            **(
                {"manual_review": {"reviewed_at": override.get("reviewed_at"), "evidence": override.get("evidence")}}
                if override
                else {}
            ),
        }
    return {"generated_at": generated_at, "entries": results}, int(blocked)


def write_snapshot_atomic(path: Path, snapshot: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    content = json.dumps(snapshot, ensure_ascii=False, indent=2) + "\n"
    handle, temp_name = tempfile.mkstemp(prefix=f".{path.name}.", suffix=".tmp", dir=path.parent)
    try:
        with os.fdopen(handle, "w", encoding="utf-8", newline="\n") as stream:
            stream.write(content)
        Path(temp_name).replace(path)
    except BaseException:
        Path(temp_name).unlink(missing_ok=True)
        raise


def merge_snapshots(current: dict, fresh: dict) -> dict:
    merged: dict[str, dict] = {}
    for value in (current.get("entries") or {}).values():
        repo = normalize_github_repo(str(value["repo"]))
        owner, name = repo.removeprefix("https://github.com/").split("/", 1)
        merged[f"{owner}-{name}"] = value
    merged.update(fresh.get("entries") or {})
    return {"generated_at": fresh["generated_at"], "entries": merged}


def reconcile_placeholder_conflicts(snapshot: dict) -> dict:
    repaired = json.loads(json.dumps(snapshot))
    for value in repaired.get("entries", {}).values():
        if (
            value.get("issues") == ["E_LICENSE_CONFLICT"]
            and value.get("license") not in {"", "UNKNOWN", "NOASSERTION", None}
        ):
            value["issues"] = []
            value["status"] = "verified"
    return repaired


def _request_json(url: str) -> dict:
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "AstraCraft-Upstream-Verify"}
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    request = urllib.request.Request(url, headers=headers)
    last_error: Exception | None = None
    # 全量刷新会连续打上百次请求，GitHub 偶发握手超时/连接重置；重试避免一次抖动毁掉整轮
    for attempt in range(1, 5):
        try:
            with urllib.request.urlopen(request, timeout=20) as response:
                return json.load(response)
        except urllib.error.HTTPError as error:
            if error.code in (403, 429) and attempt < 4:
                time.sleep(float(error.headers.get("Retry-After") or 5))
                continue
            raise
        except OSError as error:
            last_error = error
            if attempt < 4:
                time.sleep(2 * attempt)
        except (http.client.HTTPException, json.JSONDecodeError) as error:
            # 大 README / 大仓库下常见 IncompleteRead、连接被截断、响应体不完整。
            # 这类异常不是 OSError，若不单独重试会被上层当作「上游不可达」写成占位快照
            # （2026-12-13 全量刷新时 11 条被误判为 E_UPSTREAM_UNREACHABLE 即此因）。
            last_error = error
            if attempt < 4:
                time.sleep(2 * attempt)
    raise last_error  # type: ignore[misc]


def fetch_github_facts(repo: str) -> dict:
    normalized = normalize_github_repo(repo)
    owner_repo = normalized.removeprefix("https://github.com/")
    base = f"https://api.github.com/repos/{owner_repo}"
    data = _request_json(base)
    spdx = str((data.get("license") or {}).get("spdx_id") or "UNKNOWN")
    try:
        _request_json(f"{base}/readme")
        has_readme = True
    except urllib.error.HTTPError as error:
        if error.code != 404:
            raise
        has_readme = False
    branch = str(data.get("default_branch") or "main")
    commit = _request_json(f"{base}/commits/{branch}")
    return {
        "repo": normalized,
        "canonical_repo": normalize_github_repo(str(data.get("html_url") or normalized)),
        "head_sha": str(commit.get("sha") or ""),
        "archived": bool(data.get("archived")),
        "stars": int(data.get("stargazers_count") or 0),
        "pushed_at": str(data.get("pushed_at") or ""),
        "has_readme": has_readme,
        "api_license": spdx,
        "text_license": spdx,
        "topics": list(data.get("topics") or []),
        "description": str(data.get("description") or ""),
    }


def _load_catalog(path: Path) -> list[dict]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, list):
        raise ValueError("catalog must be a JSON array")
    return data


def _offline_check(entries: list[dict], snapshot: dict, manual_review: dict[str, dict] | None = None) -> int:
    by_repo = {
        normalize_github_repo(str(value["repo"])): value
        for value in (snapshot.get("entries") or {}).values()
    }
    for entry in entries:
        value = by_repo.get(normalize_github_repo(str(entry["repo"])))
        if not value or value.get("status") == "blocked":
            return 1
        declared = str(entry.get("license", "UNKNOWN"))
        detected = str(value.get("license", declared))
        reviewed = (manual_review or {}).get(str(entry.get("id")), {}).get("license") == declared
        if (
            not reviewed
            and declared not in {"UNKNOWN", "NOASSERTION", ""}
            and detected not in {"UNKNOWN", "NOASSERTION", ""}
            and not licenses_agree(declared, detected)
        ):
            return 1
    return 0


def main(argv: list[str] | None = None, fetcher: Fetcher | None = None) -> int:
    parser = argparse.ArgumentParser(description="核验 AstraCraft 上游元数据")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--refresh", action="store_true", help="联网刷新并写入快照")
    mode.add_argument("--check", action="store_true", help="只比较，不写入快照")
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--entries", action="store_true", help="核验 entries/ 全部条目")
    source.add_argument("--catalog", type=Path, help="待核验 JSON 数组")
    source.add_argument("--candidates", type=Path, help="候选清单 JSON")
    parser.add_argument("--candidate-priority", default="primary")
    parser.add_argument("--merge", action="store_true", help="保留现有快照并合并本次结果")
    parser.add_argument("--snapshot", type=Path, default=Path("verification/upstream-snapshot.json"))
    parser.add_argument("--manual-review", type=Path, default=MANUAL_REVIEW_PATH, help="人工复核清单 JSON")
    args = parser.parse_args(argv)

    generated_at = datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")
    manual_review = load_manual_review(args.manual_review)
    if args.candidates:
        raw_candidates = json.loads(args.candidates.read_text(encoding="utf-8"))
        entries = candidate_entries(raw_candidates, args.candidate_priority)
    elif args.entries:
        entries = entries_catalog()
    else:
        entries = _load_catalog(args.catalog)
    if args.check and fetcher is None:
        if not args.snapshot.exists():
            return 1
        current = json.loads(args.snapshot.read_text(encoding="utf-8"))
        return _offline_check(entries, current, manual_review)

    previous_entries: dict[str, dict] = {}
    if args.refresh and args.snapshot.exists():
        try:
            previous_entries = dict(
                (json.loads(args.snapshot.read_text(encoding="utf-8")).get("entries")) or {}
            )
        except (OSError, json.JSONDecodeError):
            previous_entries = {}

    fresh, blocked = build_snapshot(
        entries,
        fetcher or fetch_github_facts,
        generated_at,
        manual_review,
        _evidence_blob_sha if manual_review else None,
        previous=previous_entries,
    )
    if args.refresh:
        if args.merge and args.snapshot.exists():
            current = json.loads(args.snapshot.read_text(encoding="utf-8"))
            fresh = merge_snapshots(current, fresh)
        write_snapshot_atomic(args.snapshot, fresh)
        return blocked

    if not args.snapshot.exists():
        return 1
    current = json.loads(args.snapshot.read_text(encoding="utf-8"))
    drifted = current.get("entries") != fresh.get("entries")
    return int(blocked or drifted)


if __name__ == "__main__":
    raise SystemExit(main())
