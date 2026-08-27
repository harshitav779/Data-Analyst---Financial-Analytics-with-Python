# Week 1 - Financial Analytics Orientation
# Construction Financial Modeling Intern - Junior Financial Analyst

import sys
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

print("Python version:", sys.version)
print("Pandas:", pd.__version__)
print("NumPy:", np.__version__)

data = {
    "transaction_date": pd.to_datetime([
        "2026-01-10","2026-01-18","2026-02-05",
        "2026-02-20","2026-03-08","2026-03-22"
    ]),
    "project_id": ["P001"] * 6,
    "cost_category": [
        "Materials","Labor","Materials",
        "Subcontractor","Equipment","Labor"
    ],
    "budget_amount": [100000,60000,120000,90000,40000,65000],
    "actual_amount": [105000,58000,130000,95000,36000,70000]
}

df = pd.DataFrame(data)

print("\nDataset:")
print(df)

print("\nShape:", df.shape)
print("\nMissing values:")
print(df.isna().sum())
print("\nDuplicate rows:", df.duplicated().sum())

df["variance_amount"] = df["actual_amount"] - df["budget_amount"]
df["variance_percentage"] = np.where(
    df["budget_amount"] != 0,
    df["variance_amount"] / df["budget_amount"] * 100,
    np.nan
)
df["month"] = df["transaction_date"].dt.to_period("M").astype(str)

total_budget = df["budget_amount"].sum()
total_actual = df["actual_amount"].sum()
total_variance = total_actual - total_budget

print("\n--- KPI Summary ---")
print("Total Budget:", total_budget)
print("Total Actual Cost:", total_actual)
print("Total Variance:", total_variance)
print("Variance %:", round(total_variance / total_budget * 100, 2))

category_summary = (
    df.groupby("cost_category")[["budget_amount","actual_amount"]]
      .sum()
      .sort_values("actual_amount", ascending=False)
)
category_summary["variance_amount"] = (
    category_summary["actual_amount"] - category_summary["budget_amount"]
)

print("\n--- Cost Category Summary ---")
print(category_summary)

monthly = df.groupby("month")[["budget_amount","actual_amount"]].sum()

monthly.plot(kind="line", marker="o")
plt.title("Monthly Construction Budget vs Actual Cost")
plt.xlabel("Month")
plt.ylabel("Amount")
plt.tight_layout()
plt.show()

df.to_csv("week1_construction_financial_sample.csv", index=False)
print("\nWeek 1 analysis completed.")
