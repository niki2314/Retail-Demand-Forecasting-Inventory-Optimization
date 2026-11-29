
import pandas as pd
import numpy as np

# Load store-item demand analysis
df = pd.read_csv("store_item_inventory_analysis.csv")

# Inventory planning assumptions
LEAD_TIME_DAYS = 7
SERVICE_LEVEL_Z = 1.65  # 95% service level approximation

# Calculate safety stock
df["safety_stock"] = (
    SERVICE_LEVEL_Z
    * df["std_daily_demand"]
    * np.sqrt(LEAD_TIME_DAYS)
)

# Calculate lead-time demand
df["lead_time_demand"] = (
    df["avg_daily_demand"] * LEAD_TIME_DAYS
)

# Calculate reorder point
df["reorder_point"] = (
    df["lead_time_demand"] + df["safety_stock"]
)

# Round inventory values upward to whole units
df["safety_stock"] = np.ceil(df["safety_stock"])
df["lead_time_demand"] = np.ceil(df["lead_time_demand"])
df["reorder_point"] = np.ceil(df["reorder_point"])

# Save output
df.to_csv("inventory_safety_stock_rop.csv", index=False)

# Display results
print("===== SAFETY STOCK & REORDER POINT ANALYSIS =====")
print(f"Lead Time: {LEAD_TIME_DAYS} days")
print("Service Level: 95%")
print("Store-item combinations:", len(df))

print("\n===== SAMPLE INVENTORY RECOMMENDATIONS =====")
print(
    df[
        [
            "store",
            "item",
            "avg_daily_demand",
            "std_daily_demand",
            "lead_time_demand",
            "safety_stock",
            "reorder_point"
        ]
    ].head(10).round(2).to_string(index=False)
)

print("\n===== SUMMARY =====")
print("Average Safety Stock:", round(df["safety_stock"].mean(), 2))
print("Average Reorder Point:", round(df["reorder_point"].mean(), 2))
print("Maximum Reorder Point:", df["reorder_point"].max())
print("Minimum Reorder Point:", df["reorder_point"].min())

print("\nInventory calculation completed successfully!")
print("Output: inventory_safety_stock_rop.csv")
