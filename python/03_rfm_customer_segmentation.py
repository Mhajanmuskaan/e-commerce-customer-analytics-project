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

# Reference date for recency calculation
# We use one day after the latest invoice date
reference_date = df["InvoiceDate"].max() + pd.Timedelta(days=1)

print("Reference date for RFM analysis:")
print(reference_date)

# Create customer-level RFM table
rfm = (
    df.groupby("CustomerID")
    .agg(
        LastPurchaseDate=("InvoiceDate", "max"),
        FirstPurchaseDate=("InvoiceDate", "min"),
        Frequency=("InvoiceNo", "nunique"),
        Monetary=("Revenue", "sum"),
        TotalQuantity=("Quantity", "sum")
    )
    .reset_index()
)

# Calculate Recency
rfm["Recency"] = (reference_date - rfm["LastPurchaseDate"]).dt.days

# Calculate customer lifespan and average order value
rfm["CustomerLifespanDays"] = (
    rfm["LastPurchaseDate"] - rfm["FirstPurchaseDate"]
).dt.days

rfm["AverageOrderValue"] = rfm["Monetary"] / rfm["Frequency"]

# Create RFM scores
# Recency: lower recency is better, so labels are reversed
rfm["RecencyScore"] = pd.qcut(
    rfm["Recency"].rank(method="first"),
    5,
    labels=[5, 4, 3, 2, 1]
).astype(int)

rfm["FrequencyScore"] = pd.qcut(
    rfm["Frequency"].rank(method="first"),
    5,
    labels=[1, 2, 3, 4, 5]
).astype(int)

rfm["MonetaryScore"] = pd.qcut(
    rfm["Monetary"].rank(method="first"),
    5,
    labels=[1, 2, 3, 4, 5]
).astype(int)

# Combined RFM score
rfm["RFMScore"] = (
    rfm["RecencyScore"].astype(str)
    + rfm["FrequencyScore"].astype(str)
    + rfm["MonetaryScore"].astype(str)
)

# Total numeric score
rfm["TotalRFMScore"] = (
    rfm["RecencyScore"] + rfm["FrequencyScore"] + rfm["MonetaryScore"]
)

# Customer segmentation function
def assign_segment(row):
    r = row["RecencyScore"]
    f = row["FrequencyScore"]
    m = row["MonetaryScore"]

    if r >= 4 and f >= 4 and m >= 4:
        return "Champions"
    elif r >= 3 and f >= 4 and m >= 3:
        return "Loyal Customers"
    elif r >= 4 and f <= 2:
        return "New Customers"
    elif r <= 2 and f >= 3 and m >= 3:
        return "At Risk"
    elif m >= 5 and f <= 3:
        return "Big Spenders"
    elif r == 3 and f >= 2:
        return "Need Attention"
    elif r <= 2 and f <= 2:
        return "Hibernating"
    else:
        return "Other Customers"

# Apply segmentation
rfm["CustomerSegment"] = rfm.apply(assign_segment, axis=1)

# Segment summary
segment_summary = (
    rfm.groupby("CustomerSegment")
    .agg(
        TotalCustomers=("CustomerID", "nunique"),
        TotalRevenue=("Monetary", "sum"),
        AverageRevenuePerCustomer=("Monetary", "mean"),
        AverageRecencyDays=("Recency", "mean"),
        AverageFrequency=("Frequency", "mean"),
        AverageOrderValue=("AverageOrderValue", "mean")
    )
    .reset_index()
    .sort_values(by="TotalRevenue", ascending=False)
)

# Add percentage columns
total_customers = rfm["CustomerID"].nunique()
total_revenue = rfm["Monetary"].sum()

segment_summary["CustomerShare%"] = (
    segment_summary["TotalCustomers"] / total_customers
) * 100

segment_summary["RevenueShare%"] = (
    segment_summary["TotalRevenue"] / total_revenue
) * 100

# Round numeric columns
segment_summary["TotalRevenue"] = segment_summary["TotalRevenue"].round(2)
segment_summary["AverageRevenuePerCustomer"] = segment_summary["AverageRevenuePerCustomer"].round(2)
segment_summary["AverageRecencyDays"] = segment_summary["AverageRecencyDays"].round(2)
segment_summary["AverageFrequency"] = segment_summary["AverageFrequency"].round(2)
segment_summary["AverageOrderValue"] = segment_summary["AverageOrderValue"].round(2)
segment_summary["CustomerShare%"] = segment_summary["CustomerShare%"].round(2)
segment_summary["RevenueShare%"] = segment_summary["RevenueShare%"].round(2)

print("\nRFM customer table created successfully!")
print("Total customers analyzed:", total_customers)

print("\nCustomer Segment Summary:")
print(segment_summary)

print("\nTop 10 Customers by RFM Score and Revenue:")
top_customers = rfm.sort_values(
    by=["TotalRFMScore", "Monetary"],
    ascending=[False, False]
).head(10)

print(top_customers[
    [
        "CustomerID",
        "Recency",
        "Frequency",
        "Monetary",
        "RecencyScore",
        "FrequencyScore",
        "MonetaryScore",
        "RFMScore",
        "CustomerSegment"
    ]
])

# Save outputs
rfm.to_csv(outputs_folder / "rfm_customer_segments.csv", index=False)
segment_summary.to_csv(outputs_folder / "rfm_segment_summary.csv", index=False)

print("\nFiles saved successfully:")
print(outputs_folder / "rfm_customer_segments.csv")
print(outputs_folder / "rfm_segment_summary.csv")