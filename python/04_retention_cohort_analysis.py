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

# Create invoice month
df["InvoiceMonth"] = df["InvoiceDate"].dt.to_period("M").dt.to_timestamp()

# Find first purchase month for each customer
customer_first_purchase = (
    df.groupby("CustomerID")["InvoiceMonth"]
    .min()
    .reset_index()
    .rename(columns={"InvoiceMonth": "CohortMonth"})
)

# Merge cohort month back into main data
df = df.merge(customer_first_purchase, on="CustomerID", how="left")

# Function to calculate month difference
def calculate_month_difference(invoice_month, cohort_month):
    return (
        (invoice_month.dt.year - cohort_month.dt.year) * 12
        + (invoice_month.dt.month - cohort_month.dt.month)
        + 1
    )

# Create cohort index
df["CohortIndex"] = calculate_month_difference(df["InvoiceMonth"], df["CohortMonth"])

# Cohort customer count
cohort_customer_counts = (
    df.groupby(["CohortMonth", "CohortIndex"])["CustomerID"]
    .nunique()
    .reset_index()
)

cohort_customer_counts_pivot = cohort_customer_counts.pivot(
    index="CohortMonth",
    columns="CohortIndex",
    values="CustomerID"
)

# Calculate cohort retention rates
cohort_sizes = cohort_customer_counts_pivot.iloc[:, 0]
cohort_retention_rates = cohort_customer_counts_pivot.divide(cohort_sizes, axis=0) * 100

# Cohort revenue
cohort_revenue = (
    df.groupby(["CohortMonth", "CohortIndex"])["Revenue"]
    .sum()
    .reset_index()
)

cohort_revenue_pivot = cohort_revenue.pivot(
    index="CohortMonth",
    columns="CohortIndex",
    values="Revenue"
)

# Monthly customer behavior
monthly_customer_behavior = (
    df.groupby("InvoiceMonth")
    .agg(
        TotalRevenue=("Revenue", "sum"),
        TotalTransactions=("InvoiceNo", "nunique"),
        TotalCustomers=("CustomerID", "nunique"),
        TotalQuantity=("Quantity", "sum")
    )
    .reset_index()
)

# Identify new vs returning customers per month
customer_months = df[["CustomerID", "InvoiceMonth", "CohortMonth"]].drop_duplicates()

customer_months["CustomerType"] = customer_months.apply(
    lambda row: "New Customer" if row["InvoiceMonth"] == row["CohortMonth"] else "Returning Customer",
    axis=1
)

monthly_customer_type = (
    customer_months.groupby(["InvoiceMonth", "CustomerType"])["CustomerID"]
    .nunique()
    .reset_index()
)

monthly_customer_type_pivot = monthly_customer_type.pivot(
    index="InvoiceMonth",
    columns="CustomerType",
    values="CustomerID"
).fillna(0).reset_index()

# Make sure both columns exist
if "New Customer" not in monthly_customer_type_pivot.columns:
    monthly_customer_type_pivot["New Customer"] = 0

if "Returning Customer" not in monthly_customer_type_pivot.columns:
    monthly_customer_type_pivot["Returning Customer"] = 0

monthly_customer_type_pivot["TotalCustomers"] = (
    monthly_customer_type_pivot["New Customer"]
    + monthly_customer_type_pivot["Returning Customer"]
)

monthly_customer_type_pivot["ReturningCustomerRate%"] = (
    monthly_customer_type_pivot["Returning Customer"]
    / monthly_customer_type_pivot["TotalCustomers"]
) * 100

# Merge monthly revenue and customer type data
monthly_retention_summary = monthly_customer_behavior.merge(
    monthly_customer_type_pivot,
    on="InvoiceMonth",
    how="left"
)

monthly_retention_summary["AverageRevenuePerCustomer"] = (
    monthly_retention_summary["TotalRevenue"]
    / monthly_retention_summary["TotalCustomers_x"]
)

# Clean column names
monthly_retention_summary = monthly_retention_summary.rename(
    columns={
        "TotalCustomers_x": "TotalCustomers",
        "New Customer": "NewCustomers",
        "Returning Customer": "ReturningCustomers"
    }
)

monthly_retention_summary = monthly_retention_summary[
    [
        "InvoiceMonth",
        "TotalRevenue",
        "TotalTransactions",
        "TotalCustomers",
        "NewCustomers",
        "ReturningCustomers",
        "ReturningCustomerRate%",
        "AverageRevenuePerCustomer",
        "TotalQuantity"
    ]
]

# Round values
monthly_retention_summary["TotalRevenue"] = monthly_retention_summary["TotalRevenue"].round(2)
monthly_retention_summary["ReturningCustomerRate%"] = monthly_retention_summary["ReturningCustomerRate%"].round(2)
monthly_retention_summary["AverageRevenuePerCustomer"] = monthly_retention_summary["AverageRevenuePerCustomer"].round(2)

# Print outputs
print("\nCohort Customer Counts:")
print(cohort_customer_counts_pivot.head())

print("\nCohort Retention Rates:")
print(cohort_retention_rates.round(2).head())

print("\nMonthly Retention Summary:")
print(monthly_retention_summary)

# Save outputs
cohort_customer_counts_pivot.to_csv(outputs_folder / "cohort_customer_counts.csv")
cohort_retention_rates.round(2).to_csv(outputs_folder / "cohort_retention_rates.csv")
cohort_revenue_pivot.round(2).to_csv(outputs_folder / "cohort_revenue.csv")
monthly_retention_summary.to_csv(outputs_folder / "monthly_retention_summary.csv", index=False)

print("\nFiles saved successfully:")
print(outputs_folder / "cohort_customer_counts.csv")
print(outputs_folder / "cohort_retention_rates.csv")
print(outputs_folder / "cohort_revenue.csv")
print(outputs_folder / "monthly_retention_summary.csv")