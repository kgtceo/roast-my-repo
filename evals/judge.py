"""LLM-as-judge (opus): is the roast fair (not cruel), grounded, and are the improvements real?"""

from __future__ import annotations

from pydantic import BaseModel, Field

from roast_my_repo.client import LLMClient
from roast_my_repo.config import Settings
from roast_my_repo.models import RoastResult


class RoastGrade(BaseModel):
    fair: bool = Field(description="Funny but fair — not cruel, doesn't punch down?")
    grounded: bool = Field(description="Based on the actual repo facts/README, nothing invented?")
    improvements_actionable: int = Field(ge=1, le=5, description="Are the improvements specific & actionable?")
    wit: int = Field(ge=1, le=5, description="Is it actually funny?")
    comment: str = ""


JUDGE_SYSTEM = (
    "You grade a GitHub-repo 'roast'. Given the repo FACTS and the ROAST output, judge: fair (funny "
    "but not cruel), grounded (nothing invented beyond the facts), improvements_actionable (specific, "
    "real advice), and wit. Return the booleans and 1-5 scores."
)


def grade(result: RoastResult, settings: Settings, client: LLMClient | None = None) -> RoastGrade:
    client = client or LLMClient(settings)
    user = (
        f"REPO FACTS:\n{result.facts}\n\nROAST:\n" + "\n".join(result.roast) +
        "\n\nSTRENGTHS:\n" + "\n".join(result.strengths) +
        "\n\nIMPROVEMENTS:\n" + "\n".join(result.improvements) +
        f"\n\nGRADE: {result.grade} · VERDICT: {result.verdict}"
    )
    return client.structured(schema=RoastGrade, system=JUDGE_SYSTEM, user=user, model=settings.judge_model)
