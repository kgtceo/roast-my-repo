"""Offline test doubles — no API key, no network."""

from __future__ import annotations

import pytest

from roast_my_repo.config import Settings
from roast_my_repo.models import Roast


class FakeClient:
    def __init__(self, roast: Roast) -> None:
        self._roast = roast
        self.calls = 0

    def structured(self, *, schema, system, user, model=None):
        self.calls += 1
        return self._roast


@pytest.fixture
def settings() -> Settings:
    return Settings(anthropic_api_key="test-key")
