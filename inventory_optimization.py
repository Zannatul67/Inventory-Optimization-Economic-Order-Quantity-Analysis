import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, "data", "inventory_data.csv")
REPORT_DIR = os.path.join(BASE_DIR, "reports")
os.makedirs(REPORT_DIR, exist_ok=True)

df = pd.read_csv(DATA_PATH)

# Core inventory calculations
df["Holding_Cost_Per_Unit_H"] = df["Unit_Cost"] * df["Holding_Rate"]
df["EOQ"] = np.sqrt((2 * df["Annual_Demand_D"] * df["Ordering_Cost_S"]) /
                    df["Holding_Cost_Per_Unit_H"])
df["Orders_Per_Year"] = df["Annual_Demand_D"] / df["EOQ"]
df["Days_Between_Orders"] = 365 / df["Orders_Per_Year"]
df["Annual_Ordering_Cost"] = df["Orders_Per_Year"] * df["Ordering_Cost_S"]
df["Annual_Holding_Cost"] = (df["EOQ"] / 2) * df["Holding_Cost_Per_Unit_H"]
df["Total_Relevant_Cost"] = df["Annual_Ordering_Cost"] + df["Annual_Holding_Cost"]

# Reorder point assumptions: 250 working days/year and 7-day safety stock
WORKING_DAYS = 250
LEAD_TIME_DAYS = 7
SAFETY_STOCK_DAYS = 2
df["Daily_Demand"] = df["Annual_Demand_D"] / WORKING_DAYS
df["Safety_Stock"] = df["Daily_Demand"] * SAFETY_STOCK_DAYS
df["Reorder_Point"] = (df["Daily_Demand"] * LEAD_TIME_DAYS) + df["Safety_Stock"]

# ABC analysis based on annual consumption value
df["Annual_Consumption_Value"] = df["Annual_Demand_D"] * df["Unit_Cost"]
df = df.sort_values("Annual_Consumption_Value", ascending=False).reset_index(drop=True)
df["Cumulative_Value_%"] = df["Annual_Consumption_Value"].cumsum() / df["Annual_Consumption_Value"].sum() * 100
df["ABC_Class"] = np.select(
    [df["Cumulative_Value_%"] <= 70, df["Cumulative_Value_%"] <= 90],
    ["A", "B"],
    default="C"
)

# Round output
numeric_cols = df.select_dtypes(include=np.number).columns
df[numeric_cols] = df[numeric_cols].round(2)

# Save CSV
df.to_csv(os.path.join(REPORT_DIR, "eoq_analysis.csv"), index=False)

# Excel report
excel_path = os.path.join(REPORT_DIR, "inventory_optimization_report.xlsx")
with pd.ExcelWriter(excel_path, engine="openpyxl") as writer:
    df.to_excel(writer, sheet_name="EOQ Analysis", index=False)
    summary = pd.DataFrame({
        "Metric": [
            "Total SKUs", "Total Annual Demand", "Total Consumption Value",
            "Average EOQ", "Total Relevant Cost"
        ],
        "Value": [
            len(df), df["Annual_Demand_D"].sum(), df["Annual_Consumption_Value"].sum(),
            df["EOQ"].mean(), df["Total_Relevant_Cost"].sum()
        ]
    })
    summary.to_excel(writer, sheet_name="Summary", index=False)
    abc = df.groupby("ABC_Class", as_index=False).agg(
        SKUs=("SKU","count"),
        Consumption_Value=("Annual_Consumption_Value","sum")
    )
    abc["Value_Share_%"] = abc["Consumption_Value"] / abc["Consumption_Value"].sum() * 100
    abc.to_excel(writer, sheet_name="ABC Summary", index=False)

# Charts
top = df.nlargest(10, "Total_Relevant_Cost")
plt.figure(figsize=(10, 6))
plt.bar(top["Product"], top["Total_Relevant_Cost"])
plt.xticks(rotation=45, ha="right")
plt.ylabel("Annual Relevant Cost")
plt.title("Top 10 Products by Annual Relevant Inventory Cost")
plt.tight_layout()
plt.savefig(os.path.join(REPORT_DIR, "eoq_cost_comparison.png"), dpi=180)
plt.close()

abc_counts = df["ABC_Class"].value_counts().reindex(["A","B","C"]).fillna(0)
plt.figure(figsize=(7, 5))
plt.bar(abc_counts.index, abc_counts.values)
plt.xlabel("ABC Class")
plt.ylabel("Number of SKUs")
plt.title("ABC Inventory Classification")
plt.tight_layout()
plt.savefig(os.path.join(REPORT_DIR, "abc_analysis.png"), dpi=180)
plt.close()

rop = df.nlargest(10, "Reorder_Point")
plt.figure(figsize=(10, 6))
plt.bar(rop["Product"], rop["Reorder_Point"])
plt.xticks(rotation=45, ha="right")
plt.ylabel("Reorder Point (units)")
plt.title("Top 10 Reorder Points")
plt.tight_layout()
plt.savefig(os.path.join(REPORT_DIR, "reorder_point.png"), dpi=180)
plt.close()

print("Analysis complete.")
print(f"Files saved in: {REPORT_DIR}")
print(df[["SKU","Product","EOQ","Reorder_Point","ABC_Class"]].to_string(index=False))
