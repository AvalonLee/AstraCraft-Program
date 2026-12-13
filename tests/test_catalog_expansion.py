import json
from pathlib import Path

import pytest

from scripts._common import discover_entries
from scripts.select_candidates import CandidateCapacityError, select_candidates
from scripts.upstream_verify import licenses_agree


ROOT = Path(__file__).resolve().parents[1]
TARGETS = {"dev-engineering", "research-intel", "ops-automation", "agent-infra"}
TIER_RANK = {"watch": 0, "standard": 1, "core": 2}


def load_candidates() -> dict:
    return json.loads((ROOT / "verification/candidates.json").read_text(encoding="utf-8"))


def test_candidates_have_five_primary_and_two_fallback_per_category() -> None:
    data = load_candidates()
    assert set(data) == TARGETS
    for category, candidates in data.items():
        assert len([item for item in candidates if item["priority"] == "primary"]) == 5
        assert len([item for item in candidates if item["priority"] == "fallback"]) >= 2
        assert all(item["category"] == category for item in candidates)


def test_candidate_repositories_are_unique_github_urls() -> None:
    candidates = [item for values in load_candidates().values() for item in values]
    repos = [item["repo"] for item in candidates]
    assert len(repos) == len(set(repo.lower() for repo in repos))
    assert all(repo.startswith("https://github.com/") for repo in repos)


def test_selector_replaces_blocked_primary_only_with_same_category_fallback() -> None:
    data = load_candidates()
    statuses = {
        item["repo"]: ("blocked" if item["priority"] == "primary" and item["coverage_code"].endswith("-1") else "verified")
        for values in data.values()
        for item in values
    }

    selected = select_candidates(data, statuses, per_category=5)

    for category, items in selected.items():
        assert len(items) == 5
        assert all(item["category"] == category for item in items)
        assert all(statuses[item["repo"]] != "blocked" for item in items)


def test_selector_fails_when_category_has_insufficient_capacity() -> None:
    data = load_candidates()
    statuses = {item["repo"]: "blocked" for item in data["agent-infra"]}

    with pytest.raises(CandidateCapacityError) as exc:
        select_candidates({"agent-infra": data["agent-infra"]}, statuses, per_category=5)

    assert exc.value.code == "E_CATEGORY_CAPACITY"


def test_selector_matches_normalized_repository_urls() -> None:
    data = {"research-intel": [{"category":"research-intel","repo":"https://github.com/Future-House/paper-qa","priority":"primary","coverage_code":"research-1"}]}
    with pytest.raises(CandidateCapacityError):
        select_candidates(data, {"https://github.com/future-house/paper-qa": "blocked"}, per_category=1)


def test_expanded_entries_match_selected_upstream_snapshot() -> None:
    snapshot = json.loads((ROOT / "verification/upstream-snapshot.json").read_text(encoding="utf-8"))["entries"]
    entries = [entry for entry in discover_entries() if entry.category_dir in TARGETS]
    repos = [entry.meta["repo"].lower() for entry in entries]
    assert len(repos) == len(set(repo.lower() for repo in repos))
    by_repo = {value["repo"].lower(): value for value in snapshot.values()}
    for entry in entries:
        if entry.meta["repo"].lower() not in by_repo:
            continue  # 台架快照之外的人工新增条目，不作快照对账
        upstream = by_repo[entry.meta["repo"].lower()]
        if upstream["status"] == "blocked" or upstream["max_tier"] == "blocked":
            # 归档 / 阻断的上游只允许留在观察期。注意 2026-11-03 起「已处观察档的条目被上游归档」
            # 记 needs-review 而不再判 blocked，于是 status 与 max_tier 可能不同步（后者仍为 blocked），
            # 判定必须同时看两者，否则 TIER_RANK 会取到 'blocked' 而 KeyError。
            assert entry.tier == "watch"
            continue
        if upstream["license"] not in {"", "UNKNOWN", "NOASSERTION"}:
            assert licenses_agree(entry.meta["license"], upstream["license"])
        assert TIER_RANK[entry.tier] <= TIER_RANK[upstream["max_tier"]]
