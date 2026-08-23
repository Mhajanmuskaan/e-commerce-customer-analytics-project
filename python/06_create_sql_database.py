import pandas as pd
import sqlite3
from pathlib import Path

# File paths
data_folder = Path("data")
outputs_folder = Path("outputs")
database_file = data_folder / "ecommerce_customer_analytics.db"

# Load CSV files
transactions = pd.read_csv(data_folder / "processed_online_retail.csv")
rfm_segments = pd.read_csv(outputs_folder / "rfm_customer_segments.csv")
rfm_summary = pd.read_csv(outputs_folder / "rfm_segment_summary.csv")
monthly_revenue = pd.read_csv(outputs_folder / "monthly_revenue_trend.csv")
monthly_retention = pd.read_csv(outputs_folder / "monthly_retention_summary.csv")
country_summary = pd.read_csv(outputs_folder / "country_summary.csv")
product_summary = pd.read_csv(outputs_folder / "product_summary.csv")
customer_summary = pd.read_csv(outputs_folder / "customer_summary.csv")

print("Files loaded successfully!")
print("-" * 60)

# Create SQLite connection
conn = sqlite3.connect(database_file)

# Save tables to database
transactions.to_sql("transactions", conn, if_exists="replace", index=False)
rfm_segments.to_sql("rfm_customer_segments", conn, if_exists="replace", index=False)
rfm_summary.to_sql("rfm_segment_summary", conn, if_exists="replace", index=False)
monthly_revenue.to_sql("monthly_revenue_trend", conn, if_exists="replace", index=False)
monthly_retention.to_sql("monthly_retention_summary", conn, if_exists="replace", index=False)
country_summary.to_sql("country_summary", conn, if_exists="replace", index=False)
product_summary.to_sql("product_summary", conn, if_exists="replace", index=False)
customer_summary.to_sql("customer_summary", conn, if_exists="replace", index=False)

# Check table row counts
tables = [
    "transactions",
    "rfm_customer_segments",
    "rfm_segment_summary",
    "monthly_revenue_trend",
    "monthly_retention_summary",
    "country_summary",
    "product_summary",
    "customer_summary"
]

print("Database tables created:")
for table in tables:
    row_count = pd.read_sql_query(f"SELECT COUNT(*) AS row_count FROM {table}", conn)
    print(f"{table}: {row_count['row_count'][0]} rows")

# Close connection
conn.close()

print("\nSQLite database created successfully!")
print(database_file)