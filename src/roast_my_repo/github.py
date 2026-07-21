"""Fetch a public GitHub repo's facts + README (no token needed for public repos).

We pull the repo metadata from the API and the README (decoded), then hand those FACTS to the
model — so the roast is grounded in what the repo actually is, not invented.
"""

from __future__ import annotations

import base64
import re
from dataclasses import dataclass, field

_REF = re.compile(r"(?:https?://github\.com/)?([\w.-]+)/([\w.-]+?)(?:\.git|/|$)")


def parse_repo_ref(ref: str) -> tuple[str, str]:
    """Accept 'owner/repo' or a full repo URL → (owner, repo)."""
    m = _REF.match(ref.strip())
    if not m:
        raise ValueError(f"Not a repo reference: {ref!r} (try owner/repo or a repo URL)")
    return m.group(1), m.group(2)


@dataclass
class RepoFacts:
    owner: str
    repo: str
    description: str = ""
    language: str = ""
    stars: int = 0
    forks: int = 0
    open_issues: int = 0
    topics: list[str] = field(default_factory=list)
    license: str = ""
    pushed_at: str = ""
    readme: str = ""

    def summary(self) -> str:
        topics = ", ".join(self.topics) or "none"
        readme = self.readme.strip()
        readme_note = f"{len(readme)} chars" if readme else "MISSING"
        return (
            f"{self.owner}/{self.repo}\n"
            f"description: {self.description or '(none)'}\n"
            f"primary language: {self.language or 'unknown'} · stars: {self.stars} · forks: {self.forks} · "
            f"open issues: {self.open_issues}\n"
            f"topics: {topics} · license: {self.license or 'none'} · last push: {self.pushed_at or 'unknown'}\n"
            f"README: {readme_note}\n\n--- README ---\n{readme[:6000] if readme else '(no README found)'}"
        )


def fetch_repo(ref: str, *, timeout: float = 15.0) -> RepoFacts:
    import httpx

    owner, repo = parse_repo_ref(ref)
    headers = {"User-Agent": "roast-my-repo/0.1", "Accept": "application/vnd.github+json"}
    with httpx.Client(timeout=timeout, follow_redirects=True, headers=headers) as c:
        r = c.get(f"https://api.github.com/repos/{owner}/{repo}")
        r.raise_for_status()
        d = r.json()
        facts = RepoFacts(
            owner=owner, repo=repo,
            description=d.get("description") or "",
            language=d.get("language") or "",
            stars=d.get("stargazers_count", 0),
            forks=d.get("forks_count", 0),
            open_issues=d.get("open_issues_count", 0),
            topics=d.get("topics", []) or [],
            license=(d.get("license") or {}).get("spdx_id") or "",
            pushed_at=(d.get("pushed_at") or "")[:10],
        )
        try:
            rr = c.get(f"https://api.github.com/repos/{owner}/{repo}/readme")
            if rr.status_code == 200:
                content = rr.json().get("content", "")
                facts.readme = base64.b64decode(content).decode("utf-8", errors="replace")
        except Exception:
            pass
    return facts
