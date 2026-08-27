# Week 2 - Construction Financial Data Cleaning
# Junior Financial Analyst | Construction Financial Modeling

import pandas as pd
import numpy as np

RAW_FILE = "week2_raw_construction_financial_data.csv"
CLEAN_FILE = "week2_clean_construction_financial_data.csv"

# 1. Load raw data
df = pd.read_csv(RAW_FILE)

print("RAW DATA")
print(df.head())
print("\nShape:", df.shape)
print("\nMissing values:\n", df.isna().sum())
print("\nDuplicate rows:", df.duplicated().sum())

# 2. Standardize column names
df.columns = (
    df.columns.str.strip()
              .str.lower()
              .str.replace(" ", "_")
)

# 3. Standardize text fields
for col in ["vendor", "cost_category", "payment_status", "currency"]:
    df[col] = df[col].astype("string").str.strip()

# 4. Standardize category names
category_map = {
    "Material": "Materials",
    "materials": "Materials",
    "Labour": "Labor",
    "labour": "Labor",
    "Site overhead": "Site Overhead"
}
df["cost_category"] = df["cost_category"].replace(category_map)

# 5. Convert dates and numeric fields
df["transaction_date"] = pd.to_datetime(
    df["transaction_date"], errors="coerce", dayfirst=False
)

for col in ["budget_amount", "actual_amount"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# 6. Remove exact duplicate transaction IDs after review
df = df.drop_duplicates(subset=["transaction_id"], keep="first")

# 7. Flag missing critical fields
df["missing_date_flag"] = df["transaction_date"].isna()
df["missing_actual_flag"] = df["actual_amount"].isna()

# Do not silently replace missing financial values with zero.
# They are retained as NaN for investigation.
df["negative_actual_flag"] = df["actual_amount"] < 0

# 8. Create derived fields
df["variance_amount"] = df["actual_amount"] - df["budget_amount"]
df["variance_percentage"] = np.where(
    df["budget_amount"] != 0,
    df["variance_amount"] / df["budget_amount"] * 100,
    np.nan
)
df["month"] = df["transaction_date"].dt.to_period("M").astype("string")

# 9. Outlier flag using IQR on actual amount
q1 = df["actual_amount"].quantile(0.25)
q3 = df["actual_amount"].quantile(0.75)
iqr = q3 - q1
lower = q1 - 1.5 * iqr
upper = q3 + 1.5 * iqr
df["outlier_flag"] = (
    (df["actual_amount"] < lower) |
    (df["actual_amount"] > upper)
)

# 10. Save cleaned/flagged dataset
df.to_csv(CLEAN_FILE, index=False)

print("\nCLEANED DATA")
print(df)
print("\nFinal shape:", df.shape)
print("\nRemaining missing values:\n", df.isna().sum())
print("\nPotential outliers:")
print(df[df["outlier_flag"]][["transaction_id","actual_amount"]])

print("\nCleaning completed.")
