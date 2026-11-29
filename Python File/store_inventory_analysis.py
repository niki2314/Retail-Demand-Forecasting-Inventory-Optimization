
import pandas as pd

# Load inventory recommendation data
df = pd.read_csv("recommended_order_quantity.csv")

# ==========================================
# STORE-LEVEL ANALYSIS
# ==========================================

store_summary = df.groupby("store").agg(
    total_items=("item", "nunique"),
    low_stock_items=("inventory_status",
                    lambda x: (x == "Low Stock Risk").sum()),
    healthy_items=("inventory_status",
                  lambda x: (x == "Healthy Stock").sum()),
    overstock_items=("inventory_status",
                    lambda x: (x == "Overstock Risk").sum()),
    total_recommended_order=("recommended_order_quantity", "sum"),
    average_safety_stock=("safety_stock", "mean"),
    average_reorder_point=("reorder_point", "mean")
).reset_index()

# Calculate low-stock percentage per store
store_summary["low_stock_percentage"] = (
    store_summary["low_stock_items"] /
    store_summary["total_items"] * 100
)

# Sort stores by highest replenishment requirement
store_summary = store_summary.sort_values(
    "total_recommended_order",
    ascending=False
).reset_index(drop=True)

# ==========================================
# DISPLAY RESULTS
# ==========================================

print("===== STORE INVENTORY ANALYSIS =====")
print(store_summary.round(2).to_string(index=False))

print("\n===== STORE WITH MOST LOW-STOCK ITEMS =====")
most_low_stock = store_summary.sort_values(
    "low_stock_items", ascending=False
).iloc[0]

print("Store:", most_low_stock["store"])
print("Low-stock items:", most_low_stock["low_stock_items"])

print("\n===== STORE WITH HIGHEST ORDER REQUIREMENT =====")
highest_order_store = store_summary.iloc[0]

print("Store:", highest_order_store["store"])
print("Recommended order units:",
      highest_order_store["total_recommended_order"])

# ==========================================
# SAVE OUTPUT
# ==========================================

store_summary.to_csv(
    "store_inventory_summary.csv",
    index=False
)

print("\nStore-level analysis completed successfully!")
print("Output: store_inventory_summary.csv")
