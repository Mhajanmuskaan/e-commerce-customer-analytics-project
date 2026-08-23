import pandas as pd
from pathlib import Path

# File paths
processed_file = Path("data/processed_online_retail.csv")
outputs_folder = Path("outputs")

# Make sure outputs folder exists
outputs_folder.mkdir(exist_ok=True)

# Load cleaned dataset
df = pd.read_csv(
    processed_file,
    dtype={
        "InvoiceNo": str,
        "StockCode": str,
        "CustomerID": str
    },
    parse_dates=["InvoiceDate"]
)

print("Cleaned dataset loaded successfully!")
print("-" * 60)

# Overall business KPIs
total_revenue = df["Revenue"].sum()
total_transactions = df["InvoiceNo"].nunique()
total_customers = df["CustomerID"].nunique()
total_products = df["StockCode"].nunique()
total_countries = df["Country"].nunique()
total_quantity_sold = df["Quantity"].sum()
average_order_value = total_revenue / total_transactions
average_customer_value = total_revenue / total_customers

# Customer repeat purchase analysis
customer_orders = df.groupby("CustomerID")["InvoiceNo"].nunique().reset_index()
customer_orders.columns = ["CustomerID", "TotalOrders"]

repeat_customers = customer_orders[customer_orders["TotalOrders"] > 1]["CustomerID"].nunique()
repeat_customer_rate = (repeat_customers / total_customers) * 100

overall_metrics = pd.DataFrame({
    "Metric": [
        "Total Revenue",
        "Total Transactions",
        "Total Customers",
        "Total Products",
        "Total Countries",
        "Total Quantity Sold",
        "Average Order Value",
        "Average Customer Value",
        "Repeat Customers",
        "Repeat Customer Rate %"
    ],
    "Value": [
        round(total_revenue, 2),
        total_transactions,
        total_customers,
        total_products,
        total_countries,
        total_quantity_sold,
        round(average_order_value, 2),
        round(average_customer_value, 2),
        repeat_customers,
        round(repeat_customer_rate, 2)
    ]
})

print("\nOverall Business Metrics:")
print(overall_metrics)

# Monthly revenue trend
monthly_revenue = (
    df.groupby("YearMonth")
    .agg(
        TotalRevenue=("Revenue", "sum"),
        TotalTransactions=("InvoiceNo", "nunique"),
        TotalCustomers=("CustomerID", "nunique"),
        TotalQuantity=("Quantity", "sum")
    )
    .reset_index()
)

monthly_revenue["AverageOrderValue"] = monthly_revenue["TotalRevenue"] / monthly_revenue["TotalTransactions"]

print("\nMonthly Revenue Trend:")
print(monthly_revenue.head())

# Country performance
country_summary = (
    df.groupby("Country")
    .agg(
        TotalRevenue=("Revenue", "sum"),
        TotalTransactions=("InvoiceNo", "nunique"),
        TotalCustomers=("CustomerID", "nunique"),
        TotalQuantity=("Quantity", "sum")
    )
    .reset_index()
    .sort_values(by="TotalRevenue", ascending=False)
)

country_summary["RevenueShare%"] = (country_summary["TotalRevenue"] / total_revenue) * 100

print("\nTop 10 Countries by Revenue:")
print(country_summary.head(10))

# Product performance
product_summary = (
    df.groupby(["StockCode", "Description"])
    .agg(
        TotalRevenue=("Revenue", "sum"),
        TotalQuantity=("Quantity", "sum"),
        TotalTransactions=("InvoiceNo", "nunique"),
        TotalCustomers=("CustomerID", "nunique")
    )
    .reset_index()
    .sort_values(by="TotalRevenue", ascending=False)
)

print("\nTop 10 Products by Revenue:")
print(product_summary.head(10))

# Customer performance
customer_summary = (
    df.groupby("CustomerID")
    .agg(
        TotalRevenue=("Revenue", "sum"),
        TotalTransactions=("InvoiceNo", "nunique"),
        TotalQuantity=("Quantity", "sum"),
        FirstPurchaseDate=("InvoiceDate", "min"),
        LastPurchaseDate=("InvoiceDate", "max")
    )
    .reset_index()
    .sort_values(by="TotalRevenue", ascending=False)
)

customer_summary["CustomerLifespanDays"] = (
    customer_summary["LastPurchaseDate"] - customer_summary["FirstPurchaseDate"]
).dt.days

customer_summary["AverageOrderValue"] = (
    customer_summary["TotalRevenue"] / customer_summary["TotalTransactions"]
)

print("\nTop 10 Customers by Revenue:")
print(customer_summary.head(10))

# Save outputs
overall_metrics.to_csv(outputs_folder / "overall_business_metrics.csv", index=False)
monthly_revenue.to_csv(outputs_folder / "monthly_revenue_trend.csv", index=False)
country_summary.to_csv(outputs_folder / "country_summary.csv", index=False)
product_summary.to_csv(outputs_folder / "product_summary.csv", index=False)
customer_summary.to_csv(outputs_folder / "customer_summary.csv", index=False)

print("\nFiles saved successfully:")
print(outputs_folder / "overall_business_metrics.csv")
print(outputs_folder / "monthly_revenue_trend.csv")
print(outputs_folder / "country_summary.csv")
print(outputs_folder / "product_summary.csv")
print(outputs_folder / "customer_summary.csv")