"use client";

import { useEffect, useState } from "react";
import { getExamples, roast } from "../lib/api";
import type { RoastResult } from "../lib/types";

export default function Home() {
  const [repo, setRepo] = useState("");
  const [examples, setExamples] = useState<string[]>([]);
  const [result, setResult] = useState<RoastResult | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => { getExamples().then((r) => setExamples(r.examples)).catch(() => {}); }, []);

  async function run(r: string) {
    if (!r.trim()) return;
    setLoading(true); setError(null); setResult(null);
    try { setResult(await roast(r)); }
    catch (e) { setError(e instanceof Error ? e.message : "Something went wrong."); }
    finally { setLoading(false); }
  }

  return (
    <div className="container">
      <header>
        <h1>roast-my-repo 🔥</h1>
        <p>Give it a public GitHub repo. It reads the README + facts, roasts it (kindly), and — the useful bit — hands you 3 real improvements.</p>
      </header>

      <label htmlFor="r">owner/repo (or a GitHub URL)</label>
      <input id="r" type="text" value={repo} placeholder="e.g. kgtceo/llm-red-team"
        onChange={(e) => setRepo(e.target.value)} onKeyDown={(e) => e.key === "Enter" && run(repo)} />
      <div className="actions">
        <button onClick={() => run(repo)} disabled={loading}>{loading ? "Reading the repo…" : "Roast it"}</button>
      </div>
      {examples.length > 0 && (
        <div className="examples">
          {examples.map((ex) => <span className="chip" key={ex} onClick={() => { setRepo(ex); run(ex); }}>{ex}</span>)}
        </div>
      )}

      {error && <div className="error">{error}</div>}

      {result && (
        <div className="panel">
          <div className="top">
            <span className="repo">{result.repo}</span>
            <span className="grade">{result.grade}</span>
          </div>

          <div className="sec-title">🔥 The roast</div>
          <ul className="roast">{result.roast.map((l, i) => <li key={i}>{l}</li>)}</ul>

          <div className="sec-title">✓ Genuine strengths</div>
          <ul className="strength">{result.strengths.map((l, i) => <li key={i}>{l}</li>)}</ul>

          <div className="sec-title">→ Actually, do these</div>
          <ul className="improve">{result.improvements.map((l, i) => <li key={i}>{l}</li>)}</ul>

          {result.verdict && <div className="verdict">{result.verdict}</div>}
        </div>
      )}
    </div>
  );
}
