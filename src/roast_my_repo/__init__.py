"""roast-my-repo — a witty-but-fair roast of any public GitHub repo.

Give it owner/repo; it fetches the repo's facts + README and returns a funny roast, honest
strengths, a letter grade, and — the actual value — 3 specific, actionable improvements, all
grounded in what the repo really is. Ships an eval harness (grounding + a fairness/usefulness judge)."""

from .client import LLMClient
from .config import Settings
from .github import RepoFacts, fetch_repo, parse_repo_ref
from .models import Roast, RoastResult
from .roaster import Roaster

__all__ = [
    "LLMClient",
    "Settings",
    "RepoFacts",
    "fetch_repo",
    "parse_repo_ref",
    "Roast",
    "RoastResult",
    "Roaster",
]
