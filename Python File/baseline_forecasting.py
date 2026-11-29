# ==============================================
# RETAIL DEMAND FORECASTING
# STEP 6.4 - 7 DAY MOVING AVERAGE BASELINE
# ==============================================

import pandas as pd
import os
import numpy as np

# Project folder
project_folder = os.path.dirname(os.path.abspath(__file__))

# Load prepared daily sales
file_path = os.path.join(project_folder, "daily_sales_prepared.csv")

df = pd.read_csv(file_path, parse_dates=["date"])

df = df.sort_values("date")
df.set_index("date", inplace=True)

# 1. Create 7-day moving average forecast
df["forecast"] = df["sales"].rolling(window=7).mean().shift(1)

# 2. Train-test split
split_date = "2017-01-01"

train = df.loc[df.index < split_date].copy()
test = df.loc[df.index >= split_date].copy()

# Forecast uses previous 7 days of actual sales
test = test.dropna(subset=["forecast"])

# 3. Calculate evaluation metrics using NumPy
actual = test["sales"].to_numpy()
predicted = test["forecast"].to_numpy()

# MAE
mae = np.mean(np.abs(actual - predicted))

# RMSE
rmse = np.sqrt(np.mean((actual - predicted) ** 2))

# MAPE
non_zero = actual != 0

mape = np.mean(
    np.abs(
        (actual[non_zero] - predicted[non_zero])
        / actual[non_zero]
    )
) * 100

# 4. Display results
print("=" * 50)
print("7-DAY MOVING AVERAGE BASELINE RESULTS")
print("=" * 50)

print("Training observations:", len(train))
print("Testing observations:", len(test))

print(f"MAE  : {mae:.2f}")
print(f"RMSE : {rmse:.2f}")
print(f"MAPE : {mape:.2f}%")

# 5. Save results
output_file = os.path.join(
    project_folder,
    "baseline_forecast_results.csv"
)

test.to_csv(output_file)

print("\nBaseline results saved successfully!")
print("File:", output_file)