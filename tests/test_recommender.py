import json
from pathlib import Path

import pytest

from scripts._common import discover_entries
from scripts.recommender import ProjectProfile, load_entries, recommend, score_entry


FIXTURES = Path(__file__).parent / "fixtures"
ROOT = Path(__file__).resolve().parents[1]
PUBLISHED_CATALOG = ROOT / "site/data/skills.json"

# 推荐器从发布产物读取的字段（与 gen_site.py 的 skills.json 契约对应）
RECOMMENDER_INPUT_FIELDS = {
    "id", "scope", "category_dir", "tags", "mode", "tier", "license",
    "license_bucket", "doc_languages", "stars", "risk_notes", "health_score",
    "verification_status",
}


def load_catalog() -> list[dict]:
    return json.loads((FIXTURES / "catalog/recommender-catalog.json").read_text(encoding="utf-8"))


def load_profile() -> ProjectProfile:
    return ProjectProfile.from_dict(
        json.loads((FIXTURES / "projects/dev.json").read_text(encoding="utf-8"))
    )


def test_score_explains_every_matching_signal() -> None:
    scored = score_entry(load_catalog()[0], load_profile())

    assert scored.score == 11
    assert scored.reasons == (
        "CATEGORY_MATCH:+3",
        "TAG_MATCH:python:+2",
        "TAG_MATCH:testing:+2",
        "MODE_MATCH:+1",
        "TIER_STANDARD:+1",
        "LICENSE_MATCH:+1",
        "DOC_LANGUAGE_MATCH:+1",
    )


def test_unknown_license_is_penalized_for_commercial_profile() -> None:
    scored = score_entry(load_catalog()[1], load_profile())
    assert "LICENSE_COMMERCIAL_RISK:-2" in scored.reasons


def test_commercial_bucket_is_penalized_without_spdx_id() -> None:
    entry = {
        "id": "poly",
        "category": "design-creative",
        "tags": [],
        "mode": "deploy",
        "tier": "standard",
        "license": "PolyForm-Noncommercial-1.0.0",
        "license_bucket": "commercial",
        "doc_languages": [],
    }
    commercial = ProjectProfile.from_dict({"commercial": True})
    assert "LICENSE_COMMERCIAL_RISK:-2" in score_entry(entry, commercial).reasons
    personal = ProjectProfile.from_dict({"commercial": False})
    assert "LICENSE_COMMERCIAL_RISK:-2" not in score_entry(entry, personal).reasons


def test_non_verified_entries_are_excluded() -> None:
    ids = [item.id for item in recommend(load_catalog(), load_profile(), limit=3)]
    assert "blocked-best-match" not in ids


def test_recommendation_is_limited_and_ranked() -> None:
    results = recommend(load_catalog(), load_profile(), limit=2)
    assert [item.id for item in results] == ["testing-pro", "testing-unknown"]


def test_watch_entries_are_excluded_from_recommendations() -> None:
    base = load_catalog()[0]
    watch = {**base, "id": "watch-best", "tier": "watch", "verification_status": "verified"}
    standard = {**base, "id": "standard-ok", "tier": "standard", "verification_status": "verified"}

    results = recommend([watch, standard], load_profile(), limit=5)

    assert [item.id for item in results] == ["standard-ok"]


def test_star_volume_is_a_weak_signal() -> None:
    base = {
        "id": "x", "category": "dev-engineering", "tags": [], "mode": "install",
        "tier": "standard", "license": "MIT", "doc_languages": [],
    }
    profile = ProjectProfile.from_dict({})
    baseline = score_entry({**base, "stars": None}, profile).score
    popular = score_entry({**base, "stars": 5000}, profile)
    low = score_entry({**base, "stars": 10}, profile)

    assert popular.score == baseline + 1
    assert "STARS_POPULAR:+1" in popular.reasons
    assert low.score == baseline - 1
    assert "STARS_LOW:-1" in low.reasons


def test_ties_use_health_then_id() -> None:
    base = load_catalog()[0]
    entries = [
        {**base, "id": "z-last", "health_score": 80},
        {**base, "id": "b-second", "health_score": 90},
        {**base, "id": "a-first", "health_score": 90},
    ]
    assert [item.id for item in recommend(entries, load_profile(), limit=3)] == [
        "a-first",
        "b-second",
        "z-last",
    ]


@pytest.mark.parametrize(
    ("category", "tags"),
    [
        ("agent-infra", ["dsh", "plugin"]),
        ("research-intel", ["research", "search"]),
    ],
)
def test_real_catalog_recalls_each_expanded_category(category: str, tags: list[str]) -> None:
    root = Path(__file__).resolve().parents[1]
    snapshot = json.loads((root / "verification/upstream-snapshot.json").read_text(encoding="utf-8"))["entries"]
    upstream_by_repo = {value["repo"].lower(): value for value in snapshot.values()}
    catalog = []
    for entry in discover_entries():
        upstream = upstream_by_repo.get(str(entry.meta.get("repo", "")).lower())
        if not upstream:
            continue
        catalog.append({
            **entry.meta,
            "category_dir": entry.category_dir,
            "verification_status": upstream["status"],
            "health_score": upstream["health_score"],
        })
    profile = ProjectProfile.from_dict({
        "categories": [category],
        "tags": tags,
        "desired_modes": ["install", "connect", "deploy", "read"],
        "commercial": False,
        "offline": False,
        "doc_languages": ["zh"],
    })

    category_entries = [c for c in catalog if c["category_dir"] == category]
    if len(category_entries) < 2:
        pytest.skip(f"分类 {category} 可用于召回验收的条目不足（{len(category_entries)}<2），跳过")

    results = recommend(catalog, profile, limit=3)

    by_id = {entry.meta["id"]: entry.category_dir for entry in discover_entries()}
    assert sum(by_id[result.id] == category for result in results) >= 2


def test_load_entries_accepts_published_contract(tmp_path: Path) -> None:
    path = tmp_path / "skills.json"
    path.write_text(json.dumps({"schema_version": 1, "skills": [{"id": "a"}]}), encoding="utf-8")

    assert load_entries(path) == [{"id": "a"}]


def test_recommender_excludes_ecosystem_scope_entries() -> None:
    entries = [
        {
            "id": "main-tool", "scope": "main", "category": "dev-engineering",
            "verification_status": "verified", "tier": "standard", "tags": ["mcp"],
        },
        {
            "id": "eco-tool", "scope": "ecosystem", "category": "dev-engineering",
            "verification_status": "verified", "tier": "standard", "tags": ["mcp"],
        },
    ]
    profile = ProjectProfile.from_dict({"tags": ["mcp"]})
    results = recommend(entries, profile, limit=5)
    assert [r.id for r in results] == ["main-tool"]


def test_category_signal_accepts_published_category_dir_and_legacy_key() -> None:
    """发布契约的字段名是 category_dir；旧夹具/输入里的 category 仍需兼容。"""
    profile = ProjectProfile.from_dict({"categories": ["dev-engineering"]})
    base = {"id": "x", "tags": [], "mode": "read", "tier": "standard", "license": "MIT", "doc_languages": []}

    published = score_entry({**base, "category_dir": "dev-engineering"}, profile)
    legacy = score_entry({**base, "category": "dev-engineering"}, profile)

    assert "CATEGORY_MATCH:+3" in published.reasons
    assert "CATEGORY_MATCH:+3" in legacy.reasons


def test_category_signal_matches_exactly_on_published_skills_json() -> None:
    """契约回归：拿真实发布产物（skills.json）喂推荐器，分类加分必须命中。"""
    entries = load_entries(PUBLISHED_CATALOG)
    target = "design-creative"
    profile = ProjectProfile.from_dict({"categories": [target]})

    results = recommend(entries, profile, limit=len(entries))
    matched = {r.id for r in results if "CATEGORY_MATCH:+3" in r.reasons}
    expected = {
        e["id"] for e in entries
        if e.get("category_dir") == target
        and e.get("scope", "main") == "main"
        and e.get("tier") != "watch"
        and e.get("verification_status") == "verified"
    }

    assert expected, "发布产物里应存在可推荐的 design-creative 条目"
    assert matched == expected


def test_published_skills_json_satisfies_recommender_contract() -> None:
    """契约防漂移：gen_site 输出的每条 skill 必须带齐推荐器读取的字段。"""
    entries = load_entries(PUBLISHED_CATALOG)
    assert entries
    for entry in entries:
        missing = RECOMMENDER_INPUT_FIELDS - set(entry)
        assert not missing, f"{entry.get('id')} 缺少推荐器字段：{sorted(missing)}"
