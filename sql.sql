CREATE DATABASE superstore_db;

USE superstore_db;
USE superstore_db;

SELECT COUNT(*)
FROM superstore;

SELECT COUNT(*) AS total_records
FROM superstore;
USE superstore_db;

DESCRIBE superstore;
USE superstore_db;

-- Overall Business Performance
USE superstore_db;

SELECT DATABASE();
SELECT
    ROUND(SUM(Sales), 2) AS total_sales,
    ROUND(SUM(Profit), 2) AS total_profit,
    COUNT(DISTINCT `Order ID`) AS total_orders,
    COUNT(DISTINCT `Customer ID`) AS total_customers,
    SUM(Quantity) AS total_quantity,
    ROUND(AVG(Discount), 2) AS average_discount
FROM superstore;

    Category,
    ROUND(SUM(Sales), 2) AS total_sales,
    ROUND(SUM(Profit), 2) AS total_profit,
    SUM(Quantity) AS total_quantity
FROM superstore
GROUP BY Category
ORDER BY total_sales DESC;
SELECT
    DATE_FORMAT(
        STR_TO_DATE(`Order Date`, '%m/%d/%Y'),
        '%Y-%m'
    ) AS sales_month,

    ROUND(SUM(Sales), 2) AS monthly_sales,

     ROUND(SUM(Profit), 2) AS monthly_profit,

    COUNT(DISTINCT `Order ID`) AS total_orders

FROM superstore

GROUP BY sales_month

ORDER BY sales_month;
SELECT
    Region,
    ROUND(SUM(Sales), 2) AS total_sales,
    ROUND(SUM(Profit), 2) AS total_profit,
    COUNT(DISTINCT `Order ID`) AS total_orders
FROM superstore
GROUP BY Region
ORDER BY total_sales DESC;
SELECT
    `Customer ID`,
    `Customer Name`,
    ROUND(SUM(Sales), 2) AS total_sales,
    ROUND(SUM(Profit), 2) AS total_profit
FROM superstore
GROUP BY `Customer ID`, `Customer Name`
ORDER BY total_sales DESC
LIMIT 10;
SELECT
    `Product Name`,
    ROUND(SUM(Sales), 2) AS total_sales,
    ROUND(SUM(Profit), 2) AS total_profit
FROM superstore
GROUP BY `Product Name`
ORDER BY total_sales DESC
LIMIT 10;
SELECT
    `Product Name`,
    ROUND(SUM(Sales), 2) AS total_sales,
    ROUND(SUM(Profit), 2) AS total_profit
FROM superstore
GROUP BY `Product Name`
HAVING SUM(Profit) < 0
ORDER BY total_profit ASC;
SELECT
    `Ship Mode`,
    COUNT(DISTINCT `Order ID`) AS total_orders,
    ROUND(SUM(Sales), 2) AS total_sales,
    ROUND(AVG(Sales), 2) AS average_sales
FROM superstore
GROUP BY `Ship Mode`
ORDER BY total_orders DESC;
SELECT
    Discount,
    COUNT(*) AS total_records,
    ROUND(AVG(Profit), 2) AS average_profit,
    ROUND(SUM(Sales), 2) AS total_sales
FROM superstore
GROUP BY Discount
ORDER BY Discount;