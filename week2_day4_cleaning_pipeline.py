from pathlib import Path
import pandas as pd


def clean_sales_data(df: pd.DataFrame) -> pd.DataFrame:
    cleaned = df.copy()

    cleaned.columns = (
        cleaned.columns.str.strip()
        .str.lower()
        .str.replace(r"[\s\-]+", "_", regex=True)
    )

    cleaned = cleaned.drop_duplicates().reset_index(drop=True)

    if "sales" in cleaned.columns:
        cleaned["sales"] = pd.to_numeric(cleaned["sales"], errors="coerce")

    num_cols = cleaned.select_dtypes(include="number").columns
    for col in num_cols:
        if cleaned[col].isna().any():
            cleaned[col] = cleaned[col].fillna(cleaned[col].median())

    if {"order_year", "order_month"}.issubset(cleaned.columns):
        cleaned["order_year"] = cleaned["order_year"].astype(int)
        cleaned["order_month"] = cleaned["order_month"].astype(int)
        cleaned["order_date"] = pd.to_datetime(
            dict(year=cleaned["order_year"], month=cleaned["order_month"], day=1),
            errors="coerce",
        )

    return cleaned


if __name__ == "__main__":
    raw_df = pd.read_csv("joined_sales_dashboard.csv")
    clean_df = clean_sales_data(raw_df)
    out_path = Path("clean_data.csv")
    clean_df.to_csv(out_path, index=False)

    print(f"Rows before: {len(raw_df)} | Rows after: {len(clean_df)}")
    print("Columns:", clean_df.columns.tolist())
    print("Remaining nulls:", int(clean_df.isna().sum().sum()))
    print("Saved to:", out_path)
