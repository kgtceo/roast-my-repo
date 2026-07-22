# roast-my-repo 🔥

### ▶ Live demo: **[roast-my-repo.kareemghazal.com](https://roast-my-repo.kareemghazal.com)**

Type any public repo (`owner/repo`) and get the grade, the roast, and 3 real improvements.
(First run ~10–20s.)

![roast-my-repo: a letter grade, a witty roast, honest strengths, and three real improvements for a GitHub repo](docs/images/screenshot.png)

**How it works** — input → pipeline → output, with the eval harness that measures it:

![roast-my-repo — architecture and eval harness](docs/images/architecture.png)

Give it a public GitHub repo (`owner/repo`); it fetches the repo's **real facts + README** and hands
back a witty roast, honest strengths, a letter grade, and — the part that's actually useful — **3
specific, actionable improvements.**

It's the fun one, but it's built like the serious ones. The roast is **grounded**: the model only
ever sees the repo's real metadata and README, so it can't invent features or problems — if the
README is missing, *that's* the joke (and the fix). And there's an **eval harness**: it checks the
output has 3 real improvements + a grade + genuine strengths, references the actual repo, and an
opus judge confirms it's **fair (not cruel), grounded, and actionable.**

## Quickstart

```bash
pip install -e .
cp .env.example .env   # add ANTHROPIC_API_KEY

roast-my-repo roast kgtceo/llm-red-team
roast-my-repo roast https://github.com/kgtceo/arch-review
```

## Evals

```bash
python evals/run_evals.py             # structure / grounding + an opus fairness judge
python evals/run_evals.py --no-judge
```

- **Structure** — 3 real improvements, a grade, at least one genuine strength.
- **Grounding** — references the actual repo (not generic boilerplate).
- **Judge** — opus confirms it's fair, grounded, and the improvements are actionable.

**Latest run (claude-sonnet-4-6, opus fairness judge):** all gates pass — three repos graded (A-, B+, D), each with a letter grade, 3 grounded and actionable improvements, and at least one genuine strength.

## Tests

```bash
pytest -q   # offline: repo-ref parsing, the facts summary, and the roast path (fake client + facts)
```

## Web

`web/` — a Next.js UI: type a repo, get the grade, the roast, the strengths, and the real
improvements.

Run it locally in two terminals:

```bash
# terminal 1 — the API
pip install -e .
cp .env.example .env                  # add ANTHROPIC_API_KEY
python -m uvicorn roast_my_repo.api:app --port 8000

# terminal 2 — the UI
cd web
npm install
echo "NEXT_PUBLIC_API_URL=http://localhost:8000" > .env.local
npm run dev                           # open http://localhost:3000
```

See [DEPLOY.md](./DEPLOY.md).

## License

MIT — see [LICENSE](./LICENSE).
