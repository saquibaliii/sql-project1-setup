import json
from pathlib import Path
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(page_title="Project 1 Forecasting Dashboard", layout="wide")
BASE_DIR = Path(__file__).resolve().parent

df = pd.read_csv(BASE_DIR / "clean_data.csv")
arima_data = json.loads((BASE_DIR / "week10_day1_arima.json").read_text(encoding="utf-8"))
prophet_data = json.loads((BASE_DIR / "week10_day2_prophet.json").read_text(encoding="utf-8"))
anom_data = json.loads((BASE_DIR / "week10_day3_anomalies.json").read_text(encoding="utf-8"))

st.title("Revenue Forecasting & Anomaly Dashboard")
regions = ["All"] + sorted(df["region"].dropna().unique().tolist())
selected_region = st.sidebar.selectbox("Filter actuals by region", regions)
show_arima = st.sidebar.checkbox("Show ARIMA(1,1,1) 6M forecast", value=True)
show_prophet = st.sidebar.checkbox("Show Prophet-style Indian FY 6M forecast", value=True)

filtered = df if selected_region == "All" else df[df["region"] == selected_region]
monthly = (
    filtered.groupby(["order_year", "order_month"], as_index=False)["sales"]
    .sum()
    .rename(columns={"sales": "revenue"})
    .sort_values(["order_year", "order_month"])
)
monthly["ds"] = pd.to_datetime(dict(year=monthly["order_year"], month=monthly["order_month"], day=1))

c1, c2, c3 = st.columns(3)
c1.metric("Filtered Sales", f"${filtered['sales'].sum():,.2f}")
c2.metric("ARIMA 6M Holdout RMSE", f"${arima_data['holdout_6m']['rmse']:,.2f}")
c3.metric("Consensus Anomalies (3/3)", f"{anom_data['summary_counts']['consensus_all_3']:,}")

fig = go.Figure()
fig.add_trace(go.Scatter(x=monthly["ds"].iloc[-18:], y=monthly["revenue"].iloc[-18:], mode="lines+markers", name="Actual"))
if show_arima:
    adf = pd.DataFrame(arima_data["forecast_6m"])
    adf["ds"] = pd.to_datetime(adf["month"] + "-01")
    fig.add_trace(go.Scatter(x=adf["ds"], y=adf["forecast"], mode="lines+markers", name="ARIMA(1,1,1)"))
if show_prophet:
    pdf = pd.DataFrame(prophet_data["forecast_6m"])
    pdf["ds"] = pd.to_datetime(pdf["ds"])
    fig.add_trace(go.Scatter(x=pdf["ds"], y=pdf["yhat"], mode="lines+markers", name="Prophet-style (Indian FY)"))
fig.update_layout(template="plotly_white", hovermode="x unified", xaxis_title="Month", yaxis_title="Sales")
st.plotly_chart(fig, use_container_width=True)

st.subheader("Top Consensus Anomalies")
st.dataframe(pd.DataFrame(anom_data["top_consensus_anomalies"]), use_container_width=True)
