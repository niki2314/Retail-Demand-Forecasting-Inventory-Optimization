# =====================================================
# RETAIL DEMAND FORECASTING
# MODEL COMPARISON
# =====================================================

import pandas as pd
import numpy as np
import os

project_folder = os.path.dirname(os.path.abspath(__file__))

# Forecast result files
files = {
    "7-Day Moving Average": "baseline_forecast_results.csv",
    "Simple Exponential Smoothing": "exponential_smoothing_results.csv",
    "Holt Linear Trend": "holt_trend_forecast_results.csv",
    "Holt-Winters": "holt_winters_forecast_results.csv"
}

comparison_results = []

print("=" * 65)
print("RETAIL FORECAST MODEL COMPARISON")
print("=" * 65)

for model_name, filename in files.items():

    file_path = os.path.join(project_folder, filename)

    # Check whether the result file exists
    if not os.path.exists(file_path):
        print(f"\nSkipping {model_name}: file not found -> {filename}")
        continue

    df = pd.read_csv(file_path)

    # Identify actual and forecast column names
    if "actual_sales" in df.columns:
        actual_col = "actual_sales"
    elif "sales" in df.columns:
        actual_col = "sales"
    else:
        print(f"\nSkipping {model_name}: actual sales column missing")
        continue

    if "forecast_sales" in df.columns:
        forecast_col = "forecast_sales"
    elif "forecast" in df.columns:
        forecast_col = "forecast"
    else:
        print(f"\nSkipping {model_name}: forecast column missing")
        continue

    actual = df[actual_col].to_numpy(dtype=float)
    predicted = df[forecast_col].to_numpy(dtype=float)

    # Remove invalid values
    valid = np.isfinite(actual) & np.isfinite(predicted)
    actual = actual[valid]
    predicted = predicted[valid]

    if len(actual) == 0:
        print(f"\nSkipping {model_name}: no valid records")
        continue

    # Metrics
    mae = np.mean(np.abs(actual - predicted))

    rmse = np.sqrt(
        np.mean((actual - predicted) ** 2)
    )

    non_zero = actual != 0

    if np.any(non_zero):
        mape = np.mean(
            np.abs(
                (actual[non_zero] - predicted[non_zero])
                / actual[non_zero]
            )
        ) * 100
    else:
        mape = np.nan

    comparison_results.append({
        "Model": model_name,
        "MAE": round(mae, 2),
        "RMSE": round(rmse, 2),
        "MAPE (%)": round(mape, 2),
        "Records Evaluated": len(actual)
    })

    print(f"\nModel: {model_name}")
    print(f"MAE: {mae:.2f}")
    print(f"RMSE: {rmse:.2f}")
    print(f"MAPE: {mape:.2f}%")

# Create comparison table
if comparison_results:

    comparison_df = pd.DataFrame(comparison_results)

    comparison_df = comparison_df.sort_values(
        by="MAE",
        ascending=True
    )

    print("\n" + "=" * 65)
    print("FINAL MODEL COMPARISON TABLE")
    print("=" * 65)

    print(comparison_df.to_string(index=False))

    # Save comparison
    output_file = os.path.join(
        project_folder,
        "forecast_model_comparison.csv"
    )

    comparison_df.to_csv(output_file, index=False)

    print("\nComparison file saved successfully!")
    print(output_file)

    # Best model
    best_model = comparison_df.iloc[0]

    print("\nBEST MODEL BASED ON MAE")
    print(best_model["Model"])
    print("MAE:", best_model["MAE"])

else:
    print("\nNo forecast result files were found.")