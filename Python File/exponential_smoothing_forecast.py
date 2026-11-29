# ==============================================
# RETAIL DEMAND FORECASTING
# MODEL 2 - EXPONENTIAL SMOOTHING
# ==============================================

import pandas as pd
import numpy as np
import os
from statsmodels.tsa.holtwinters import SimpleExpSmoothing

# Project directory
project_folder = os.path.dirname(os.path.abspath(__file__))

# Load daily sales data
file_path = os.path.join(project_folder, "daily_sales_prepared.csv")
df = pd.read_csv(file_path, parse_dates=["date"])

df = df.sort_values("date")
df.set_index("date", inplace=True)

sales = df["sales"]

# Train-test split
train = sales[sales.index < "2017-01-01"]
test = sales[sales.index >= "2017-01-01"]

# Train Simple Exponential Smoothing model
model = SimpleExpSmoothing(
    train,
    initialization_method="estimated"
)

fitted_model = model.fit()

# Forecast the test period
forecast = fitted_model.forecast(len(test))

# Evaluation metrics (NumPy)
actual = test.to_numpy()
predicted = forecast.to_numpy()

mae = np.mean(np.abs(actual - predicted))
rmse = np.sqrt(np.mean((actual - predicted) ** 2))

non_zero = actual != 0
mape = np.mean(
    np.abs((actual[non_zero] - predicted[non_zero]) / actual[non_zero])
) * 100

# Display metrics
print("=" * 55)
print("SIMPLE EXPONENTIAL SMOOTHING RESULTS")
print("=" * 55)

print("Training days:", len(train))
print("Testing days:", len(test))
print(f"MAE: {mae:.2f}")
print(f"RMSE: {rmse:.2f}")
print(f"MAPE: {mape:.2f}%")

# Save forecast results
results = pd.DataFrame({
    "date": test.index,
    "actual_sales": actual,
    "forecast_sales": predicted
})

output_file = os.path.join(
    project_folder,
    "exponential_smoothing_results.csv"
)

results.to_csv(output_file, index=False)

print("\nForecast results saved successfully!")
print("File:", output_file)