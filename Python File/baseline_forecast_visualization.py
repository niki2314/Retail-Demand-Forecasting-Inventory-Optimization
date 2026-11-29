import pandas as pd
import matplotlib.pyplot as plt
import os

# Locate project folder
project_folder = os.path.dirname(os.path.abspath(__file__))

# Load baseline forecast results
file_path = os.path.join(
    project_folder,
    "baseline_forecast_results.csv"
)

df = pd.read_csv(file_path, parse_dates=["date"])

# Plot actual vs forecast
plt.figure(figsize=(16, 7))

plt.plot(
    df["date"],
    df["sales"],
    label="Actual Sales",
    linewidth=1.5
)

plt.plot(
    df["date"],
    df["forecast"],
    label="7-Day Moving Average Forecast",
    linewidth=1.5
)

plt.title("Actual vs Forecast Sales - Baseline Model")
plt.xlabel("Date")
plt.ylabel("Daily Sales")
plt.legend()
plt.grid(True)
plt.tight_layout()

# Save graph
output_file = os.path.join(
    project_folder,
    "actual_vs_baseline_forecast.png"
)

plt.savefig(output_file, dpi=300)
plt.show()

print("Visualization created successfully!")
print("Saved:", output_file)