import numpy as np
import pandas as pd

df = pd.read_csv("clean_data.csv")
df["order_date"] = pd.to_datetime(df["order_date"])

monthly = (
    df.groupby("order_date", as_index=False)["sales"]
    .sum()
    .sort_values("order_date")
    .reset_index(drop=True)
)

rev = monthly["sales"].to_numpy(dtype=float)

# 1. Month-over-month (MoM) revenue growth % using np.diff
mom_growth = np.empty_like(rev)
mom_growth[0] = np.nan
mom_growth[1:] = (np.diff(rev) / rev[:-1]) * 100
monthly["mom_growth_pct"] = np.round(mom_growth, 2)

# 2. 4-period moving average (uses np.convolve; data is monthly so 4 periods = 4 months)
window = 4
ma_4 = np.full_like(rev, np.nan)
ma_4[window - 1 :] = np.convolve(rev, np.ones(window) / window, mode="valid")
monthly["moving_avg_4p"] = np.round(ma_4, 2)

# 3. Identify max and min revenue months with np.argmax / np.argmin
max_idx = int(np.argmax(rev))
min_idx = int(np.argmin(rev))
monthly["is_max_month"] = monthly.index == max_idx
monthly["is_min_month"] = monthly.index == min_idx

print(
    f"Max revenue month: {monthly.loc[max_idx, 'order_date'].strftime('%Y-%m')} "
    f"({rev[max_idx]:,.2f})"
)
print(
    f"Min revenue month: {monthly.loc[min_idx, 'order_date'].strftime('%Y-%m')} "
    f"({rev[min_idx]:,.2f})"
)

# 4. Append computed columns back onto the cleaned dataset
feature_cols = [
    "order_date",
    "mom_growth_pct",
    "moving_avg_4p",
    "is_max_month",
    "is_min_month",
]
enriched = df.merge(monthly[feature_cols], on="order_date", how="left")
enriched.to_csv("clean_data.csv", index=False)

print("Updated clean_data.csv shape:", enriched.shape)
print("Columns:", enriched.columns.tolist())
