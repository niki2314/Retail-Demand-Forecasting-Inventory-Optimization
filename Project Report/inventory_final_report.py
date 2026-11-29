
import pandas as pd

# Load existing inventory analysis outputs
inventory = pd.read_csv("recommended_order_quantity.csv")
store_summary = pd.read_csv("store_inventory_summary.csv")
item_summary = pd.read_csv("item_inventory_summary.csv")

# -----------------------------
# INVENTORY KPIs
# -----------------------------
total_combinations = len(inventory)
low_stock = (inventory["inventory_status"] == "Low Stock Risk").sum()
healthy = (inventory["inventory_status"] == "Healthy Stock").sum()
overstock = (inventory["inventory_status"] == "Overstock Risk").sum()

total_order_units = inventory["recommended_order_quantity"].sum()
average_safety_stock = inventory["safety_stock"].mean()
average_reorder_point = inventory["reorder_point"].mean()

# -----------------------------
# STORE INSIGHTS
# -----------------------------
highest_low_stock_store = store_summary.sort_values(
    "low_stock_items", ascending=False
).iloc[0]

highest_order_store = store_summary.sort_values(
    "total_recommended_order", ascending=False
).iloc[0]

# -----------------------------
# ITEM INSIGHTS
# -----------------------------
highest_demand_item = item_summary.sort_values(
    "total_demand", ascending=False
).iloc[0]

highest_reorder_item = item_summary.sort_values(
    "total_recommended_order", ascending=False
).iloc[0]

# -----------------------------
# BUILD FINAL REPORT
# -----------------------------
report = f"""
============================================================
       RETAIL DEMAND FORECASTING & INVENTORY OPTIMIZATION
                    FINAL INVENTORY REPORT
============================================================

1. PROJECT OVERVIEW
------------------------------------------------------------
This report summarizes store-item inventory analysis,
inventory risk classification, safety stock calculation,
reorder point estimation, and replenishment recommendations.

Inventory quantities are simulated because the original
sales dataset does not contain actual stock-on-hand records.

2. INVENTORY HEALTH SUMMARY
------------------------------------------------------------
Total Store-Item Combinations : {total_combinations}
Low Stock Combinations       : {low_stock}
Healthy Stock Combinations   : {healthy}
Overstock Combinations       : {overstock}

Low Stock Percentage         : {low_stock / total_combinations * 100:.2f}%
Healthy Stock Percentage     : {healthy / total_combinations * 100:.2f}%
Overstock Percentage         : {overstock / total_combinations * 100:.2f}%

3. REPLENISHMENT SUMMARY
------------------------------------------------------------
Total Recommended Order Units: {total_order_units:,.0f}
Average Safety Stock         : {average_safety_stock:.2f}
Average Reorder Point        : {average_reorder_point:.2f}

4. STORE-LEVEL FINDINGS
------------------------------------------------------------
Store with Highest Low-Stock Count : Store {highest_low_stock_store['store']}
Low-Stock Items                   : {highest_low_stock_store['low_stock_items']}

Store with Highest Order Requirement: Store {highest_order_store['store']}
Recommended Order Units            : {highest_order_store['total_recommended_order']:,.0f}

5. ITEM-LEVEL FINDINGS
------------------------------------------------------------
Highest Demand Item          : Item {highest_demand_item['item']}
Total Demand                : {highest_demand_item['total_demand']:,.0f}

Highest Reorder Requirement  : Item {highest_reorder_item['item']}
Recommended Order Units     : {highest_reorder_item['total_recommended_order']:,.0f}

6. BUSINESS RECOMMENDATIONS
------------------------------------------------------------
1. Prioritize items classified as Low Stock Risk.
2. Use reorder points to support timely purchasing decisions.
3. Maintain safety stock to protect against demand variability.
4. Review store-level inventory risk regularly.
5. Prioritize replenishment for items with high order requirements.
6. Avoid unnecessary purchasing for items classified as Healthy Stock.
7. Validate simulated inventory levels with real stock records
   before implementing the system in an actual retail business.

7. PROJECT LIMITATIONS
------------------------------------------------------------
- The dataset contains historical sales, not actual inventory.
- Current stock quantities are simulated.
- Lead time is assumed to be 7 days.
- Service-level Z value is assumed to be 1.65.
- Target stock coverage is assumed to be 30 days.
- The recommendations are prototype outputs and should be
  validated against real store operations.

============================================================
                    END OF REPORT
============================================================
"""

# Save report
with open("Inventory_Optimization_Final_Report.txt", "w", encoding="utf-8") as file:
    file.write(report)

print(report)
print("\nFinal inventory report generated successfully!")
print("Output: Inventory_Optimization_Final_Report.txt")
