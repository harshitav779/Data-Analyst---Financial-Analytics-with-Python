# Week 1 Alternative Submission
# Construction Financial Modeling Intern - Junior Financial Analyst

import sys
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# 1. Environment validation
print("Python version:", sys.version)
print("Pandas version:", pd.__version__)
print("NumPy version:", np.__version__)

# 2. Simulated construction financial data
df = pd.DataFrame({
    "transaction_date": pd.to_datetime([
        "2026-01-10", "2026-01-18", "2026-02-05",
        "2026-02-20", "2026-03-08", "2026-03-22"
    ]),
    "project_id": ["P001"] * 6,
    "cost_category": [
        "Materials", "Labor", "Materials",
        "Subcontractor", "Equipment", "Labor"
    ],
    "budget_amount": [100000, 60000, 120000, 90000, 40000, 65000],
    "actual_amount": [105000, 58000, 130000, 95000, 36000, 70000]
})

# 3. Basic inspection
print("\n--- Dataset Preview ---")
print(df.head())
print("\nShape:", df.shape)
print("\nMissing Values:")
print(df.isna().sum())
print("\nDuplicate Rows:", df.duplicated().sum())

# 4. Derived financial fields
df["variance_amount"] = df["actual_amount"] - df["budget_amount"]
df["variance_percentage"] = np.where(
    df["budget_amount"] != 0,
    df["variance_amount"] / df["budget_amount"] * 100,
    np.nan
)
df["month"] = df["transaction_date"].dt.to_period("M").astype(str)

# 5. KPI calculations
total_budget = df["budget_amount"].sum()
total_actual = df["actual_amount"].sum()
total_variance = total_actual - total_budget
variance_pct = total_variance / total_budget * 100

print("\n--- Financial KPIs ---")
print("Total Budget:", total_budget)
print("Total Actual:", total_actual)
print("Total Variance:", total_variance)
print("Variance %:", round(variance_pct, 2))

# 6. Cost-category analysis
category_summary = (
    df.groupby("cost_category")[["budget_amount", "actual_amount"]]
      .sum()
      .sort_values("actual_amount", ascending=False)
)
print("\n--- Cost Category Summary ---")
print(category_summary)

# 7. Monthly trend
monthly = df.groupby("month")[["budget_amount", "actual_amount"]].sum()
print("\n--- Monthly Summary ---")
print(monthly)

# 8. Visualization
monthly.plot(kind="line", marker="o")
plt.title("Construction Project Budget vs Actual Cost")
plt.xlabel("Month")
plt.ylabel("Amount")
plt.tight_layout()
plt.show()

# 9. Save sample data
df.to_csv("week1_alternative_construction_financial_data.csv", index=False)

print("\nWeek 1 Python exercise completed.")
