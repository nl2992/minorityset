# MinoritySet (Paper 12)
ACL 2027 Main / Findings. Status: **Phase 0 documents + Phase 1 CPU scaffold. No LLM inference has been run. Not ready for confirmatory work.**

**Question.** Under a limited human annotation budget, can prediction sets preserve diverse human interpretations while controlling the risk of systematically excluding minority perspectives?

Layout follows `PLAN.md`. Run tests: `uv run pytest -q`. Pilot smoke: `uv run python scripts/run_pilot.py`.
Papers: `papers/manifest.csv`, `fetch_report.csv`, `extract_report.csv` (PDFs and extracted text are gitignored).
Style: STYLE.md at workspace root (humanizer for prose, figures4papers via shared/figstyle.py for figures).
