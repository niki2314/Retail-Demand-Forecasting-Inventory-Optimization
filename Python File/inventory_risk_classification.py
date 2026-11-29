
import pandas as pd
import numpy as np

# Load calculated safety stock and reorder point data
df = pd.read_csv("inventory_safety_stock_rop.csv")

# ==========================================
# INVENTORY SCENARIO ASSUMPTIONS
# ==========================================

# We do not have actual inventory-on-hand data.
# For demonstration, assume stock available covers
# 14 days of average demand.

SIMULATED_STOCK_COVER_DAYS = 14
OVERSTOCK_THRESHOLD_DAYS = 30

# Simulate current stock based on average demand
df["simulated_current_stock"] = np.ceil(
    df["avg_daily_demand"] * SIMULATED_STOCK_COVER_DAYS
)

# Calculate days of inventory available
df["stock_cover_days"] = (
    df["simulated_current_stock"] /
    df["avg_daily_demand"].replace(0, np.nan)
)

# ==========================================
# CLASSIFY INVENTORY RISK
# ==========================================

def classify_inventory(row):

    # Low stock: below reorder point
    if row["simulated_current_stock"] <= row["reorder_point"]:
        return "Low Stock Risk"

    # Overstock: inventory covers more than 30 days
    elif row["stock_cover_days"] > OVERSTOCK_THRESHOLD_DAYS:
        return "Overstock Risk"

    # Otherwise healthy
    else:
        return "Healthy Stock"

df["inventory_status"] = df.apply(
    classify_inventory, axis=1
)

# Fill any undefined stock coverage
df["stock_cover_days"] = df["stock_cover_days"].fillna(0)

# ==========================================
# SUMMARY
# ==========================================

print("===== INVENTORY RISK CLASSIFICATION =====")
print("Total store-item records:", len(df))

print("\n===== INVENTORY STATUS COUNT =====")
print(df["inventory_status"].value_counts())

print("\n===== INVENTORY STATUS PERCENTAGE =====")
print(
    (df["inventory_status"].value_counts(normalize=True) * 100)
    .round(2)
)

# ==========================================
# SAVE OUTPUT
# ==========================================

df.to_csv("inventory_risk_classification.csv", index=False)

print("\n===== SAMPLE RECORDS =====")
print(
    df[
        [
            "store",
            "item",
            "simulated_current_stock",
            "stock_cover_days",
            "reorder_point",
            "inventory_status"
        ]
    ].head(10).round(2).to_string(index=False)
)

print("\nInventory classification completed!")
print("Output: inventory_risk_classification.csv")
