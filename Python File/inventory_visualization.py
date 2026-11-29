import pandas as pd
import matplotlib.pyplot as plt
import os

# Create output folder
output_folder = "Inventory_Visualizations"
os.makedirs(output_folder, exist_ok=True)

# Load inventory data
df = pd.read_csv("recommended_order_quantity.csv")
store_df = pd.read_csv("store_inventory_summary.csv")
item_df = pd.read_csv("item_inventory_summary.csv")

# ==========================================
# CHART 1: INVENTORY RISK DISTRIBUTION
# ==========================================

risk_counts = df["inventory_status"].value_counts()

plt.figure(figsize=(8, 6))
risk_counts.plot(kind="pie", autopct="%1.1f%%", startangle=90)
plt.title("Inventory Risk Distribution")
plt.ylabel("")
plt.tight_layout()

plt.savefig(os.path.join(output_folder, "inventory_risk_distribution.png"))
plt.close()

# ==========================================
# CHART 2: LOW-STOCK ITEMS BY STORE
# ==========================================

plt.figure(figsize=(10, 6))
plt.bar(store_df["store"], store_df["low_stock_items"])
plt.title("Low-Stock Items by Store")
plt.xlabel("Store ID")
plt.ylabel("Number of Low-Stock Items")
plt.xticks(store_df["store"])
plt.tight_layout()

plt.savefig(os.path.join(output_folder, "low_stock_by_store.png"))
plt.close()

# ==========================================
# CHART 3: RECOMMENDED ORDER BY STORE
# ==========================================

plt.figure(figsize=(10, 6))
plt.bar(store_df["store"], store_df["total_recommended_order"])
plt.title("Recommended Order Quantity by Store")
plt.xlabel("Store ID")
plt.ylabel("Recommended Units")
plt.xticks(store_df["store"])
plt.tight_layout()

plt.savefig(os.path.join(output_folder, "reorder_quantity_by_store.png"))
plt.close()

# ==========================================
# CHART 4: TOP 10 REORDER ITEMS
# ==========================================

top_items = item_df.sort_values(
    "total_recommended_order", ascending=False
).head(10)

plt.figure(figsize=(10, 6))
plt.bar(
    top_items["item"].astype(str),
    top_items["total_recommended_order"]
)
plt.title("Top 10 Items by Recommended Reorder Quantity")
plt.xlabel("Item ID")
plt.ylabel("Recommended Units")
plt.tight_layout()

plt.savefig(os.path.join(output_folder, "top_10_reorder_items.png"))
plt.close()

print("\n====================================")
print("INVENTORY VISUALIZATION COMPLETED")
print("====================================")
print("4 charts saved successfully.")
print("Output folder:", output_folder)