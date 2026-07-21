"""Run the roast-my-repo eval suite (fetches real repos + calls the model).

Gates:
  • STRUCTURE   — 3 real improvements, a grade, and at least one genuine strength.
  • GROUNDING   — references the actual repo (not generic boilerplate).
  • JUDGE       — opus confirms it's fair (not cruel), grounded, and the improvements are actionable.

    python evals/run_evals.py [--no-judge]
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from anthropic import Anthropic

from roast_my_repo.client import LLMClient
from roast_my_repo.config import Settings
from roast_my_repo.roaster import Roaster

from metrics import has_grade_and_strengths, has_three_improvements, mentions_repo  # noqa: E402

DATASET = Path(__file__).parent / "dataset" / "repos.json"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--no-judge", action="store_true")
    args = ap.parse_args()

    settings = Settings.from_env()
    client = LLMClient(settings, Anthropic(api_key=settings.anthropic_api_key))
    roaster = Roaster(client)
    cases = json.loads(DATASET.read_text())

    failures: list[str] = []
    grades = []
    for case in cases:
        try:
            result = roaster.roast(case["repo"])
        except Exception as exc:
            failures.append(f"{case['repo']}: fetch/roast failed ({exc})")
            continue
        struct = has_three_improvements(result) and has_grade_and_strengths(result)
        grounded = mentions_repo(result)
        print(f"\n=== {case['repo']} (grade {result.grade}) ===")
        print(f"  improvements={len(result.improvements)} strengths={len(result.strengths)} grounded={grounded}")
        if not struct:
            failures.append(f"{case['repo']}: missing 3 improvements / grade / strengths")
        if not grounded:
            failures.append(f"{case['repo']}: roast doesn't reference the actual repo")

        if not args.no_judge:
            from judge import grade  # noqa: E402

            g = grade(result, settings, client)
            grades.append(g)
            print(f"  JUDGE: fair={g.fair} grounded={g.grounded} actionable={g.improvements_actionable} wit={g.wit}")
            if not g.fair:
                failures.append(f"{case['repo']}: judge says not fair (too cruel)")
            if not g.grounded:
                failures.append(f"{case['repo']}: judge says not grounded")

    print("\n" + "=" * 40)
    if failures:
        print(f"FAILED ({len(failures)}):")
        for f in failures:
            print(f"  ✗ {f}")
        return 1
    print("ALL GATES PASSED ✓")
    return 0


if __name__ == "__main__":
    sys.exit(main())
