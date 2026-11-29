
import pandas as pd
import numpy as np

# Load original dataset
df = pd.read_csv("dataset/train.csv")

# Convert date column
df["date"] = pd.to_datetime(df["date"])

# Complete date range
all_dates = pd.date_range(
    start=df["date"].min(),
    end=df["date"].max(),
    freq="D"
)

# Store-item combinations
combinations = df[["store", "item"]].drop_duplicates()

inventory_records = []

for _, row in combinations.iterrows():

    store_id = row["store"]
    item_id = row["item"]

    # Filter data for one store and one item
    group = df[
        (df["store"] == store_id) &
        (df["item"] == item_id)
    ].copy()

    # Create daily demand series
    daily_demand = (
        group.groupby("date")["sales"]
        .sum()
        .reindex(all_dates, fill_value=0)
    )

    # Calculate demand statistics
    total_demand = daily_demand.sum()
    avg_daily_demand = daily_demand.mean()
    std_daily_demand = daily_demand.std()
    max_daily_demand = daily_demand.max()
    min_daily_demand = daily_demand.min()

    zero_sales_days = (daily_demand == 0).sum()

    # Coefficient of variation
    if avg_daily_demand != 0:
        cv = std_daily_demand / avg_daily_demand
    else:
        cv = 0

    inventory_records.append({
        "store": store_id,
        "item": item_id,
        "total_demand": total_demand,
        "avg_daily_demand": avg_daily_demand,
        "std_daily_demand": std_daily_demand,
        "min_daily_demand": min_daily_demand,
        "max_daily_demand": max_daily_demand,
        "zero_sales_days": zero_sales_days,
        "demand_cv": cv
    })

# Create output DataFrame
inventory_df = pd.DataFrame(inventory_records)

# Sort data
inventory_df = inventory_df.sort_values(
    ["store", "item"]
).reset_index(drop=True)

# Save file
inventory_df.to_csv(
    "store_item_inventory_analysis.csv",
    index=False
)

# Display summary
print("===== INVENTORY DATA PREPARATION =====")
print("Store-item combinations:", len(inventory_df))
print("Unique stores:", inventory_df["store"].nunique())
print("Unique items:", inventory_df["item"].nunique())

print("\n===== SAMPLE RECORDS =====")
print(inventory_df.head(10).round(2))

print("\n===== SUMMARY STATISTICS =====")
print(inventory_df[
    ["avg_daily_demand", "std_daily_demand", "demand_cv"]
].describe().round(2))

print("\nInventory preparation completed successfully!")
print("Output file: store_item_inventory_analysis.csv")
