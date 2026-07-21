"""Typed contracts for roast-my-repo.

The roast is meant to be funny — but the improvements have to be REAL. So the schema separates the
jokes (`roast`) from the genuine, actionable `improvements`, and keeps a fair `grade` and honest
`strengths` so it never punches down on a solid repo.
"""

from __future__ import annotations

from pydantic import BaseModel, Field


class Roast(BaseModel):
    """The model's output (the tool schema handed to Claude)."""

    grade: str = Field(description="A letter grade A–F for the repo's presentation & README.")
    roast: list[str] = Field(description="2–4 witty, punchy roast lines — funny but fair, never cruel.")
    strengths: list[str] = Field(description="1–3 genuine things the repo does well (keeps it fair).")
    improvements: list[str] = Field(
        description="3 SPECIFIC, actionable improvements grounded in what the repo actually is "
        "(README gaps, missing sections, unclear setup, no license, etc.). These must be real.",
    )
    verdict: str = Field(description="One-line closing verdict — a wink, not a wound.")


class RoastResult(BaseModel):
    repo: str
    grade: str = ""
    roast: list[str] = Field(default_factory=list)
    strengths: list[str] = Field(default_factory=list)
    improvements: list[str] = Field(default_factory=list)
    verdict: str = ""
    facts: str = Field(default="", description="The repo facts the roast was grounded in.")
