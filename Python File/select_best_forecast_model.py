
import pandas as pd
import os

# Load model comparison results
comparison = pd.read_csv("forecast_model_comparison.csv")

# Sort by MAE (lowest error = best)
comparison = comparison.sort_values("MAE").reset_index(drop=True)

print("\n===== FINAL MODEL SELECTION =====\n")
print(comparison.round(2).to_string(index=False))

# Select best model
best_model = comparison.iloc[0]

print("\n===== SELECTED MODEL =====")
print("Model:", best_model["Model"])
print(f"MAE: {best_model['MAE']:.2f}")
print(f"RMSE: {best_model['RMSE']:.2f}")
print(f"MAPE: {best_model['MAPE (%)']:.2f}%")

# Map models to their forecast files
forecast_files = {
    "7-Day Moving Average":
        "recursive_baseline_forecast_results.csv",
    "Simple Exponential Smoothing":
        "exponential_smoothing_results.csv",
    "Holt Linear Trend":
        "holt_trend_forecast_results.csv",
    "Holt-Winters":
        "holt_winters_forecast_results.csv"
}

selected_name = best_model["Model"]
selected_file = forecast_files[selected_name]

# Load the selected forecast
forecast = pd.read_csv(selected_file)

# Save final selected forecast
forecast.to_csv("final_selected_forecast.csv", index=False)

# Save model selection report
report = pd.DataFrame([{
    "Selected_Model": selected_name,
    "MAE": best_model["MAE"],
    "RMSE": best_model["RMSE"],
    "MAPE": best_model["MAPE (%)"],
    "Forecast_File": selected_file
}])

report.to_csv("final_model_selection_summary.csv", index=False)

print("\nSelected forecast saved successfully!")
print("Files created:")
print("1. final_selected_forecast.csv")
print("2. final_model_selection_summary.csv")
