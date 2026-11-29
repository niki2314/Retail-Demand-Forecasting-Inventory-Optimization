USE retail_forecasting_sql;

SHOW TABLES;
SELECT COUNT(*) FROM store_item_sales;
SELECT *
FROM store_item_sales
LIMIT 10;
SELECT 
    MIN(sale_date) AS first_date,
    MAX(sale_date) AS last_date
FROM store_item_sales;
SELECT
    SUM(sale_date IS NULL) AS missing_dates,
    SUM(store_id IS NULL) AS missing_stores,
    SUM(item_id IS NULL) AS missing_items,
    SUM(sales IS NULL) AS missing_sales
FROM store_item_sales;
SELECT
    SUM(sale_date IS NULL) AS missing_dates,
    SUM(store_id IS NULL) AS missing_stores,
    SUM(item_id IS NULL) AS missing_items,
    SUM(sales IS NULL) AS missing_sales
FROM store_item_sales;
SELECT
    sale_date,
    store_id,
    item_id,
    COUNT(*) AS duplicate_count
FROM store_item_sales
GROUP BY sale_date, store_id, item_id
HAVING COUNT(*) > 1;
SELECT COUNT(*) AS zero_sales_records
FROM store_item_sales
WHERE sales = 0;
SELECT
    store_id,
    SUM(sales) AS total_sales
FROM store_item_sales
GROUP BY store_id
ORDER BY total_sales DESC;
SELECT
    item_id,
    SUM(sales) AS total_sales
FROM store_item_sales
GROUP BY item_id
ORDER BY total_sales DESC;
SELECT
    DATE_FORMAT(sale_date, '%Y-%m') AS sales_month,
    SUM(sales) AS total_sales
FROM store_item_sales
GROUP BY sales_month
ORDER BY sales_month;
SELECT
    YEAR(sale_date) AS sales_year,
    SUM(sales) AS total_sales
FROM store_item_sales
GROUP BY YEAR(sale_date)
ORDER BY sales_year;
SELECT
    item_id,
    SUM(sales) AS total_sales
FROM store_item_sales
GROUP BY item_id
ORDER BY total_sales DESC
LIMIT 10;
WITH monthly_sales AS (
    SELECT
        DATE_FORMAT(sale_date, '%Y-%m-01') AS month_start,
        SUM(sales) AS actual_sales
    FROM store_item_sales
    GROUP BY DATE_FORMAT(sale_date, '%Y-%m-01')
),
forecast AS (
    SELECT
        month_start,
        actual_sales,
        AVG(actual_sales) OVER (
            ORDER BY month_start
            ROWS BETWEEN 3 PRECEDING AND 1 PRECEDING
        ) AS forecast_3_month
    FROM monthly_sales
)
WITH monthly_sales AS (
    SELECT
        DATE_FORMAT(sale_date, '%Y-%m-01') AS month_start,
        SUM(sales) AS actual_sales
    FROM store_item_sales
    GROUP BY DATE_FORMAT(sale_date, '%Y-%m-01')
)
SELECT
    monthly.month_start,
    monthly.actual_sales,
    ROUND(
        AVG(monthly.actual_sales) OVER (
            ORDER BY monthly.month_start
            ROWS BETWEEN 3 PRECEDING AND 1 PRECEDING
        ), 2
    ) AS forecast_sales
FROM (
    SELECT
        DATE_FORMAT(sale_date, '%Y-%m-01') AS month_start,
        SUM(sales) AS actual_sales
    FROM store_item_sales
    GROUP BY DATE_FORMAT(sale_date, '%Y-%m-01')
) AS monthly
ORDER BY monthly.month_start;
WITH monthly_sales AS (
    SELECT
        DATE_FORMAT(sale_date, '%Y-%m-01') AS month_start,
        SUM(sales) AS actual_sales
    FROM store_item_sales
    GROUP BY DATE_FORMAT(sale_date, '%Y-%m-01')
),
forecast_data AS (
    SELECT
        month_start,
        actual_sales,
        AVG(actual_sales) OVER (
            ORDER BY month_start
            ROWS BETWEEN 3 PRECEDING AND 1 PRECEDING
        ) AS forecast_sales
    FROM monthly_sales
)
SELECT
    ROUND(
        AVG(
            ABS(actual_sales - forecast_sales)
            / NULLIF(actual_sales, 0)
        ) * 100,
        2
    ) AS MAPE_percentage
FROM forecast_data
WHERE forecast_sales IS NOT NULL
  AND actual_sales <> 0;
  SELECT
    item_id,
    ROUND(AVG(daily_sales), 2) AS average_daily_demand
FROM (
    SELECT
        item_id,
        sale_date,
        SUM(sales) AS daily_sales
    FROM store_item_sales
    GROUP BY item_id, sale_date
) AS daily_data
GROUP BY item_id
ORDER BY average_daily_demand DESC;
SELECT
    item_id,
    ROUND(AVG(daily_sales), 2) AS average_daily_demand,
    ROUND(AVG(daily_sales) * 7 * 0.20, 2) AS safety_stock
FROM (
    SELECT
        item_id,
        sale_date,
        SUM(sales) AS daily_sales
    FROM store_item_sales
    GROUP BY item_id, sale_date
) AS daily_data
GROUP BY item_id
ORDER BY item_id;
  SELECT
    item_id,
    ROUND(AVG(daily_sales), 2) AS average_daily_demand,
    ROUND(AVG(daily_sales) * 7, 2) AS lead_time_demand,
    ROUND((AVG(daily_sales) * 7) + (AVG(daily_sales) * 7 * 0.20), 2) AS reorder_point
FROM (
    SELECT
        item_id,
        sale_date,
        SUM(sales) AS daily_sales
    FROM store_item_sales
    GROUP BY item_id, sale_date
) AS daily_data
GROUP BY item_id
ORDER BY reorder_point DESC;
SELECT
    item_id,
    SUM(sales) AS total_sales,
    ROUND(AVG(sales), 2) AS average_sales_per_record
FROM store_item_sales
GROUP BY item_id
ORDER BY total_sales ASC
LIMIT 10;
SELECT
    store_id,
    item_id,
    SUM(sales) AS total_sales
FROM store_item_sales
GROUP BY store_id, item_id
ORDER BY store_id, total_sales DESC;
SELECT
    YEAR(sale_date) AS sales_year,
    QUARTER(sale_date) AS sales_quarter,
    SUM(sales) AS total_sales
FROM store_item_sales
GROUP BY YEAR(sale_date), QUARTER(sale_date)
ORDER BY sales_year, sales_quarter;
WITH yearly_sales AS (
    SELECT
        YEAR(sale_date) AS sales_year,
        SUM(sales) AS total_sales
    FROM store_item_sales
    GROUP BY YEAR(sale_date)
)
SELECT
    sales_year,
    total_sales,
    LAG(total_sales) OVER (ORDER BY sales_year) AS previous_year_sales,
    ROUND(
        (total_sales - LAG(total_sales) OVER (ORDER BY sales_year))
        / LAG(total_sales) OVER (ORDER BY sales_year) * 100,
        2
    ) AS growth_percentage
FROM yearly_sales
ORDER BY sales_year;
SELECT
    sale_date,
    SUM(sales) AS daily_total_sales,
    ROUND(
        AVG(SUM(sales)) OVER (
            ORDER BY sale_date
            ROWS BETWEEN 6 PRECEDING AND CURRENT ROW
        ), 2
    ) AS rolling_7_day_average
FROM store_item_sales
GROUP BY sale_date
ORDER BY sale_date;
WITH monthly_sales AS (
    SELECT
        DATE_FORMAT(sale_date, '%Y-%m') AS sales_month,
        SUM(sales) AS total_sales
    FROM store_item_sales
    GROUP BY DATE_FORMAT(sale_date, '%Y-%m')
)
SELECT
    sales_month,
    total_sales,
    LAG(total_sales) OVER (ORDER BY sales_month) AS previous_month_sales,
    ROUND(
        (total_sales - LAG(total_sales) OVER (ORDER BY sales_month))
        / NULLIF(LAG(total_sales) OVER (ORDER BY sales_month), 0) * 100,
        2
    ) AS growth_percentage
FROM monthly_sales
ORDER BY sales_month;
WITH yearly_item_sales AS (
    SELECT
        YEAR(sale_date) AS sales_year,
        item_id,
        SUM(sales) AS total_sales
    FROM store_item_sales
    GROUP BY YEAR(sale_date), item_id
),
ranked_items AS (
    SELECT
        sales_year,
        item_id,
        total_sales,
        RANK() OVER (
            PARTITION BY sales_year
            ORDER BY total_sales DESC
        ) AS item_rank
    FROM yearly_item_sales
)
SELECT *
FROM ranked_items
WHERE item_rank <= 5
ORDER BY sales_year, item_rank;

SELECT
    item_id,
    ROUND(AVG(sales), 2) AS average_daily_sales,
    ROUND(STDDEV(sales), 2) AS demand_std_deviation,
    ROUND(
        STDDEV(sales) / NULLIF(AVG(sales), 0),
        2
    ) AS coefficient_of_variation
FROM store_item_sales
GROUP BY item_id
ORDER BY coefficient_of_variation DESC;

SELECT
    store_id,
    SUM(sales) AS store_sales,
    ROUND(
        SUM(sales) * 100.0 / (SELECT SUM(sales) FROM store_item_sales),
        2
    ) AS sales_contribution_percentage
FROM store_item_sales
GROUP BY store_id
ORDER BY sales_contribution_percentage DESC;
SELECT
    item_id,
    SUM(sales) AS item_sales,
    ROUND(
        SUM(sales) * 100.0 / (SELECT SUM(sales) FROM store_item_sales),
        2
    ) AS sales_contribution_percentage
FROM store_item_sales
GROUP BY item_id
ORDER BY item_sales DESC;

SELECT
    store_id,
    DATE_FORMAT(sale_date, '%Y-%m') AS sales_month,
    SUM(sales) AS monthly_sales
FROM store_item_sales
GROUP BY store_id, DATE_FORMAT(sale_date, '%Y-%m')
ORDER BY store_id, sales_month;

WITH item_sales AS (
    SELECT
        item_id,
        SUM(sales) AS total_sales
    FROM store_item_sales
    GROUP BY item_id
),
item_percentage AS (
    SELECT
        item_id,
        total_sales,
        total_sales * 100.0 / SUM(total_sales) OVER () AS sales_percentage
    FROM item_sales
),
cumulative_sales AS (
    SELECT
        item_id,
        total_sales,
        sales_percentage,
        SUM(sales_percentage) OVER (
            ORDER BY total_sales DESC
        ) AS cumulative_percentage
    FROM item_percentage
)
SELECT
    item_id,
    total_sales,
    ROUND(sales_percentage, 2) AS sales_percentage,
    ROUND(cumulative_percentage, 2) AS cumulative_percentage,
    CASE
        WHEN cumulative_percentage <= 80 THEN 'A'
        WHEN cumulative_percentage <= 95 THEN 'B'
        ELSE 'C'
    END AS abc_category
FROM cumulative_sales
ORDER BY total_sales DESC;

USE retail_forecasting_sql;

CREATE TABLE store_info (
    store_id INT PRIMARY KEY,
    store_name VARCHAR(50),
    city VARCHAR(50),
    store_type VARCHAR(50)
);

USE retail_forecasting_sql;

SELECT * FROM store_info;

USE retail_forecasting_sql;

WITH monthly_store_sales AS (
    SELECT
        store_id,
        YEAR(sale_date) AS sales_year,
        MONTH(sale_date) AS sales_month,
        SUM(sales) AS monthly_sales
    FROM store_item_sales
    GROUP BY
        store_id,
        YEAR(sale_date),
        MONTH(sale_date)
),
monthly_average AS (
    SELECT
        sales_year,
        sales_month,
        AVG(monthly_sales) AS avg_store_sales
    FROM monthly_store_sales
    GROUP BY sales_year, sales_month
)
SELECT
    m.store_id,
    m.sales_year,
    m.sales_month,
    m.monthly_sales,
    ROUND(a.avg_store_sales, 2) AS avg_store_sales,
    ROUND(m.monthly_sales - a.avg_store_sales, 2) AS difference_from_average
FROM monthly_store_sales m
INNER JOIN monthly_average a
    ON m.sales_year = a.sales_year
    AND m.sales_month = a.sales_month
ORDER BY
    m.sales_year,
    m.sales_month,
    m.store_id;

USE retail_forecasting_sql;

WITH store_sales AS (
    SELECT
        store_id,
        SUM(sales) AS total_store_sales
    FROM store_item_sales
    GROUP BY store_id
),
overall_sales AS (
    SELECT
        SUM(sales) AS total_sales
    FROM store_item_sales
)
SELECT
    s.store_id,
    s.total_store_sales,
    o.total_sales AS overall_sales,
    ROUND(
        (s.total_store_sales / o.total_sales) * 100,
        2
    ) AS sales_contribution_percentage
FROM store_sales s
CROSS JOIN overall_sales o
ORDER BY sales_contribution_percentage DESC;

USE retail_forecasting_sql;

WITH store_item_totals AS (
    SELECT
        store_id,
        item_id,
        SUM(sales) AS item_sales
    FROM store_item_sales
    GROUP BY store_id, item_id
),
store_totals AS (
    SELECT
        store_id,
        SUM(sales) AS store_sales
    FROM store_item_sales
    GROUP BY store_id
)
SELECT
    si.store_id,
    si.item_id,
    si.item_sales,
    st.store_sales,
    ROUND(
        si.item_sales * 100.0 / st.store_sales,
        2
    ) AS item_contribution_percentage
FROM store_item_totals si
INNER JOIN store_totals st
    ON si.store_id = st.store_id
ORDER BY
    si.store_id,
    item_contribution_percentage DESC;
    
    
