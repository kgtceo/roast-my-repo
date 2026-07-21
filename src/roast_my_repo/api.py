"""FastAPI wrapper: owner/repo → a grounded roast + real improvements."""

from __future__ import annotations

import os

import httpx
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from .config import Settings
from .github import fetch_repo, parse_repo_ref
from .models import RoastResult
from .roaster import Roaster

app = FastAPI(title="roast-my-repo", version="1.0.0")

_env_origins = [o.strip() for o in os.getenv("RM_CORS_ORIGINS", "").split(",") if o.strip()]
app.add_middleware(
    CORSMiddleware,
    allow_origins=_env_origins,
    allow_origin_regex=r"https://roast-my-repo[a-z0-9-]*\.vercel\.app|http://(localhost|127\.0\.0\.1):\d+",
    allow_methods=["*"],
    allow_headers=["*"],
)

_EXAMPLES = ["kgtceo/llm-red-team", "kgtceo/arch-review", "kgtceo/text-to-sql"]


class RoastRequest(BaseModel):
    repo: str = Field(..., min_length=3, max_length=200)


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.get("/api/examples")
def examples() -> dict:
    return {"examples": _EXAMPLES}


@app.post("/api/roast")
def roast(req: RoastRequest) -> RoastResult:
    try:
        parse_repo_ref(req.repo)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    try:
        settings = Settings.from_env()
    except RuntimeError as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc

    from .client import LLMClient

    roaster = Roaster(LLMClient(settings))
    try:
        facts = fetch_repo(req.repo)
    except httpx.HTTPStatusError as exc:
        code = exc.response.status_code
        detail = "Repo not found (is it public?)." if code == 404 else f"GitHub error ({code})."
        raise HTTPException(status_code=404 if code == 404 else 502, detail=detail) from exc
    except Exception as exc:
        raise HTTPException(status_code=502, detail=f"Could not fetch repo: {exc}") from exc
    return roaster.roast_facts(facts)
