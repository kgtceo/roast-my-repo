// Mirrors the backend Pydantic models (roast_my_repo.models).

export interface RoastResult {
  repo: string;
  grade: string;
  roast: string[];
  strengths: string[];
  improvements: string[];
  verdict: string;
  facts: string;
}
