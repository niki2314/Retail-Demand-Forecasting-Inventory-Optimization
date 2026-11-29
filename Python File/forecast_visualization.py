import pandas as pd
import matplotlib.pyplot as plt
import os

# Project folder
project_folder = os.path.dirname(os.path.abspath(__file__))

# Load prepared daily sales
file_path = os.path.join(project_folder, "daily_sales_prepared.csv")

daily_sales = pd.read_csv(file_path)

# Convert date
daily_sales["date"] = pd.to_datetime(daily_sales["date"])

# Plot daily sales
plt.figure(figsize=(15, 6))

plt.plot(
    daily_sales["date"],
    daily_sales["sales"],
    label="Daily Sales"
)

plt.title("Retail Daily Sales Trend (2013–2017)")
plt.xlabel("Date")
plt.ylabel("Sales Quantity")
plt.legend()
plt.grid(True)

plt.tight_layout()

# Save chart
output_path = os.path.join(
    project_folder,
    "daily_sales_trend.png"
)

plt.savefig(output_path, dpi=300)

plt.show()

print("Daily sales visualization generated successfully!")
print("Chart saved at:", output_path)