"""Offline tests — repo-ref parsing, facts summary, and the roast path (fake client + fake facts)."""

from __future__ import annotations

import pytest
from conftest import FakeClient

from roast_my_repo.github import RepoFacts, parse_repo_ref
from roast_my_repo.models import Roast
from roast_my_repo.roaster import Roaster


def test_parse_repo_ref():
    assert parse_repo_ref("kgtceo/arch-review") == ("kgtceo", "arch-review")
    assert parse_repo_ref("https://github.com/kgtceo/text-to-sql") == ("kgtceo", "text-to-sql")
    assert parse_repo_ref("https://github.com/kgtceo/llm-red-team.git") == ("kgtceo", "llm-red-team")
    with pytest.raises(ValueError):
        parse_repo_ref("not-a-ref")


def test_facts_summary_includes_readme_state():
    f = RepoFacts(owner="a", repo="b", description="cool", language="Python", readme="# Hi\nSome docs")
    s = f.summary()
    assert "a/b" in s and "Python" in s and "Some docs" in s
    f2 = RepoFacts(owner="a", repo="b")
    assert "MISSING" in f2.summary()


def test_short_readme_is_shown_in_full_without_a_truncation_marker():
    # a normal-sized README must never look truncated (that caused false "cuts off mid-sentence" roasts)
    f = RepoFacts(owner="a", repo="b", readme="# Tool\n\nRun `npm run dev` — open http://localhost:3000\n")
    s = f.summary()
    assert "localhost:3000" in s  # the full line survives, not "localhost:30"
    assert "truncated" not in s.lower()
    assert "shown in full" in s


def test_huge_readme_is_truncated_on_a_line_boundary_with_a_clear_marker():
    huge = "".join(f"line {i} with some words\n" for i in range(4000))  # well over the limit
    s = RepoFacts(owner="a", repo="b", readme=huge).summary()
    assert "truncated here for length" in s          # the model is told the cut is an artifact
    assert "artifact of this tool, NOT a defect" in s
    # the visible text ends on a whole line, not mid-word
    body = s.split("--- README ---\n", 1)[1]
    before_marker = body.split("[… README truncated", 1)[0].rstrip()
    assert before_marker.endswith("words")


def test_roast_path_maps_fields():
    facts = RepoFacts(owner="kgtceo", repo="arch-review", readme="# arch-review\nA reviewer.")
    roast = Roast(
        grade="A", roast=["tidy"], strengths=["clear README"],
        improvements=["add screenshots", "add a demo link", "add badges"],
        verdict="solid",
    )
    result = Roaster(FakeClient(roast)).roast_facts(facts)
    assert result.repo == "kgtceo/arch-review"
    assert result.grade == "A"
    assert len(result.improvements) == 3
    assert "arch-review" in result.facts
