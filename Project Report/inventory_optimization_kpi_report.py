
import pandas as pd

# Load the final inventory recommendation dataset
df = pd.read_csv("recommended_order_quantity.csv")

# ==========================================
# KPI CALCULATIONS
# ==========================================

total_combinations = len(df)
total_stores = df["store"].nunique()
total_items = df["item"].nunique()

status_counts = df["inventory_status"].value_counts()

low_stock = status_counts.get("Low Stock Risk", 0)
healthy_stock = status_counts.get("Healthy Stock", 0)
overstock = status_counts.get("Overstock Risk", 0)

low_stock_pct = (low_stock / total_combinations * 100) if total_combinations else 0
healthy_pct = (healthy_stock / total_combinations * 100) if total_combinations else 0
overstock_pct = (overstock / total_combinations * 100) if total_combinations else 0

total_order_units = df["recommended_order_quantity"].sum()

average_safety_stock = df["safety_stock"].mean()
average_reorder_point = df["reorder_point"].mean()

# ==========================================
# TOP REORDER PRIORITIES
# ==========================================

reorder_items = df[df["recommended_order_quantity"] > 0].copy()

top_10_reorders = reorder_items.sort_values(
    "recommended_order_quantity",
    ascending=False
).head(10)

# ==========================================
# PRINT KPI REPORT
# ==========================================

print("\n====================================")
print(" INVENTORY OPTIMIZATION KPI REPORT")
print("====================================")

print("\n----- BUSINESS OVERVIEW -----")
print("Total store-item combinations:", total_combinations)
print("Stores analyzed:", total_stores)
print("Items analyzed:", total_items)

print("\n----- INVENTORY HEALTH -----")
print(f"Low Stock Risk: {low_stock} ({low_stock_pct:.2f}%)")
print(f"Healthy Stock: {healthy_stock} ({healthy_pct:.2f}%)")
print(f"Overstock Risk: {overstock} ({overstock_pct:.2f}%)")

print("\n----- INVENTORY PLANNING -----")
print("Total units recommended to order:", total_order_units)
print(f"Average Safety Stock: {average_safety_stock:.2f}")
print(f"Average Reorder Point: {average_reorder_point:.2f}")

print("\n----- TOP 10 REORDER PRIORITIES -----")
print(
    top_10_reorders[
        [
            "store",
            "item",
            "inventory_status",
            "simulated_current_stock",
            "reorder_point",
            "recommended_order_quantity"
        ]
    ].to_string(index=False)
)

# ==========================================
# EXPORT REPORTS
# ==========================================

# Save top reorder list
top_10_reorders.to_csv(
    "top_10_reorder_priorities.csv",
    index=False
)

# Create KPI summary table
kpi_summary = pd.DataFrame({
    "KPI": [
        "Total Store-Item Combinations",
        "Stores Analyzed",
        "Items Analyzed",
        "Low Stock Risk Count",
        "Low Stock Risk Percentage",
        "Healthy Stock Count",
        "Healthy Stock Percentage",
        "Overstock Risk Count",
        "Overstock Risk Percentage",
        "Total Recommended Order Units",
        "Average Safety Stock",
        "Average Reorder Point"
    ],
    "Value": [
        total_combinations,
        total_stores,
        total_items,
        low_stock,
        round(low_stock_pct, 2),
        healthy_stock,
        round(healthy_pct, 2),
        overstock,
        round(overstock_pct, 2),
        total_order_units,
        round(average_safety_stock, 2),
        round(average_reorder_point, 2)
    ]
})

kpi_summary.to_csv(
    "inventory_optimization_kpi_summary.csv",
    index=False
)

print("\nReports generated successfully!")
print("1. inventory_optimization_kpi_summary.csv")
print("2. top_10_reorder_priorities.csv")
