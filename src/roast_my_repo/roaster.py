"""repo ref -> fetch facts + README -> grounded roast + real improvements.

The fetch is separated from the LLM so it's easy to test the roast path offline with fake facts,
and so the model only ever sees real repo data (it can't roast a repo that doesn't exist).
"""

from __future__ import annotations

from .client import LLMClient
from .github import RepoFacts, fetch_repo
from .models import Roast, RoastResult
from . import prompts


class Roaster:
    def __init__(self, client: LLMClient) -> None:
        self._client = client

    def roast_facts(self, facts: RepoFacts) -> RoastResult:
        summary = facts.summary()
        r: Roast = self._client.structured(
            schema=Roast, system=prompts.ROAST_SYSTEM, user=prompts.roast_user(summary)
        )
        return RoastResult(
            repo=f"{facts.owner}/{facts.repo}",
            grade=r.grade, roast=r.roast, strengths=r.strengths,
            improvements=r.improvements, verdict=r.verdict, facts=summary,
        )

    def roast(self, ref: str) -> RoastResult:
        return self.roast_facts(fetch_repo(ref))
