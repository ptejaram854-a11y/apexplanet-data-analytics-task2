-- ApexPlanet Data Analytics Internship — Task 2: SQL Business Questions
-- Table: sales_data (from cleaned_sales_data.csv)

-- Q1: Total Revenue, Total Orders, and Average Order Value (KPIs)
SELECT
    COUNT(*) AS total_orders,
    ROUND(SUM(Total_Sales), 2) AS total_revenue,
    ROUND(AVG(Total_Sales), 2) AS avg_order_value
FROM sales_data;

-- Q2: Top 5 Products by Revenue
SELECT
    Product,
    Category,
    SUM(Quantity) AS total_units_sold,
    ROUND(SUM(Total_Sales), 2) AS total_revenue
FROM sales_data
GROUP BY Product, Category
ORDER BY total_revenue DESC
LIMIT 5;

-- Q3: Revenue Breakdown by Category
SELECT
    Category,
    COUNT(*) AS order_count,
    ROUND(SUM(Total_Sales), 2) AS category_revenue,
    ROUND(AVG(Total_Sales), 2) AS avg_order_value
FROM sales_data
GROUP BY Category
ORDER BY category_revenue DESC;

-- Q4: Monthly Sales Trend
SELECT
    Year,
    Month,
    Month_Name,
    COUNT(*) AS orders,
    ROUND(SUM(Total_Sales), 2) AS monthly_revenue
FROM sales_data
GROUP BY Year, Month, Month_Name
ORDER BY Year, Month;

-- Q5: Top 5 Cities by Revenue
SELECT
    City,
    COUNT(*) AS total_orders,
    ROUND(SUM(Total_Sales), 2) AS city_revenue
FROM sales_data
WHERE City <> 'Unknown'
GROUP BY City
ORDER BY city_revenue DESC
LIMIT 5;

-- Q6: Sales by Customer Age Group and Gender
SELECT
    Age_Group,
    Gender,
    COUNT(*) AS order_count,
    ROUND(SUM(Total_Sales), 2) AS total_revenue,
    ROUND(AVG(Total_Sales), 2) AS avg_spend
FROM sales_data
GROUP BY Age_Group, Gender
ORDER BY Age_Group, total_revenue DESC;

-- Q7: High-Value Orders Above Average Order Value
SELECT
    Order_ID,
    Order_Date,
    Customer_Name,
    City,
    Product,
    Total_Sales
FROM sales_data
WHERE Total_Sales > (SELECT AVG(Total_Sales) FROM sales_data)
ORDER BY Total_Sales DESC
LIMIT 10;
