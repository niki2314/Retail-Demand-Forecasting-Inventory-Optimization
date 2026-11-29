# ==========================================
# RETAIL DEMAND FORECASTING PROJECT
# STEP 6.2 - TIME SERIES DATA PREPARATION
# ==========================================

import pandas as pd
import os

# Locate project folder
project_folder = os.path.dirname(os.path.abspath(__file__))

# Load dataset
file_path = os.path.join(project_folder, "dataset", "train.csv")

df = pd.read_csv(file_path)

print("Dataset loaded successfully!")
print("Original dataset shape:", df.shape)

# Convert date column to datetime
df["date"] = pd.to_datetime(df["date"])

# Aggregate daily sales across all stores and items
daily_sales = df.groupby("date")["sales"].sum().reset_index()

# Sort chronologically
daily_sales = daily_sales.sort_values("date")

# Set date as index
daily_sales.set_index("date", inplace=True)

# Ensure daily frequency
daily_sales = daily_sales.asfreq("D")

# Display results
print("\nDaily Sales Dataset:")
print(daily_sales.head())

print("\nLast 5 Days:")
print(daily_sales.tail())

print("\nDataset Information:")
print("Total Days:", len(daily_sales))
print("Start Date:", daily_sales.index.min())
print("End Date:", daily_sales.index.max())
print("Total Daily Sales:", daily_sales["sales"].sum())
print("Average Daily Sales:", daily_sales["sales"].mean())

print("\nMissing Values:", daily_sales["sales"].isnull().sum())

# Save prepared dataset
output_file = os.path.join(project_folder, "daily_sales_prepared.csv")
daily_sales.to_csv(output_file)

print("\nPrepared dataset saved successfully!")
print("File:", output_file)