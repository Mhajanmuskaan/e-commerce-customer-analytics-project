-- ============================================================
-- E-Commerce Customer Analytics & Retention Project
-- SQL Business Analysis Queries
-- ============================================================

-- 1. Overall business KPIs
SELECT
    ROUND(SUM(Revenue), 2) AS total_revenue,
    COUNT(DISTINCT InvoiceNo) AS total_transactions,
    COUNT(DISTINCT CustomerID) AS total_customers,
    COUNT(DISTINCT StockCode) AS total_products,
    COUNT(DISTINCT Country) AS total_countries,
    SUM(Quantity) AS total_quantity_sold,
    ROUND(SUM(Revenue) / COUNT(DISTINCT InvoiceNo), 2) AS average_order_value,
    ROUND(SUM(Revenue) / COUNT(DISTINCT CustomerID), 2) AS average_customer_value
FROM transactions;


-- 2. Monthly revenue trend
SELECT
    YearMonth,
    ROUND(SUM(Revenue), 2) AS total_revenue,
    COUNT(DISTINCT InvoiceNo) AS total_transactions,
    COUNT(DISTINCT CustomerID) AS total_customers,
    SUM(Quantity) AS total_quantity_sold,
    ROUND(SUM(Revenue) / COUNT(DISTINCT InvoiceNo), 2) AS average_order_value
FROM transactions
GROUP BY YearMonth
ORDER BY YearMonth;


-- 3. Top 10 countries by revenue
SELECT
    Country,
    ROUND(SUM(Revenue), 2) AS total_revenue,
    COUNT(DISTINCT InvoiceNo) AS total_transactions,
    COUNT(DISTINCT CustomerID) AS total_customers,
    SUM(Quantity) AS total_quantity_sold,
    ROUND(SUM(Revenue) * 100.0 / (SELECT SUM(Revenue) FROM transactions), 2) AS revenue_share_percent
FROM transactions
GROUP BY Country
ORDER BY total_revenue DESC
LIMIT 10;


-- 4. Top 10 products by revenue
SELECT
    StockCode,
    Description,
    ROUND(SUM(Revenue), 2) AS total_revenue,
    SUM(Quantity) AS total_quantity_sold,
    COUNT(DISTINCT InvoiceNo) AS total_transactions,
    COUNT(DISTINCT CustomerID) AS total_customers
FROM transactions
GROUP BY StockCode, Description
ORDER BY total_revenue DESC
LIMIT 10;


-- 5. Top 10 customers by revenue
SELECT
    CustomerID,
    ROUND(SUM(Revenue), 2) AS total_revenue,
    COUNT(DISTINCT InvoiceNo) AS total_transactions,
    SUM(Quantity) AS total_quantity_purchased,
    ROUND(SUM(Revenue) / COUNT(DISTINCT InvoiceNo), 2) AS average_order_value
FROM transactions
GROUP BY CustomerID
ORDER BY total_revenue DESC
LIMIT 10;


-- 6. Repeat customer analysis
WITH customer_orders AS (
    SELECT
        CustomerID,
        COUNT(DISTINCT InvoiceNo) AS total_orders
    FROM transactions
    GROUP BY CustomerID
)
SELECT
    COUNT(CustomerID) AS total_customers,
    SUM(CASE WHEN total_orders > 1 THEN 1 ELSE 0 END) AS repeat_customers,
    SUM(CASE WHEN total_orders = 1 THEN 1 ELSE 0 END) AS one_time_customers,
    ROUND(SUM(CASE WHEN total_orders > 1 THEN 1 ELSE 0 END) * 100.0 / COUNT(CustomerID), 2) AS repeat_customer_rate_percent
FROM customer_orders;


-- 7. RFM customer segment summary
SELECT
    CustomerSegment,
    TotalCustomers,
    ROUND(TotalRevenue, 2) AS total_revenue,
    ROUND(AverageRevenuePerCustomer, 2) AS average_revenue_per_customer,
    ROUND(AverageRecencyDays, 2) AS average_recency_days,
    ROUND(AverageFrequency, 2) AS average_frequency,
    ROUND(AverageOrderValue, 2) AS average_order_value,
    ROUND("CustomerShare%", 2) AS customer_share_percent,
    ROUND("RevenueShare%", 2) AS revenue_share_percent
FROM rfm_segment_summary
ORDER BY TotalRevenue DESC;


-- 8. Revenue concentration by customer segment
SELECT
    CustomerSegment,
    COUNT(CustomerID) AS total_customers,
    ROUND(SUM(Monetary), 2) AS total_revenue,
    ROUND(SUM(Monetary) * 100.0 / (SELECT SUM(Monetary) FROM rfm_customer_segments), 2) AS revenue_share_percent
FROM rfm_customer_segments
GROUP BY CustomerSegment
ORDER BY total_revenue DESC;


-- 9. Champions segment customers
SELECT
    CustomerID,
    Recency,
    Frequency,
    ROUND(Monetary, 2) AS total_revenue,
    ROUND(AverageOrderValue, 2) AS average_order_value,
    RFMScore,
    CustomerSegment
FROM rfm_customer_segments
WHERE CustomerSegment = 'Champions'
ORDER BY Monetary DESC
LIMIT 20;


-- 10. At-risk customers for retention campaign
SELECT
    CustomerID,
    Recency,
    Frequency,
    ROUND(Monetary, 2) AS total_revenue,
    ROUND(AverageOrderValue, 2) AS average_order_value,
    RFMScore,
    CustomerSegment
FROM rfm_customer_segments
WHERE CustomerSegment = 'At Risk'
ORDER BY Monetary DESC
LIMIT 20;


-- 11. Hibernating customers
SELECT
    CustomerID,
    Recency,
    Frequency,
    ROUND(Monetary, 2) AS total_revenue,
    RFMScore,
    CustomerSegment
FROM rfm_customer_segments
WHERE CustomerSegment = 'Hibernating'
ORDER BY Recency DESC
LIMIT 20;


-- 12. Monthly new vs returning customers
SELECT
    InvoiceMonth,
    TotalCustomers,
    NewCustomers,
    ReturningCustomers,
    ROUND("ReturningCustomerRate%", 2) AS returning_customer_rate_percent,
    ROUND(TotalRevenue, 2) AS total_revenue,
    ROUND(AverageRevenuePerCustomer, 2) AS average_revenue_per_customer
FROM monthly_retention_summary
ORDER BY InvoiceMonth;


-- 13. Best revenue months
SELECT
    YearMonth,
    ROUND(TotalRevenue, 2) AS total_revenue,
    TotalTransactions,
    TotalCustomers,
    ROUND(AverageOrderValue, 2) AS average_order_value
FROM monthly_revenue_trend
ORDER BY TotalRevenue DESC
LIMIT 5;


-- 14. Customer lifetime value ranking
SELECT
    CustomerID,
    ROUND(TotalRevenue, 2) AS total_revenue,
    TotalTransactions,
    TotalQuantity,
    FirstPurchaseDate,
    LastPurchaseDate,
    CustomerLifespanDays,
    ROUND(AverageOrderValue, 2) AS average_order_value
FROM customer_summary
ORDER BY TotalRevenue DESC
LIMIT 20;


-- 15. Product revenue dependency
SELECT
    Description,
    ROUND(TotalRevenue, 2) AS total_revenue,
    TotalQuantity,
    TotalTransactions,
    TotalCustomers,
    ROUND(TotalRevenue * 100.0 / (SELECT SUM(TotalRevenue) FROM product_summary), 2) AS revenue_share_percent
FROM product_summary
ORDER BY TotalRevenue DESC
LIMIT 20;