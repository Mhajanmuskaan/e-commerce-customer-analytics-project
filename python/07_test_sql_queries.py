import sqlite3
import pandas as pd
from pathlib import Path

# File paths
database_file = Path("data/ecommerce_customer_analytics.db")
sql_outputs_folder = Path("outputs/sql_outputs")

# Create output folder
sql_outputs_folder.mkdir(parents=True, exist_ok=True)

# Connect to SQLite database
conn = sqlite3.connect(database_file)

print("Connected to SQLite database successfully!")
print("-" * 60)

# SQL queries to test and export
queries = {
    "overall_business_kpis": """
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
    """,

    "monthly_revenue_trend": """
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
    """,

    "top_10_countries_by_revenue": """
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
    """,

    "top_10_products_by_revenue": """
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
    """,

    "top_10_customers_by_revenue": """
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
    """,

    "repeat_customer_analysis": """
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
    """,

    "rfm_segment_summary": """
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
    """,

    "at_risk_customers": """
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
    """,

    "monthly_new_vs_returning_customers": """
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
    """,

    "best_revenue_months": """
        SELECT
            YearMonth,
            ROUND(TotalRevenue, 2) AS total_revenue,
            TotalTransactions,
            TotalCustomers,
            ROUND(AverageOrderValue, 2) AS average_order_value
        FROM monthly_revenue_trend
        ORDER BY TotalRevenue DESC
        LIMIT 5;
    """
}

# Run and export each query
for query_name, query in queries.items():
    print(f"\nRunning query: {query_name}")
    result = pd.read_sql_query(query, conn)

    print(result.head(10))

    output_file = sql_outputs_folder / f"{query_name}.csv"
    result.to_csv(output_file, index=False)

    print(f"Saved: {output_file}")

# Close connection
conn.close()

print("\nAll SQL queries tested and exported successfully!")