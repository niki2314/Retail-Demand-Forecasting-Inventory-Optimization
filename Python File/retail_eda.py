import pandas as pd
import tkinter as tk
from tkinter import filedialog

# Open file picker
root = tk.Tk()
root.withdraw()

file_path = filedialog.askopenfilename(
    title="Select Retail Sales Dataset",
    filetypes=[("CSV Files", "*.csv")]
)

# Load dataset
df = pd.read_csv(file_path)

# Display basic information
print("\n===== DATASET LOADED SUCCESSFULLY =====")
print("\nFirst 5 Rows:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nDataset Information:")
print(df.info())

print("\nStatistical Summary:")
print(df.describe())


import pandas as pd
import tkinter as tk
from tkinter import filedialog

# Select dataset
root = tk.Tk()
root.withdraw()

file_path = filedialog.askopenfilename(
    title="Select Retail Sales Dataset",
    filetypes=[("CSV Files", "*.csv")]
)

# Load dataset
df = pd.read_csv(file_path)

print("\n========== DATA CLEANING & VALIDATION ==========")

# 1. Convert date column
df['date'] = pd.to_datetime(df['date'])

print("\n1. Data Types:")
print(df.dtypes)

# 2. Missing values
print("\n2. Missing Values:")
print(df.isnull().sum())

# 3. Duplicate records
print("\n3. Duplicate Records:")
print(df.duplicated().sum())

# 4. Duplicate business keys
print("\n4. Duplicate Date-Store-Item Records:")
print(df.duplicated(subset=['date', 'store', 'item']).sum())

# 5. Negative sales
print("\n5. Negative Sales:")
print((df['sales'] < 0).sum())

# 6. Zero sales
print("\n6. Zero Sales Records:")
print((df['sales'] == 0).sum())

# 7. Dataset date range
print("\n7. Date Range:")
print("Start Date:", df['date'].min())
print("End Date:", df['date'].max())

# 8. Unique stores and items
print("\n8. Unique Stores:", df['store'].nunique())
print("Unique Items:", df['item'].nunique())

print("\n========== VALIDATION COMPLETED ==========")


# ============================================================
# RETAIL DEMAND FORECASTING & INVENTORY OPTIMIZATION
# PHASE 5 - PYTHON EXPLORATORY DATA ANALYSIS (EDA)
# ============================================================

import pandas as pd
import matplotlib.pyplot as plt
import os
import tkinter as tk
from tkinter import filedialog

# ------------------------------------------------------------
# 1. SELECT DATASET
# ------------------------------------------------------------

root = tk.Tk()
root.withdraw()

file_path = filedialog.askopenfilename(
    title="Select Retail Sales Dataset",
    filetypes=[("CSV Files", "*.csv")]
)

if not file_path:
    print("No file selected. Program terminated.")
    exit()

df = pd.read_csv(file_path)

# ------------------------------------------------------------
# 2. DATA CLEANING
# ------------------------------------------------------------

df['date'] = pd.to_datetime(df['date'])

print("\n========== DATASET LOADED ==========")
print("Total Records:", len(df))
print("Columns:", df.columns.tolist())

# ------------------------------------------------------------
# 3. DATA VALIDATION
# ------------------------------------------------------------

print("\n========== DATA VALIDATION ==========")

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:")
print(df.duplicated().sum())

print("\nNegative Sales:")
print((df['sales'] < 0).sum())

print("\nZero Sales:")
print((df['sales'] == 0).sum())

# ------------------------------------------------------------
# 4. STATISTICAL ANALYSIS
# ------------------------------------------------------------

print("\n========== STATISTICAL ANALYSIS ==========")

print("\nSales Statistics:")
print(df['sales'].describe())

print("\nTotal Sales:", df['sales'].sum())
print("Average Sales:", round(df['sales'].mean(), 2))
print("Median Sales:", df['sales'].median())
print("Maximum Sales:", df['sales'].max())
print("Minimum Sales:", df['sales'].min())
print("Sales Standard Deviation:", round(df['sales'].std(), 2))

# ------------------------------------------------------------
# 5. STORE-WISE ANALYSIS
# ------------------------------------------------------------

store_analysis = df.groupby('store')['sales'].agg(
    total_sales='sum',
    average_sales='mean',
    max_sales='max',
    min_sales='min'
).reset_index()

store_analysis = store_analysis.sort_values(
    by='total_sales',
    ascending=False
)

print("\n========== STORE-WISE ANALYSIS ==========")
print(store_analysis)

# ------------------------------------------------------------
# 6. ITEM-WISE ANALYSIS
# ------------------------------------------------------------

item_analysis = df.groupby('item')['sales'].agg(
    total_sales='sum',
    average_sales='mean',
    max_sales='max',
    min_sales='min'
).reset_index()

item_analysis = item_analysis.sort_values(
    by='total_sales',
    ascending=False
)

print("\n========== ITEM-WISE ANALYSIS ==========")
print(item_analysis)

# ------------------------------------------------------------
# 7. TOP 10 ITEMS
# ------------------------------------------------------------

top_10_items = item_analysis.head(10)

print("\n========== TOP 10 ITEMS ==========")
print(top_10_items)

# ------------------------------------------------------------
# 8. BOTTOM 10 ITEMS
# ------------------------------------------------------------

bottom_10_items = item_analysis.tail(10)

print("\n========== BOTTOM 10 ITEMS ==========")
print(bottom_10_items)

# ------------------------------------------------------------
# 9. MONTHLY SALES ANALYSIS
# ------------------------------------------------------------

df['year'] = df['date'].dt.year
df['month'] = df['date'].dt.month
df['year_month'] = df['date'].dt.to_period('M')

monthly_analysis = df.groupby('year_month')['sales'].sum().reset_index()

monthly_analysis['year_month'] = monthly_analysis['year_month'].astype(str)

print("\n========== MONTHLY SALES ==========")
print(monthly_analysis)

# ------------------------------------------------------------
# 10. YEARLY SALES ANALYSIS
# ------------------------------------------------------------

yearly_analysis = df.groupby('year')['sales'].sum().reset_index()

print("\n========== YEARLY SALES ==========")
print(yearly_analysis)

# ------------------------------------------------------------
# 11. MONTH-WISE PATTERN ANALYSIS
# ------------------------------------------------------------

month_pattern = df.groupby('month')['sales'].agg(
    total_sales='sum',
    average_sales='mean'
).reset_index()

print("\n========== MONTH-WISE PATTERN ==========")
print(month_pattern)

# ------------------------------------------------------------
# 12. STORE-ITEM ANALYSIS
# ------------------------------------------------------------

store_item_analysis = df.groupby(['store', 'item'])['sales'].sum().reset_index()

store_item_analysis = store_item_analysis.sort_values(
    by='sales',
    ascending=False
)

print("\n========== STORE-ITEM ANALYSIS ==========")
print(store_item_analysis.head(20))

# ------------------------------------------------------------
# 13. CREATE OUTPUT FOLDER
# ------------------------------------------------------------

project_folder = os.path.dirname(file_path)

output_folder = os.path.join(
    project_folder,
    "Python_EDA_Results"
)

os.makedirs(output_folder, exist_ok=True)

# ------------------------------------------------------------
# 14. SAVE ANALYSIS RESULTS
# ------------------------------------------------------------

store_analysis.to_csv(
    os.path.join(output_folder, "store_analysis.csv"),
    index=False
)

item_analysis.to_csv(
    os.path.join(output_folder, "item_analysis.csv"),
    index=False
)

top_10_items.to_csv(
    os.path.join(output_folder, "top_10_items.csv"),
    index=False
)

bottom_10_items.to_csv(
    os.path.join(output_folder, "bottom_10_items.csv"),
    index=False
)

monthly_analysis.to_csv(
    os.path.join(output_folder, "monthly_sales_analysis.csv"),
    index=False
)

yearly_analysis.to_csv(
    os.path.join(output_folder, "yearly_sales_analysis.csv"),
    index=False
)

month_pattern.to_csv(
    os.path.join(output_folder, "month_pattern_analysis.csv"),
    index=False
)

store_item_analysis.to_csv(
    os.path.join(output_folder, "store_item_analysis.csv"),
    index=False
)

# ------------------------------------------------------------
# 15. VISUALIZATION 1 - YEARLY SALES
# ------------------------------------------------------------

plt.figure(figsize=(10, 5))

plt.plot(
    yearly_analysis['year'],
    yearly_analysis['sales'],
    marker='o'
)

plt.title("Yearly Sales Trend")
plt.xlabel("Year")
plt.ylabel("Total Sales")
plt.grid(True)

plt.tight_layout()

plt.savefig(
    os.path.join(output_folder, "yearly_sales_trend.png")
)

plt.show()

# ------------------------------------------------------------
# 16. VISUALIZATION 2 - MONTHLY SALES
# ------------------------------------------------------------

plt.figure(figsize=(14, 5))

plt.plot(
    monthly_analysis['year_month'],
    monthly_analysis['sales'],
    marker='.'
)

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.xticks(rotation=90)
plt.grid(True)

plt.tight_layout()

plt.savefig(
    os.path.join(output_folder, "monthly_sales_trend.png")
)

plt.show()

# ------------------------------------------------------------
# 17. VISUALIZATION 3 - STORE SALES
# ------------------------------------------------------------

plt.figure(figsize=(10, 5))

plt.bar(
    store_analysis['store'].astype(str),
    store_analysis['total_sales']
)

plt.title("Store-Wise Total Sales")
plt.xlabel("Store ID")
plt.ylabel("Total Sales")

plt.tight_layout()

plt.savefig(
    os.path.join(output_folder, "store_sales_comparison.png")
)

plt.show()

# ------------------------------------------------------------
# 18. VISUALIZATION 4 - TOP 10 ITEMS
# ------------------------------------------------------------

plt.figure(figsize=(10, 6))

plt.bar(
    top_10_items['item'].astype(str),
    top_10_items['total_sales']
)

plt.title("Top 10 Items by Sales")
plt.xlabel("Item ID")
plt.ylabel("Total Sales")

plt.tight_layout()

plt.savefig(
    os.path.join(output_folder, "top_10_items_chart.png")
)

plt.show()

# ------------------------------------------------------------
# 19. VISUALIZATION 5 - MONTHLY SEASONAL PATTERN
# ------------------------------------------------------------

plt.figure(figsize=(10, 5))

plt.plot(
    month_pattern['month'],
    month_pattern['total_sales'],
    marker='o'
)

plt.title("Sales Pattern by Month")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.xticks(range(1, 13))
plt.grid(True)

plt.tight_layout()

plt.savefig(
    os.path.join(output_folder, "monthly_seasonality_pattern.png")
)

plt.show()

# ------------------------------------------------------------
# 20. FINAL SUMMARY
# ------------------------------------------------------------

print("\n========== EDA COMPLETED SUCCESSFULLY ==========")

print("Total Records:", len(df))
print("Total Stores:", df['store'].nunique())
print("Total Items:", df['item'].nunique())
print("Total Sales:", df['sales'].sum())

print("\nResults saved in:")
print(output_folder)

print("\nGenerated files:")
print("- store_analysis.csv")
print("- item_analysis.csv")
print("- top_10_items.csv")
print("- bottom_10_items.csv")
print("- monthly_sales_analysis.csv")
print("- yearly_sales_analysis.csv")
print("- month_pattern_analysis.csv")
print("- store_item_analysis.csv")
print("- yearly_sales_trend.png")
print("- monthly_sales_trend.png")
print("- store_sales_comparison.png")
print("- top_10_items_chart.png")
print("- monthly_seasonality_pattern.png")

print("\n========== PROGRAM FINISHED ==========")
