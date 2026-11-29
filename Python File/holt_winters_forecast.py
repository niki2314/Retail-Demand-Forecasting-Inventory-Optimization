# =====================================================
# RETAIL DEMAND FORECASTING
# MODEL 4 - HOLT-WINTERS SEASONAL FORECASTING
# =====================================================

import pandas as pd
import numpy as np
import os

from statsmodels.tsa.holtwinters import ExponentialSmoothing

# Project directory
project_folder = os.path.dirname(os.path.abspath(__file__))

# Load prepared dataset
file_path = os.path.join(
    project_folder,
    "daily_sales_prepared.csv"
)

df = pd.read_csv(file_path, parse_dates=["date"])
df = df.sort_values("date")
df.set_index("date", inplace=True)

sales = df["sales"]

# -----------------------------------------------------
# 1. TRAIN-TEST SPLIT
# -----------------------------------------------------

split_date = "2017-01-01"

train = sales[sales.index < split_date]
test = sales[sales.index >= split_date]

# -----------------------------------------------------
# 2. BUILD HOLT-WINTERS MODEL
# Weekly seasonality = 7 days
# -----------------------------------------------------

model = ExponentialSmoothing(
    train,
    trend="add",
    seasonal="add",
    seasonal_periods=7,
    initialization_method="estimated"
)

fitted_model = model.fit(optimized=True)

# -----------------------------------------------------
# 3. FORECAST
# -----------------------------------------------------

forecast = fitted_model.forecast(len(test))

# -----------------------------------------------------
# 4. EVALUATION
# -----------------------------------------------------

actual = test.to_numpy()
predicted = forecast.to_numpy()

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

# -----------------------------------------------------
# 5. DISPLAY RESULTS
# -----------------------------------------------------

print("=" * 60)
print("HOLT-WINTERS SEASONAL FORECAST RESULTS")
print("=" * 60)

print("Training days:", len(train))
print("Testing days:", len(test))

print(f"MAE  : {mae:.2f}")
print(f"RMSE : {rmse:.2f}")
print(f"MAPE : {mape:.2f}%")

# -----------------------------------------------------
# 6. SAVE FORECAST RESULTS
# -----------------------------------------------------

results = pd.DataFrame({
    "date": test.index,
    "actual_sales": actual,
    "forecast_sales": predicted
})

output_file = os.path.join(
    project_folder,
    "holt_winters_forecast_results.csv"
)

results.to_csv(output_file, index=False)

print("\nHolt-Winters forecast saved successfully!")
print("File:", output_file)