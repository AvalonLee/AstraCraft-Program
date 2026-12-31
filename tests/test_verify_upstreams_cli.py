import json
from pathlib import Path

from scripts import verify_upstreams
from scripts._common import discover_entries
from scripts.verify_upstreams import build_snapshot, candidate_entries, main, merge_snapshots, reconcile_placeholder_conflicts, write_snapshot_atomic


def healthy_payload() -> dict:
    return {
        "repo": "https://github.com/example/tool",
        "head_sha": "abc123",
        "archived": False,
        "stars": 12,
        "pushed_at": "2026-08-20T00:00:00Z",
        "has_readme": True,
        "api_license": "MIT",
        "text_license": "MIT",
        "topics": ["testing", "developer-tools"],
        "description": "Testing workflows",
    }


def catalog_entry(**overrides) -> dict:
    value = {
        "id": "tool",
        "category": "dev-engineering",
        "tags": ["testing"],
        "repo": "https://github.com/example/tool",
        "license": "MIT",
        "tier": "standard",
        "risk_notes": "",
        "install_text": "git clone https://github.com/example/tool",
    }
    value.update(overrides)
    return value


def test_build_snapshot_uses_injected_fetcher() -> None:
    calls = []

    def fetch(repo: str) -> dict:
        calls.append(repo)
        return healthy_payload()

    snapshot, exit_code = build_snapshot([catalog_entry()], fetch, "2026-08-27T00:00:00Z")

    assert calls == ["https://github.com/example/tool"]
    assert exit_code == 0
    assert snapshot["entries"]["tool"]["status"] == "verified"


def test_blocked_entry_makes_refresh_fail() -> None:
    payload = healthy_payload()
    payload["archived"] = True

    snapshot, exit_code = build_snapshot([catalog_entry()], lambda _: payload, "2026-08-27T00:00:00Z")

    assert exit_code == 1
    assert snapshot["entries"]["tool"]["status"] == "blocked"


def test_archived_watch_entry_does_not_block_refresh() -> None:
    payload = healthy_payload()
    payload["archived"] = True

    snapshot, exit_code = build_snapshot(
        [catalog_entry(tier="watch")], lambda _: payload, "2026-08-27T00:00:00Z"
    )

    assert exit_code == 0
    assert snapshot["entries"]["tool"]["status"] == "needs-review"
    assert snapshot["entries"]["tool"]["archived"] is True


def test_needs_review_is_reported_without_blocking_refresh() -> None:
    payload = healthy_payload()
    payload["api_license"] = "UNKNOWN"
    payload["text_license"] = "UNKNOWN"

    snapshot, exit_code = build_snapshot([catalog_entry()], lambda _: payload, "2026-08-27T00:00:00Z")

    assert exit_code == 0
    assert snapshot["entries"]["tool"]["status"] == "needs-review"


def test_manual_review_promotes_matching_entry_to_verified() -> None:
    payload = healthy_payload()
    payload["api_license"] = "UNKNOWN"
    payload["text_license"] = "UNKNOWN"
    review = {
        "tool": {
            "license": "MIT",
            "head_sha": "abc123",
            "reviewed_at": "2026-10-28",
            "evidence": "https://example.com/LICENSE",
        }
    }

    snapshot, exit_code = build_snapshot([catalog_entry()], lambda _: payload, "2026-10-28T00:00:00Z", review)

    record = snapshot["entries"]["tool"]
    assert exit_code == 0
    assert record["status"] == "verified"
    assert record["manual_review"]["evidence"] == "https://example.com/LICENSE"


def test_manual_review_expires_when_upstream_head_changes() -> None:
    payload = healthy_payload()
    payload["api_license"] = "UNKNOWN"
    payload["text_license"] = "UNKNOWN"
    payload["head_sha"] = "def456"
    review = {"tool": {"license": "MIT", "head_sha": "abc123", "reviewed_at": "2026-10-28", "evidence": "e"}}

    snapshot, _ = build_snapshot([catalog_entry()], lambda _: payload, "2026-10-28T00:00:00Z", review)

    record = snapshot["entries"]["tool"]
    assert record["status"] == "needs-review"
    assert "manual_review" not in record


def test_manual_review_survives_new_commits_when_evidence_file_unchanged() -> None:
    payload = healthy_payload()
    payload["api_license"] = "UNKNOWN"
    payload["text_license"] = "UNKNOWN"
    payload["head_sha"] = "def456"
    review = {
        "tool": {
            "license": "MIT",
            "head_sha": "abc123",
            "evidence_path": "LICENSE",
            "evidence_sha": "blob1",
            "reviewed_at": "2026-10-28",
            "evidence": "e",
        }
    }

    snapshot, _ = build_snapshot(
        [catalog_entry()],
        lambda _: payload,
        "2026-10-28T00:00:00Z",
        review,
        blob_sha=lambda _repo, _path: "blob1",
    )

    assert snapshot["entries"]["tool"]["status"] == "verified"


def test_manual_review_expires_when_evidence_file_changes() -> None:
    payload = healthy_payload()
    payload["api_license"] = "UNKNOWN"
    payload["text_license"] = "UNKNOWN"
    payload["head_sha"] = "def456"
    review = {
        "tool": {
            "license": "MIT",
            "head_sha": "abc123",
            "evidence_path": "LICENSE",
            "evidence_sha": "blob1",
            "reviewed_at": "2026-10-28",
            "evidence": "e",
        }
    }

    snapshot, _ = build_snapshot(
        [catalog_entry()],
        lambda _: payload,
        "2026-10-28T00:00:00Z",
        review,
        blob_sha=lambda _repo, _path: "blob2",
    )

    assert snapshot["entries"]["tool"]["status"] == "needs-review"


def test_manual_review_expires_when_entry_license_changes() -> None:
    payload = healthy_payload()
    payload["api_license"] = "UNKNOWN"
    payload["text_license"] = "UNKNOWN"
    review = {"tool": {"license": "Apache-2.0", "head_sha": "abc123", "reviewed_at": "2026-10-28", "evidence": "e"}}

    snapshot, _ = build_snapshot([catalog_entry()], lambda _: payload, "2026-10-28T00:00:00Z", review)

    assert snapshot["entries"]["tool"]["status"] == "needs-review"


def test_atomic_writer_replaces_snapshot(tmp_path: Path) -> None:
    path = tmp_path / "snapshot.json"
    path.write_text('{"old": true}', encoding="utf-8")

    write_snapshot_atomic(path, {"generated_at": "now", "entries": {}})

    assert json.loads(path.read_text(encoding="utf-8"))["generated_at"] == "now"
    assert not list(tmp_path.glob("*.tmp"))


def test_check_mode_does_not_write_snapshot(tmp_path: Path) -> None:
    catalog = tmp_path / "catalog.json"
    snapshot = tmp_path / "snapshot.json"
    catalog.write_text(json.dumps([catalog_entry()]), encoding="utf-8")
    snapshot.write_text(json.dumps({"generated_at": "old", "entries": {}}), encoding="utf-8")

    code = main(
        ["--check", "--catalog", str(catalog), "--snapshot", str(snapshot)],
        fetcher=lambda _: healthy_payload(),
    )

    assert code == 1
    assert json.loads(snapshot.read_text(encoding="utf-8"))["generated_at"] == "old"


def test_default_check_is_offline_when_snapshot_matches(tmp_path: Path, monkeypatch) -> None:
    catalog = tmp_path / "catalog.json"
    snapshot = tmp_path / "snapshot.json"
    catalog.write_text(json.dumps([catalog_entry()]), encoding="utf-8")
    snapshot.write_text(json.dumps({"generated_at":"now","entries":{"tool":{
        "repo":"https://github.com/example/tool","head_sha":"abc","status":"verified",
        "health_score":100,"max_tier":"core","issues":[]
    }}}), encoding="utf-8")
    monkeypatch.setattr(verify_upstreams, "fetch_github_facts", lambda _: (_ for _ in ()).throw(AssertionError("network used")))

    assert main(["--check", "--catalog", str(catalog), "--snapshot", str(snapshot)]) == 0


def test_refresh_mode_writes_snapshot(tmp_path: Path) -> None:
    catalog = tmp_path / "catalog.json"
    snapshot = tmp_path / "snapshot.json"
    catalog.write_text(json.dumps([catalog_entry()]), encoding="utf-8")

    code = main(
        ["--refresh", "--catalog", str(catalog), "--snapshot", str(snapshot)],
        fetcher=lambda _: healthy_payload(),
    )

    assert code == 0
    assert json.loads(snapshot.read_text(encoding="utf-8"))["entries"]["tool"]["status"] == "verified"


def test_github_fetcher_records_head_commit_sha(monkeypatch) -> None:
    calls = []

    def fake_request(url: str) -> dict:
        calls.append(url)
        if url.endswith("/readme"):
            return {"path": "README.md"}
        if "/commits/" in url:
            return {"sha": "deadbeef"}
        return {
            "default_branch": "main",
            "archived": False,
            "stargazers_count": 1,
            "pushed_at": "2026-08-20T00:00:00Z",
            "topics": [],
            "description": "tool",
            "license": {"spdx_id": "MIT"},
        }

    monkeypatch.setattr(verify_upstreams, "_request_json", fake_request)

    result = verify_upstreams.fetch_github_facts("https://github.com/example/tool")

    assert result["head_sha"] == "deadbeef"
    assert len(calls) == 3


def test_candidate_entries_build_auditable_catalog_records() -> None:
    candidates = {
        "agent-infra": [
            {"category": "agent-infra", "repo": "https://github.com/deepseek-ai/deepseek-harness", "priority": "primary", "coverage_code": "dsh-1"},
            {"category": "agent-infra", "repo": "https://github.com/example/fallback", "priority": "fallback", "coverage_code": "dsh-2"},
        ]
    }

    records = candidate_entries(candidates, priority="primary")

    assert records == [{
        "id": "deepseek-ai-deepseek-harness",
        "category": "agent-infra",
        "tags": ["dsh", "deepseek-harness", "plugin"],
        "repo": "https://github.com/deepseek-ai/deepseek-harness",
        "license": "UNKNOWN",
        "tier": "watch",
        "risk_notes": "安装第三方项目会写入本地环境，执行前需复核上游说明。",
        "install_text": "git clone https://github.com/deepseek-ai/deepseek-harness",
    }]


def test_candidate_ids_include_owner_to_avoid_repo_name_collisions() -> None:
    candidates = {
        "dev-engineering": [{"category":"dev-engineering","repo":"https://github.com/wshobson/agents","priority":"primary","coverage_code":"dev-1"}],
        "data-analytics": [{"category":"data-analytics","repo":"https://github.com/astronomer/agents","priority":"primary","coverage_code":"data-1"}],
    }
    records = candidate_entries(candidates)
    assert [item["id"] for item in records] == ["wshobson-agents", "astronomer-agents"]


def test_snapshot_merge_canonicalizes_old_repo_name_ids() -> None:
    old = {"generated_at":"old", "entries":{"agents":{"repo":"https://github.com/astronomer/agents","status":"verified"}}}
    fresh = {"generated_at":"new", "entries":{"wshobson-agents":{"repo":"https://github.com/wshobson/agents","status":"verified"}}}

    merged = merge_snapshots(old, fresh)

    assert set(merged["entries"]) == {"astronomer-agents", "wshobson-agents"}
    assert merged["generated_at"] == "new"


def test_reconcile_removes_only_obsolete_unknown_placeholder_conflict() -> None:
    snapshot = {"generated_at":"now", "entries":{
        "ok":{"repo":"https://github.com/example/ok","license":"MIT","status":"needs-review","issues":["E_LICENSE_CONFLICT"]},
        "real-conflict":{"repo":"https://github.com/example/bad","license":"MIT","status":"needs-review","issues":["E_LICENSE_CONFLICT","E_CATEGORY_LOW_CONFIDENCE"]}
    }}
    repaired = reconcile_placeholder_conflicts(snapshot)
    assert repaired["entries"]["ok"]["status"] == "verified"
    assert repaired["entries"]["ok"]["issues"] == []
    assert repaired["entries"]["real-conflict"]["status"] == "needs-review"


def test_entries_catalog_covers_all_entries() -> None:
    records = verify_upstreams.entries_catalog()

    assert len(records) == len(discover_entries())
    assert all(record["repo"].startswith("https://github.com/") for record in records)
    assert {record["category"] for record in records} <= {
        "writing-docs", "dev-engineering", "design-creative", "research-intel",
        "ops-automation", "business-office", "agent-infra", "meta-skillcraft",
    }


def test_request_json_retries_transient_network_error(monkeypatch) -> None:
    import urllib.error

    calls = []

    class Response:
        def __enter__(self):
            return self

        def __exit__(self, *_args):
            return False

        def read(self):
            return b'{"ok": true}'

    def fake_urlopen(_request, timeout):
        calls.append(timeout)
        if len(calls) == 1:
            raise urllib.error.URLError("handshake timed out")
        return Response()

    monkeypatch.setattr(verify_upstreams.urllib.request, "urlopen", fake_urlopen)
    monkeypatch.setattr(verify_upstreams.time, "sleep", lambda _seconds: None)

    assert verify_upstreams._request_json("https://api.github.com/example") == {"ok": True}
    assert len(calls) == 2


def test_build_snapshot_isolates_fetch_failures() -> None:
    def fetch(_repo: str) -> dict:
        raise RuntimeError("network reset")

    snapshot, exit_code = build_snapshot([catalog_entry()], fetch, "2026-10-28T00:00:00Z")

    assert exit_code == 0
    entry = snapshot["entries"]["tool"]
    assert entry["status"] == "needs-review"
    assert entry["issues"] == ["E_UPSTREAM_UNREACHABLE"]


def test_build_snapshot_preserves_previous_metrics_on_transient_failure() -> None:
    def fetch(_repo: str) -> dict:
        raise TimeoutError("handshake timeout")

    previous = {
        "tool": {
            "repo": "https://github.com/example/tool",
            "stars": 4321,
            "pushed_at": "2026-12-20T00:00:00Z",
            "archived": True,
            "license": "MIT",
            "has_readme": True,
        }
    }
    snapshot, exit_code = build_snapshot(
        [catalog_entry()], fetch, "2026-12-31T00:00:00Z", previous=previous
    )
    assert exit_code == 0
    entry = snapshot["entries"]["tool"]
    assert entry["status"] == "needs-review"
    assert entry["issues"] == ["E_UPSTREAM_UNREACHABLE"]
    assert entry["stars"] == 4321  # 不被错误清零
    assert entry["pushed_at"] == "2026-12-20T00:00:00Z"
    assert entry["archived"] is True  # 不因超时把归档标志改回 false


def test_build_snapshot_flags_404_as_not_found_blocked() -> None:
    import io
    import urllib.error

    def fetch(_repo: str) -> dict:
        raise urllib.error.HTTPError(
            "https://api.github.com/repos/example/tool", 404, "Not Found", {}, io.BytesIO(b"{}")
        )

    snapshot, exit_code = build_snapshot([catalog_entry()], fetch, "2026-12-31T00:00:00Z")
    assert exit_code == 1
    entry = snapshot["entries"]["tool"]
    assert entry["status"] == "blocked"
    assert entry["issues"] == ["E_REPO_NOT_FOUND"]
