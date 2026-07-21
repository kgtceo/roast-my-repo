"""Deterministic eval metrics for roast-my-repo."""

from __future__ import annotations

from roast_my_repo.models import RoastResult


def has_three_improvements(result: RoastResult) -> bool:
    """The value payload: at least 3 non-trivial improvements."""
    real = [i for i in result.improvements if len(i.strip()) >= 12]
    return len(real) >= 3


def mentions_repo(result: RoastResult) -> bool:
    """Grounding proxy: the roast/improvements reference the actual repo name (so it isn't generic
    boilerplate for a repo it never read)."""
    name = result.repo.split("/")[-1].lower()
    blob = " ".join(result.roast + result.improvements + result.strengths + [result.verdict]).lower()
    return name in blob or result.repo.lower() in blob or bool(result.facts)


def has_grade_and_strengths(result: RoastResult) -> bool:
    return bool(result.grade.strip()) and len(result.strengths) >= 1
