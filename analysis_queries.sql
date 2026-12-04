CREATE DATABASE Ecommerce_Analytics; #CREATE DATABASE

USE Ecommerce_Analytics;                #Create a database

CREATE TABLE Sales (
    InvoiceNo VARCHAR(20),
    StockCode VARCHAR(20),
    Description VARCHAR(255),
    Quantity INT,
    InvoiceDate DATETIME,
    UnitPrice DECIMAL(10,2),
    CustomerID VARCHAR(20),
    Country VARCHAR(100),
    Revenue DECIMAL(12,2));         #Create a table

SELECT * FROM CLEANED_SALES;      #Display all records

#Total revenue
SELECT SUM(Revenue) AS Total_Revenue FROM CLEANED_Sales;

#Top 10 products
SELECT Description, SUM(Revenue) AS Total_Revenue FROM CLEANED_Sales
GROUP BY Description
ORDER BY Total_Revenue DESC
LIMIT 10;

#Lowest 10 products
SELECT Description, SUM(Revenue) AS Total_Revenue FROM CLEANED_Sales
GROUP BY Description
ORDER BY Total_Revenue ASC
LIMIT 10;

#Top 10 customers
SELECT CustomerID, SUM(Revenue) AS Purchase_Value FROM CLEANED_Sales
GROUP BY CustomerID
ORDER BY Purchase_Value DESC
limit 10;

#Country-wise revenue
SELECT Country, SUM(Revenue) AS Total_Revenue FROM CLEANED_Sales
GROUP BY Country
ORDER BY Total_Revenue DESC;

#Monthly revenue
SELECT YEAR(InvoiceDate) AS Sales_Year, MONTH(InvoiceDate) AS Sales_Month,
    SUM(Revenue) AS Monthly_Revenue
FROM CLEANED_Sales
GROUP BY YEAR(InvoiceDate), MONTH(InvoiceDate)
ORDER BY Sales_Year, Sales_Month;

#Average order value
SELECT SUM(Revenue) / COUNT(DISTINCT InvoiceNo) AS Average_order_value
FROM CLEANED_Sales;

#Repeat customers
SELECT CustomerID,
    COUNT(DISTINCT InvoiceNo) AS Total_Orders
FROM CLEANED_Sales
GROUP BY CustomerID
HAVING COUNT(DISTINCT InvoiceNo) > 1
ORDER BY Total_Orders DESC;

#Product revenue contribution
SELECT
    Description,
    SUM(Revenue) AS Product_Revenue,
    SUM(Revenue) * 100.0 /
    SUM(SUM(Revenue)) OVER() AS Revenue_Percentage
FROM CLEANED_Sales
GROUP BY Description
ORDER BY Product_Revenue DESC;

#Customer purchase frequency
SELECT
    CustomerID,
    COUNT(DISTINCT InvoiceNo) AS Orders,
    SUM(Revenue) AS Total_Spent,
    AVG(Revenue) AS Average_Line_Value
FROM CLEANED_Sales
GROUP BY CustomerID
ORDER BY Total_Spent DESC;

USE Ecommerce_Analytics;

SHOW TABLES;

