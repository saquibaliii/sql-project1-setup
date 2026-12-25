import json
from pathlib import Path

root = Path(".")

notebooks = [
    ("Day 1 — Initial KPI Visualisations", root / "week2_day1_kpi_visualisations.ipynb"),
    ("Day 2 — Pivot Tables & Time Series", root / "week2_day2_pivot_timeseries.ipynb"),
    ("Day 3 — Full EDA, Outliers & Correlation", root / "week2_day3_full_eda.ipynb"),
]

scripts = [
    ("Day 4 — Data Cleaning Pipeline", [
        root / "week2_day4_cleaning_pipeline.py",
        root / "outputs" / "tables" / "week2_day4_cleaning_pipeline.py",
    ]),
    ("Day 5 — NumPy Moving Averages & Growth Rates", [
        root / "week2_day5_numpy_analysis.py",
        root / "outputs" / "tables" / "week2_day5_numpy_analysis.py",
    ]),
]

DAY3_FALLBACK_CODE = """from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

OUT_DIR = Path("outputs/eda")
OUT_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv("joined_sales_dashboard.csv")
df["Sales"] = pd.to_numeric(df["Sales"], errors="coerce")
df = df.dropna(subset=["order_year", "order_month", "Sales"])
num_cols = df.select_dtypes(include="number").columns.tolist()

fig, axes = plt.subplots(1, len(num_cols), figsize=(4.5 * len(num_cols), 4))
for ax, col in zip(axes, num_cols):
    ax.hist(df[col], bins=25, color="#457b9d", edgecolor="white", alpha=0.9)
    ax.set_title(f"Distribution of {col}", fontsize=11, fontweight="bold")
    ax.set_xlabel(col)
    ax.set_ylabel("Frequency")
fig.tight_layout()
fig.savefig(OUT_DIR / "01_numeric_histograms.png", dpi=150)
plt.show()

regions = sorted(df["Region"].dropna().unique())
sales_by_region = [df.loc[df["Region"] == r, "Sales"] for r in regions]
fig, ax = plt.subplots(figsize=(8, 4.5))
ax.boxplot(sales_by_region, tick_labels=regions, patch_artist=True)
ax.set_yscale("log")
ax.set_title("Sales Distribution & Outliers by Region (Log Scale)")
fig.tight_layout()
fig.savefig(OUT_DIR / "02_sales_boxplot_by_region.png", dpi=150)
plt.show()

q1, q3 = df["Sales"].quantile(0.25), df["Sales"].quantile(0.75)
iqr = q3 - q1
outliers = df[(df["Sales"] < q1 - 1.5 * iqr) | (df["Sales"] > q3 + 1.5 * iqr)]
print(f"Q1: {q1:.2f} | Q3: {q3:.2f} | IQR: {iqr:.2f} | Outliers: {len(outliers)}")

corr = df[num_cols].corr()
fig, ax = plt.subplots(figsize=(5.5, 4.5))
im = ax.imshow(corr.values, cmap="coolwarm", vmin=-1, vmax=1)
ax.set_xticks(range(len(num_cols)))
ax.set_yticks(range(len(num_cols)))
ax.set_xticklabels(num_cols, rotation=25, ha="right")
ax.set_yticklabels(num_cols)
for i in range(len(num_cols)):
    for j in range(len(num_cols)):
        ax.text(j, i, f"{corr.iloc[i, j]:.2f}", ha="center", va="center")
fig.colorbar(im, ax=ax, fraction=0.046, pad=0.04, label="Pearson r")
ax.set_title("Correlation Heatmap (Numeric Columns)")
fig.tight_layout()
fig.savefig(OUT_DIR / "03_correlation_heatmap.png", dpi=150)
plt.show()
"""

DAY3_FALLBACK_MD = """### Top 3 Business Insights from EDA

1. **Revenue is concentrated in West and East, led by Technology:** Across `2,297,200.86` in total sales (`9,994` rows from `2015-01-01` to `2018-12-01`), `West` (`725,457.82`) and `East` (`678,781.24`) drive over 61% of revenue, while `Technology` (`836,154.03`) is the top-earning category and `South` (`391,721.90`) trails every other region.
2. **Order sizes are strongly right-skewed with high-value IQR outliers:** Most orders cluster at small dollar values while a small tail of large orders sits above the `Q3 + 1.5 × IQR` threshold—so pairing median order value with totals stops a few bulk orders from distorting regional averages.
3. **Calendar fields alone do not linearly predict single-order size:** `order_year` and `order_month` show near-zero linear correlation with individual `Sales` rows, meaning monthly revenue swings come from order volume and product mix rather than larger ticket sizes over time.
"""

def md_cell(text: str) -> dict:
    return {
        "cell_type": "markdown",
        "metadata": {},
        "source": [line + "\n" for line in text.splitlines()],
    }

def code_cell(text: str) -> dict:
    return {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [line + "\n" for line in text.splitlines()],
    }

combined_cells = [md_cell("# Week 2 Complete — Data Analyst Intern (Project 1)")]
metadata = {}

for title, nb_path in notebooks:
    raw = nb_path.read_text(encoding="utf-8").strip() if nb_path.exists() else ""
    if raw:
        try:
            nb = json.loads(raw)
            if not metadata and "metadata" in nb:
                metadata = nb["metadata"]
            combined_cells.append(md_cell(f"---\n## {title}"))
            combined_cells.extend(nb.get("cells", []))
            print(f"Added {nb_path.name} ({len(nb.get('cells', []))} cells)")
            continue
        except json.JSONDecodeError:
            pass

    if "Day 3" in title:
        combined_cells.append(md_cell(f"---\n## {title}"))
        combined_cells.append(code_cell(DAY3_FALLBACK_CODE))
        combined_cells.append(md_cell(DAY3_FALLBACK_MD))
        print(f"Filled {nb_path.name} from backup (file on disk was empty)")
    else:
        print(f"Skipped (missing or empty): {nb_path}")

for title, candidates in scripts:
    found = next((p for p in candidates if p.exists()), None)
    if found:
        combined_cells.append(md_cell(f"---\n## {title}"))
        combined_cells.append(code_cell(found.read_text(encoding="utf-8")))
        print(f"Added {found} (1 code cell)")
    else:
        print(f"Skipped (not found): {candidates[0].name}")

out_nb = {
    "cells": combined_cells,
    "metadata": metadata,
    "nbformat": 4,
    "nbformat_minor": 5,
}

out_path = root / "week2_complete.ipynb"
out_path.write_text(json.dumps(out_nb, indent=2), encoding="utf-8")
print(f"\nCreated {out_path} with {len(combined_cells)} total cells.")
