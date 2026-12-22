from datetime import date
from pathlib import Path
import time
import pandas as pd
from sqlalchemy import create_engine, text

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "project1_analytics.db"
OUT_DIR = BASE_DIR / "powerbi_exports"
OUT_DIR.mkdir(exist_ok=True)

engine = create_engine(f"sqlite:///{DB_PATH.as_posix()}")

KPI_QUERIES = {
    "monthly_revenue_trends": """
        WITH monthly_revenue AS (
            SELECT
                CAST(SUBSTR("Order Date", -4) AS INTEGER) AS order_year,
                CAST(SUBSTR("Order Date", 1, INSTR("Order Date", '/') - 1) AS INTEGER) AS order_month,
                ROUND(SUM(CAST(Sales AS REAL)), 2) AS revenue
            FROM superstore
            WHERE "Order Date" IS NOT NULL
            GROUP BY order_year, order_month
        )
        SELECT
            order_year,
            order_month,
            revenue,
            LAG(revenue) OVER (ORDER BY order_year, order_month) AS prev_month_revenue,
            ROUND(revenue - LAG(revenue) OVER (ORDER BY order_year, order_month), 2) AS mom_diff,
            LEAD(revenue) OVER (ORDER BY order_year, order_month) AS next_month_baseline
        FROM monthly_revenue
        ORDER BY order_year, order_month;
    """,
    "category_subcategory_kpi": """
        SELECT
            Category,
            "Sub-Category",
            COUNT(DISTINCT "Order ID") AS order_count,
            ROUND(SUM(CAST(Sales AS REAL)), 2) AS total_revenue
        FROM superstore
        WHERE Category IS NOT NULL
        GROUP BY Category, "Sub-Category"
        ORDER BY total_revenue DESC;
    """,
    "region_revenue_kpi": """
        SELECT
            Region,
            COUNT(DISTINCT "Order ID") AS order_count,
            ROUND(SUM(CAST(Sales AS REAL)), 2) AS total_revenue
        FROM superstore
        WHERE Region IS NOT NULL
        GROUP BY Region
        ORDER BY total_revenue DESC;
    """,
}


def refresh_powerbi_csvs() -> None:
    run_date = date.today().isoformat()
    with engine.connect() as conn:
        for name, query in KPI_QUERIES.items():
            df = pd.read_sql_query(text(query), conn)
            out_file = OUT_DIR / f"{name}_{run_date}.csv"
            df.to_csv(out_file, index=False)
            print(f"Exported {len(df)} rows -> {out_file.name}")


if __name__ == "__main__":
    refresh_powerbi_csvs()
    # Simple loop option (uncomment to refresh every 24 hours):
    # while True:
    #     time.sleep(86400)
    #     refresh_powerbi_csvs()
    # Cron equivalent (Linux/macOS, daily at 07:00):
    # 0 7 * * * /usr/bin/python3 /path/to/sql_project1/day6_export_kpis.py
