
import pandas as pd
import numpy as np

# Load prepared daily sales data
df = pd.read_csv("daily_sales_prepared.csv")

df["date"] = pd.to_datetime(df["date"])
df = df.sort_values("date").reset_index(drop=True)

# Split training and testing data
train = df[df["date"] < "2017-01-01"].copy()
test = df[df["date"] >= "2017-01-01"].copy()

# Store the last 7 days of training sales
history = train["sales"].tolist()

# Recursive 7-day Moving Average forecast
forecasts = []

for _ in range(len(test)):
    next_forecast = np.mean(history[-7:])
    forecasts.append(next_forecast)

    # Append prediction, not actual test sales
    history.append(next_forecast)

# Build result dataframe
results = pd.DataFrame({
    "date": test["date"].values,
    "actual_sales": test["sales"].values,
    "forecast_sales": forecasts
})

# Calculate evaluation metrics
actual = results["actual_sales"].to_numpy()
predicted = results["forecast_sales"].to_numpy()

mae = np.mean(np.abs(actual - predicted))
rmse = np.sqrt(np.mean((actual - predicted) ** 2))

nonzero = actual != 0
mape = np.mean(
    np.abs((actual[nonzero] - predicted[nonzero]) / actual[nonzero])
) * 100

# Display results
print("Recursive 7-Day Moving Average Forecast")
print("------------------------------------")
print("Forecast days:", len(results))
print(f"MAE: {mae:.2f}")
print(f"RMSE: {rmse:.2f}")
print(f"MAPE: {mape:.2f}%")

# Save forecast results
results.to_csv("recursive_baseline_forecast_results.csv", index=False)

print("\nResults saved successfully!")
print("File: recursive_baseline_forecast_results.csv")
