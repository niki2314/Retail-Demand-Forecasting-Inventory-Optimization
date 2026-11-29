
import pandas as pd
import numpy as np

# Load inventory risk analysis
df = pd.read_csv("inventory_risk_classification.csv")

# ==========================================
# BUSINESS ASSUMPTIONS
# ==========================================

TARGET_STOCK_COVER_DAYS = 30

# ==========================================
# CALCULATE TARGET STOCK
# ==========================================

df["target_stock"] = np.ceil(
    df["avg_daily_demand"] * TARGET_STOCK_COVER_DAYS
)

# ==========================================
# RECOMMENDED ORDER QUANTITY
# ==========================================

# Replenish only when inventory is classified
# as Low Stock Risk.
df["recommended_order_quantity"] = np.where(
    df["inventory_status"] == "Low Stock Risk",
    np.maximum(
        0,
        df["target_stock"] - df["simulated_current_stock"]
    ),
    0
)

# Convert order quantity to whole units
df["recommended_order_quantity"] = np.ceil(
    df["recommended_order_quantity"]
).astype(int)

# ==========================================
# REPLENISHMENT ACTION
# ==========================================

def replenishment_action(row):

    if row["inventory_status"] == "Low Stock Risk":
        return "Reorder Now"

    elif row["inventory_status"] == "Overstock Risk":
        return "Hold Purchase"

    else:
        return "No Immediate Order"

df["replenishment_action"] = df.apply(
    replenishment_action, axis=1
)

# ==========================================
# SAVE RESULTS
# ==========================================

df.to_csv("recommended_order_quantity.csv", index=False)

# ==========================================
# SUMMARY
# ==========================================

print("===== RECOMMENDED ORDER QUANTITY =====")
print("Total Store-Item combinations:", len(df))

print("\nReplenishment actions:")
print(df["replenishment_action"].value_counts())

print("\nTotal recommended units to order:",
      df["recommended_order_quantity"].sum())

print("\n===== ITEMS REQUIRING REORDER =====")

reorder_df = df[df["recommended_order_quantity"] > 0]

print(
    reorder_df[
        [
            "store",
            "item",
            "simulated_current_stock",
            "reorder_point",
            "target_stock",
            "recommended_order_quantity",
            "replenishment_action"
        ]
    ].head(20).to_string(index=False)
)

print("\n===== TOP 10 LARGEST REORDER QUANTITIES =====")

top_reorders = reorder_df.sort_values(
    "recommended_order_quantity",
    ascending=False
).head(10)

print(
    top_reorders[
        ["store", "item", "recommended_order_quantity"]
    ].to_string(index=False)
)

print("\nOrder quantity calculation completed!")
print("Output file: recommended_order_quantity.csv")
