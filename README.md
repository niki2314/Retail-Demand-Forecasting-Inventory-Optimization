# Retail-Demand-Forecasting-Inventory-Optimization
End-to-end retail sales analysis, demand forecasting and inventory optimization using Excel, SQL, Python and Power BI
# Retail Demand Forecasting & Inventory Optimization System

## Project Overview
This project analyzes historical retail sales data to identify sales trends, forecast future demand, and support better inventory management decisions. It combines Excel, SQL, Python, and Power BI to transform raw sales data into actionable business insights.

## Objectives
- Analyze historical retail sales trends.
- Identify high-performing stores and products.
- Perform data cleaning and exploratory data analysis.
- Forecast future sales using time-series techniques.
- Calculate safety stock and reorder points.
- Analyze inventory risks and replenishment needs.
- Build interactive dashboards for business decision-making.

## Dataset
The dataset contains historical retail sales information.

- **Period:** 2013–2017
- **Stores:** 10
- **Items:** 50
- **Records:** 913,000
- **Columns:** Date, Store, Item, Sales

## Tools & Technologies
- Microsoft Excel
- SQL
- Python
- Pandas & NumPy
- Matplotlib
- Power BI

## Project Workflow

1. Data collection and understanding
2. Data cleaning and validation using Excel
3. Business analysis using SQL
4. Exploratory Data Analysis (EDA) using Python
5. Demand forecasting and model comparison
6. Inventory optimization analysis
7. Power BI dashboard development

## Demand Forecasting
Multiple forecasting methods were evaluated:

| Model | MAPE |
|---|---:|
| 7-Day Moving Average | 11.33% |
| Holt-Winters | 24.02% |
| Simple Exponential Smoothing | 26.27% |
| Holt Linear Trend | 109.09% |

The 7-Day Moving Average was selected as the preferred baseline model in the evaluated comparison.

## Inventory Optimization
The project explores inventory planning through:
- Safety stock calculation
- Reorder point (ROP)
- Lead-time demand
- Stock coverage analysis
- Inventory risk classification
- Recommended replenishment quantities

*Inventory levels are simulated for analytical purposes and do not represent actual store inventory.*

## Power BI Dashboard
The dashboard includes three pages:

- **Sales Overview** – Sales KPIs, trends, store analysis, and item performance.
- **Demand Forecasting** – Actual vs. forecast sales and model evaluation metrics.
- **Inventory Optimization** – Inventory status, stock risk, and replenishment analysis.

## Project Structure
- `Dashboard` – Dashboard-related materials
- `DataSet` – Dataset files
- `Power BI Dashboard` – Power BI dashboard project
- `Project Report` – Project documentation
- `Python File` – Python scripts
- `Results` – Analysis and forecasting outputs
- `SQL` – SQL scripts and business analysis

## Limitations
- Forecasts are based on historical sales patterns.
- Inventory values are simulated.
- External factors such as holidays, market changes, and promotions are not fully incorporated.
- Forecast accuracy may vary over time.

## Future Improvements
- Implement advanced machine learning forecasting models.
- Integrate promotional and holiday data.
- Connect to real-time inventory data.
- Develop automated low-stock alerts.
- Build a web-based analytics application.

## Conclusion
This project demonstrates how data analytics, demand forecasting, and inventory planning techniques can be combined to support retail decision-making. It provides practical experience in data cleaning, SQL analysis, Python-based forecasting, inventory calculations, and dashboard visualization.
