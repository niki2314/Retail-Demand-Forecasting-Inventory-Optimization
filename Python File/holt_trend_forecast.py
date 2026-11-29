# ==============================================
# RETAIL DEMAND FORECASTING
# MODEL 3 - HOLT LINEAR TREND
# ==============================================

import pandas as pd
import numpy as np
import os

from statsmodels.tsa.holtwinters import Holt

# Project folder
project_folder = os.path.dirname(os.path.abspath(__file__))

# Load daily sales data
file_path = os.path.join(project_folder, "daily_sales_prepared.csv")

df = pd.read_csv(file_path, parse_dates=["date"])
df = df.sort_values("date")
df.set_index("date", inplace=True)

sales = df["sales"]

# ----------------------------------------------
# 1. TRAIN-TEST SPLIT
# ----------------------------------------------

split_date = "2017-01-01"

train = sales[sales.index < split_date]
test = sales[sales.index >= split_date]

# ----------------------------------------------
# 2. TRAIN HOLT LINEAR TREND MODEL
# ----------------------------------------------

model = Holt(
    train,
    initialization_method="estimated"
)

fitted_model = model.fit(optimized=True)

# ----------------------------------------------
# 3. FORECAST
# ----------------------------------------------

forecast = fitted_model.forecast(len(test))

# ----------------------------------------------
# 4. EVALUATION METRICS
# ----------------------------------------------

actual = test.to_numpy()
predicted = forecast.to_numpy()

mae = np.mean(np.abs(actual - predicted))

rmse = np.sqrt(np.mean((actual - predicted) ** 2))

non_zero = actual != 0

mape = np.mean(
    np.abs(
        (actual[non_zero] - predicted[non_zero])
        / actual[non_zero]
    )
) * 100

# ----------------------------------------------
# 5. DISPLAY RESULTS
# ----------------------------------------------

print("=" * 55)
print("HOLT LINEAR TREND FORECAST RESULTS")
print("=" * 55)

print("Training days:", len(train))
print("Testing days:", len(test))

print(f"MAE  : {mae:.2f}")
print(f"RMSE : {rmse:.2f}")
print(f"MAPE : {mape:.2f}%")

# ----------------------------------------------
# 6. SAVE FORECAST
# ----------------------------------------------

results = pd.DataFrame({
    "date": test.index,
    "actual_sales": actual,
    "forecast_sales": predicted
})

output_file = os.path.join(
    project_folder,
    "holt_trend_forecast_results.csv"
)

results.to_csv(output_file, index=False)

print("\nHolt forecast saved successfully!")
print("File:", output_file)