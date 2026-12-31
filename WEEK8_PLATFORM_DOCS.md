# AI Data Platform — Full Demo & Documentation (Week 8 Capstone)

## Architecture Flow
1. **Data Layer:** Cleaned CSV (`clean_data.csv`: 9,993 rows, $2,296,919.49 total sales, 5,009 distinct orders, $458.56 AOV) and SQLite database (`project1_analytics.db`, raw `superstore` table: 10,800 rows, $2,297,200.86 sales).
2. **Narrative Layer:** Grounded executive summary (`week8_day1_groq_summary.json`) and prioritized business recommendations (`week8_day2_recommendations.json`) using Groq `llama-3.3-70b-versatile` with deterministic local fallback when `GROQ_API_KEY` is unset.
3. **Presentation Layer:** Automated 4-slide widescreen PowerPoint deck (`week8_day3_executive_report.pptx`) built via `python-pptx`.
4. **Serving Layer:** FastAPI service (`week8_day4_api.py`) and OpenAPI schema (`week8_day4_openapi.json`) exposing `/health`, `/kpis`, `/executive-summary`, and `/recommendations`.

## Local Run Command
```powershell
uvicorn week8_day4_api:app --host 0.0.0.0 --port 8000
```

## Smoke-Test Status
- `/health` -> HTTP 200
- `/kpis` -> HTTP 200
- `/executive-summary` -> HTTP 200
- `/recommendations` -> HTTP 200
