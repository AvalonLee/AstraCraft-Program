#!/usr/bin/env python3
"""Deterministic catalog pre-ranking with explainable score reasons."""

from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from pathlib import Path


OPEN_LICENSES = {
    "MIT", "MIT-0", "Apache-2.0", "BSD-2-Clause", "BSD-3-Clause", "ISC",
    "CC0-1.0", "CC-BY-4.0", "MPL-2.0", "LGPL-3.0", "GPL-3.0", "AGPL-3.0",
}
RESTRICTED_LICENSES = {"UNKNOWN", "Commercial", "Proprietary", "CC-BY-NC-4.0"}


@dataclass(frozen=True)
class ProjectProfile:
    categories: tuple[str, ...]
    tags: tuple[str, ...]
    desired_modes: tuple[str, ...]
    commercial: bool
    offline: bool
    doc_languages: tuple[str, ...]

    @classmethod
    def from_dict(cls, value: dict) -> "ProjectProfile":
        return cls(
            tuple(value.get("categories") or []),
            tuple(sorted({str(tag).lower() for tag in value.get("tags") or []})),
            tuple(value.get("desired_modes") or []),
            bool(value.get("commercial")),
            bool(value.get("offline")),
            tuple(value.get("doc_languages") or []),
        )


@dataclass(frozen=True)
class ScoredEntry:
    id: str
    score: int
    health_score: int
    reasons: tuple[str, ...]

    def to_dict(self) -> dict:
        return {"id": self.id, "score": self.score, "health_score": self.health_score, "reasons": list(self.reasons)}


def entry_category(entry: dict) -> str:
    """发布契约（skills.json）以 category_dir 为分类字段；兼容夹具/历史输入中的 category。"""
    return str(entry.get("category_dir") or entry.get("category") or "")


def score_entry(entry: dict, profile: ProjectProfile) -> ScoredEntry:
    score = 0
    reasons: list[str] = []
    if entry_category(entry) in profile.categories:
        score += 3
        reasons.append("CATEGORY_MATCH:+3")
    for tag in sorted(set(entry.get("tags") or []) & set(profile.tags)):
        score += 2
        reasons.append(f"TAG_MATCH:{tag}:+2")
    if entry.get("mode") in profile.desired_modes:
        score += 1
        reasons.append("MODE_MATCH:+1")
    tier = entry.get("tier")
    if tier == "core":
        score += 2
        reasons.append("TIER_CORE:+2")
    elif tier == "standard":
        score += 1
        reasons.append("TIER_STANDARD:+1")
    license_id = str(entry.get("license", "UNKNOWN"))
    # 契约里有 license_bucket 就以它为准，否则退回按协议名判断
    bucket = str(entry.get("license_bucket") or "")
    if not bucket:
        bucket = "commercial" if license_id in RESTRICTED_LICENSES else "open" if license_id in OPEN_LICENSES else "unknown"
    if profile.commercial and bucket in {"commercial", "unknown"}:
        score -= 2
        reasons.append("LICENSE_COMMERCIAL_RISK:-2")
    elif bucket in {"open", "copyleft"}:
        score += 1
        reasons.append("LICENSE_MATCH:+1")
    if set(entry.get("doc_languages") or []) & set(profile.doc_languages):
        score += 1
        reasons.append("DOC_LANGUAGE_MATCH:+1")
    stars = entry.get("stars")
    if isinstance(stars, int):
        if stars >= 1000:
            score += 1
            reasons.append("STARS_POPULAR:+1")
        elif stars < 50:
            score -= 1
            reasons.append("STARS_LOW:-1")
    risk = str(entry.get("risk_notes") or "").lower()
    if profile.offline and any(word in risk for word in ("network", "联网", "cloud", "云端")):
        score -= 3
        reasons.append("RISK_CONFLICT:-3")
    return ScoredEntry(str(entry.get("id", "")), score, int(entry.get("health_score") or 0), tuple(reasons))


def recommend(entries: list[dict], profile: ProjectProfile, limit: int = 3) -> list[ScoredEntry]:
    # 观察期条目（watch）只进清单，不进推荐
    eligible = [
        entry for entry in entries
        if entry.get("scope", "main") == "main"
        and entry.get("verification_status") == "verified"
        and entry.get("tier") != "watch"
    ]
    scored = [score_entry(entry, profile) for entry in eligible]
    return sorted(scored, key=lambda item: (-item.score, -item.health_score, item.id))[:limit]


def load_entries(path: Path) -> list[dict]:
    """兼容发布契约（{skills: [...]}）与裸数组两种输入。"""
    data = json.loads(path.read_text(encoding="utf-8"))
    entries = data.get("skills") if isinstance(data, dict) else data
    if not isinstance(entries, list):
        raise ValueError("catalog must be a JSON array or {skills: [...]}")
    return entries


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="AstraCraft 确定性推荐初筛")
    parser.add_argument("--catalog", type=Path, required=True)
    parser.add_argument("--profile", type=Path, required=True)
    parser.add_argument("--limit", type=int, default=3)
    args = parser.parse_args(argv)
    entries = load_entries(args.catalog)
    profile = ProjectProfile.from_dict(json.loads(args.profile.read_text(encoding="utf-8")))
    print(json.dumps([item.to_dict() for item in recommend(entries, profile, args.limit)], ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
