# Project 1 — End-to-End Analytics, SQL Intelligence & AI Reporting Platform

## Headline Verified Metrics (`clean_data.csv`)
- **Rows:** 9,993 cleaned order lines (raw SQLite `superstore` table in `project1_analytics.db`: 10,800 rows, $2,297,200.86 sales)
- **Distinct Orders:** 5,009
- **Total Revenue:** $2,296,919.49
- **Average Order Value (AOV):** $458.56
- **Key Statistical Insight:** Mean order line is $229.85 vs. median $54.48 (skew = 12.97); one-way ANOVA across regions gives F = 0.80, p = 0.49, showing order volume drives regional totals.

## Module Map (Weeks 1–12)
- **Weeks 1–4 (SQL, BI & Statistics):** Schema joins, CTE rollups, Excel/Looker Studio/Power BI (`project1_sales_dashboard.pbix`), descriptive stats, lognormal fit, OLS regression, and hypothesis tests.
- **Weeks 5–7 (AI Data Analysis & NL-to-SQL):** Local NL-to-DataFrame engine, automated HTML/visual EDA, DuckDB and Polars queries, Vanna-style read-only NL-to-SQL on `project1_analytics.db`, Plotly/ECharts specs, and CIA Data Analyst Mode.
- **Week 8 (Narratives, Slides & Serving):** Grounded Groq `llama-3.3-70b-versatile` executive summary and recommendations (with deterministic local fallback), `python-pptx` deck export, and GET-only FastAPI service (`week8_day4_api.py` + `week8_day4_openapi.json`).
- **Weeks 9–11 (Tracking, Forecasting & Storytelling):** SQLite experiment tracker and model registry (`week9_mlflow.db`), A/B testing, ARIMA(1,1,1) and Prophet-style Indian FY forecasts, consensus anomaly detection, Streamlit app (`week10_day4_streamlit_app.py`), Superset/Metabase catalogs, and 5-insight stakeholder deck (`week11_day5_stakeholder_deck.pptx`).
- **Week 12 (Production Readiness):** 5-layer architecture audit, ZSTD Parquet (`clean_data.parquet`) + TTL/mtime DuckDB query cache, security audit (secret scan, SQL guardrails, PII check), and 5-minute demo runbook (`week12_day4_demo_script.json`).

## Quickstart Commands
```powershell
uvicorn week8_day4_api:app --host 0.0.0.0 --port 8000
streamlit run week10_day4_streamlit_app.py
```
