
import pandas as pd
import matplotlib.pyplot as plt

# Load forecast results
df = pd.read_csv("recursive_baseline_forecast_results.csv")

df["date"] = pd.to_datetime(df["date"])

# Plot actual vs forecast sales
plt.figure(figsize=(15, 6))

plt.plot(
    df["date"],
    df["actual_sales"],
    label="Actual Sales",
    linewidth=1.5
)

plt.plot(
    df["date"],
    df["forecast_sales"],
    label="Recursive 7-Day Forecast",
    linewidth=1.5
)

plt.title("Actual Sales vs Recursive 7-Day Moving Average Forecast (2017)")
plt.xlabel("Date")
plt.ylabel("Sales")
plt.legend()
plt.grid(True)
plt.xticks(rotation=45)
plt.tight_layout()

# Save chart
plt.savefig("recursive_actual_vs_forecast.png", dpi=300)

# Display chart
plt.show()

print("Visualization completed successfully!")
print("Saved as: recursive_actual_vs_forecast.png")
