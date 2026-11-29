import pandas as pd

# Load inventory data
df = pd.read_csv("recommended_order_quantity.csv")

# Item-level inventory analysis
item_summary = df.groupby("item").agg(
    total_demand=("total_demand", "sum"),
    average_daily_demand=("avg_daily_demand", "mean"),
    total_stores=("store", "nunique"),
    low_stock_stores=("inventory_status", lambda x: (x == "Low Stock Risk").sum()),
    healthy_stores=("inventory_status", lambda x: (x == "Healthy Stock").sum()),
    overstock_stores=("inventory_status", lambda x: (x == "Overstock Risk").sum()),
    total_recommended_order=("recommended_order_quantity", "sum"),
    average_safety_stock=("safety_stock", "mean"),
    average_reorder_point=("reorder_point", "mean")
).reset_index()

# Low-stock percentage across stores
item_summary["low_stock_percentage"] = (
    item_summary["low_stock_stores"]
    / item_summary["total_stores"] * 100
)

# Sort by replenishment requirement
item_summary = item_summary.sort_values(
    "total_recommended_order",
    ascending=False
).reset_index(drop=True)

# Export complete analysis
item_summary.to_csv("item_inventory_summary.csv", index=False)

# Top 10 reorder items
print("\n===== TOP 10 REORDER ITEMS =====")
print(
    item_summary[
        ["item", "low_stock_stores", "total_recommended_order"]
    ].head(10).to_string(index=False)
)

# Highest demand item
highest_demand_item = item_summary.sort_values(
    "total_demand", ascending=False
).iloc[0]

print("\n===== HIGHEST DEMAND ITEM =====")
print("Item ID:", highest_demand_item["item"])
print("Total Demand:", highest_demand_item["total_demand"])

# Highest replenishment requirement
highest_reorder_item = item_summary.iloc[0]

print("\n===== HIGHEST REORDER REQUIREMENT =====")
print("Item ID:", highest_reorder_item["item"])
print("Recommended Units:", highest_reorder_item["total_recommended_order"])

print("\n===== ITEM ANALYSIS SUMMARY =====")
print("Total unique items:", item_summary["item"].nunique())
print("Total recommended units:", item_summary["total_recommended_order"].sum())

print("\nItem-level inventory analysis completed successfully!")
print("Output: item_inventory_summary.csv")