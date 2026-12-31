import json
from pathlib import Path
import pandas as pd
from fastapi import FastAPI, HTTPException

BASE_DIR = Path(__file__).resolve().parent

app = FastAPI(
    title="Project 1 Analytics & Executive Reporting API",
    version="1.0.0",
    description="Read-only production API serving KPIs, Groq executive summaries, business recommendations, and PPTX export status.",
)

@app.get("/health", tags=["Operations"])
def health_check():
    return {
        "status": "ok",
        "csv_ready": (BASE_DIR / "clean_data.csv").exists(),
        "pptx_ready": (BASE_DIR / "week8_day3_executive_report.pptx").exists(),
    }

@app.get("/kpis", tags=["Analytics"])
def get_kpis():
    df = pd.read_csv(BASE_DIR / "clean_data.csv")
    total_revenue = round(float(df["sales"].sum()), 2)
    distinct_orders = int(df["order_id"].nunique())
    return {
        "rows": int(df.shape[0]),
        "total_revenue": total_revenue,
        "distinct_orders": distinct_orders,
        "avg_order_value": round(total_revenue / distinct_orders, 2),
        "by_region": (
            df.groupby("region")["sales"]
            .sum()
            .sort_values(ascending=False)
            .round(2)
            .to_dict()
        ),
    }

@app.get("/executive-summary", tags=["AI Narratives"])
def get_executive_summary():
    path = BASE_DIR / "week8_day1_groq_summary.json"
    if not path.exists():
        raise HTTPException(status_code=404, detail="Executive summary JSON not found.")
    return json.loads(path.read_text(encoding="utf-8"))

@app.get("/recommendations", tags=["AI Narratives"])
def get_recommendations():
    path = BASE_DIR / "week8_day2_recommendations.json"
    if not path.exists():
        raise HTTPException(status_code=404, detail="Recommendations JSON not found.")
    return json.loads(path.read_text(encoding="utf-8"))
