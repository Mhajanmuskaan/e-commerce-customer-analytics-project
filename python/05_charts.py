import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# File paths
outputs_folder = Path("outputs")
charts_folder = Path("charts")

# Make sure charts folder exists
charts_folder.mkdir(exist_ok=True)

# Load analysis outputs
overall_metrics = pd.read_csv(outputs_folder / "overall_business_metrics.csv")
monthly_revenue = pd.read_csv(outputs_folder / "monthly_revenue_trend.csv")
country_summary = pd.read_csv(outputs_folder / "country_summary.csv")
product_summary = pd.read_csv(outputs_folder / "product_summary.csv")
rfm_segment_summary = pd.read_csv(outputs_folder / "rfm_segment_summary.csv")
monthly_retention = pd.read_csv(outputs_folder / "monthly_retention_summary.csv")
cohort_retention = pd.read_csv(outputs_folder / "cohort_retention_rates.csv", index_col=0)

print("Analysis output files loaded successfully!")
print("-" * 60)

# Convert date/month columns
monthly_revenue["YearMonth"] = monthly_revenue["YearMonth"].astype(str)
monthly_retention["InvoiceMonth"] = pd.to_datetime(monthly_retention["InvoiceMonth"]).dt.strftime("%Y-%m")

# 1. Monthly Revenue Trend
plt.figure(figsize=(12, 6))
plt.plot(monthly_revenue["YearMonth"], monthly_revenue["TotalRevenue"], marker="o")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(charts_folder / "monthly_revenue_trend.png")
plt.close()

# 2. Monthly Transactions Trend
plt.figure(figsize=(12, 6))
plt.plot(monthly_revenue["YearMonth"], monthly_revenue["TotalTransactions"], marker="o")
plt.title("Monthly Transactions Trend")
plt.xlabel("Month")
plt.ylabel("Total Transactions")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(charts_folder / "monthly_transactions_trend.png")
plt.close()

# 3. Returning Customer Rate Trend
plt.figure(figsize=(12, 6))
plt.plot(monthly_retention["InvoiceMonth"], monthly_retention["ReturningCustomerRate%"], marker="o")
plt.title("Returning Customer Rate Trend")
plt.xlabel("Month")
plt.ylabel("Returning Customer Rate %")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(charts_folder / "returning_customer_rate_trend.png")
plt.close()

# 4. New vs Returning Customers
plt.figure(figsize=(12, 6))
plt.plot(monthly_retention["InvoiceMonth"], monthly_retention["NewCustomers"], marker="o", label="New Customers")
plt.plot(monthly_retention["InvoiceMonth"], monthly_retention["ReturningCustomers"], marker="o", label="Returning Customers")
plt.title("New vs Returning Customers Over Time")
plt.xlabel("Month")
plt.ylabel("Number of Customers")
plt.xticks(rotation=45)
plt.legend()
plt.tight_layout()
plt.savefig(charts_folder / "new_vs_returning_customers.png")
plt.close()

# 5. RFM Customer Segments by Customer Count
rfm_customers = rfm_segment_summary.sort_values(by="TotalCustomers", ascending=True)

plt.figure(figsize=(12, 6))
plt.barh(rfm_customers["CustomerSegment"], rfm_customers["TotalCustomers"])
plt.title("Customer Count by RFM Segment")
plt.xlabel("Total Customers")
plt.ylabel("Customer Segment")
plt.tight_layout()
plt.savefig(charts_folder / "rfm_customer_count_by_segment.png")
plt.close()

# 6. RFM Customer Segments by Revenue
rfm_revenue = rfm_segment_summary.sort_values(by="TotalRevenue", ascending=True)

plt.figure(figsize=(12, 6))
plt.barh(rfm_revenue["CustomerSegment"], rfm_revenue["TotalRevenue"])
plt.title("Revenue by RFM Customer Segment")
plt.xlabel("Total Revenue")
plt.ylabel("Customer Segment")
plt.tight_layout()
plt.savefig(charts_folder / "rfm_revenue_by_segment.png")
plt.close()

# 7. Top 10 Countries by Revenue
top_countries = country_summary.head(10).sort_values(by="TotalRevenue", ascending=True)

plt.figure(figsize=(12, 6))
plt.barh(top_countries["Country"], top_countries["TotalRevenue"])
plt.title("Top 10 Countries by Revenue")
plt.xlabel("Total Revenue")
plt.ylabel("Country")
plt.tight_layout()
plt.savefig(charts_folder / "top_10_countries_by_revenue.png")
plt.close()

# 8. Top 10 Products by Revenue
top_products = product_summary.head(10).sort_values(by="TotalRevenue", ascending=True)

plt.figure(figsize=(12, 6))
plt.barh(top_products["Description"], top_products["TotalRevenue"])
plt.title("Top 10 Products by Revenue")
plt.xlabel("Total Revenue")
plt.ylabel("Product")
plt.tight_layout()
plt.savefig(charts_folder / "top_10_products_by_revenue.png")
plt.close()

# 9. Cohort Retention Heatmap using Matplotlib
cohort_retention_numeric = cohort_retention.apply(pd.to_numeric, errors="coerce")

plt.figure(figsize=(14, 8))
plt.imshow(cohort_retention_numeric, aspect="auto")
plt.title("Customer Cohort Retention Rate Heatmap")
plt.xlabel("Cohort Month Index")
plt.ylabel("Cohort Month")
plt.xticks(
    ticks=range(len(cohort_retention_numeric.columns)),
    labels=cohort_retention_numeric.columns
)
plt.yticks(
    ticks=range(len(cohort_retention_numeric.index)),
    labels=cohort_retention_numeric.index
)
plt.colorbar(label="Retention Rate %")
plt.tight_layout()
plt.savefig(charts_folder / "cohort_retention_heatmap.png")
plt.close()

print("Charts created successfully!")
print("-" * 60)

print(charts_folder / "monthly_revenue_trend.png")
print(charts_folder / "monthly_transactions_trend.png")
print(charts_folder / "returning_customer_rate_trend.png")
print(charts_folder / "new_vs_returning_customers.png")
print(charts_folder / "rfm_customer_count_by_segment.png")
print(charts_folder / "rfm_revenue_by_segment.png")
print(charts_folder / "top_10_countries_by_revenue.png")
print(charts_folder / "top_10_products_by_revenue.png")
print(charts_folder / "cohort_retention_heatmap.png")