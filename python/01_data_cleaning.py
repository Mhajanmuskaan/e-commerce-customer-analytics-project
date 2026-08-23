import pandas as pd
from pathlib import Path

# File paths
raw_file = Path("data/online_retail.xlsx")
processed_file = Path("data/processed_online_retail.csv")
summary_file = Path("outputs/data_cleaning_summary.csv")

# Make sure outputs folder exists
Path("outputs").mkdir(exist_ok=True)

# Load dataset
df = pd.read_excel(raw_file)

print("Dataset loaded successfully!")
print("-" * 60)

# Store initial information
initial_rows = len(df)
initial_columns = df.shape[1]
initial_duplicates = df.duplicated().sum()
missing_customer_ids = df["CustomerID"].isnull().sum()
missing_descriptions = df["Description"].isnull().sum()

# Convert InvoiceNo to string so we can detect cancellations
df["InvoiceNo"] = df["InvoiceNo"].astype(str)

# Identify cancelled invoices
cancelled_invoices = df["InvoiceNo"].str.startswith("C").sum()

# Identify invalid values
negative_or_zero_quantity = (df["Quantity"] <= 0).sum()
negative_or_zero_price = (df["UnitPrice"] <= 0).sum()

print("Initial dataset shape:")
print(df.shape)

print("\nInitial data quality checks:")
print("Duplicate rows:", initial_duplicates)
print("Missing CustomerID:", missing_customer_ids)
print("Missing Description:", missing_descriptions)
print("Cancelled invoice rows:", cancelled_invoices)
print("Rows with Quantity <= 0:", negative_or_zero_quantity)
print("Rows with UnitPrice <= 0:", negative_or_zero_price)

# Create a clean copy
clean_df = df.copy()

# Remove duplicate rows
clean_df = clean_df.drop_duplicates()

# Remove cancelled invoices
clean_df = clean_df[~clean_df["InvoiceNo"].str.startswith("C")]

# Remove rows without CustomerID because customer analytics needs customer-level data
clean_df = clean_df.dropna(subset=["CustomerID"])

# Remove rows without product description
clean_df = clean_df.dropna(subset=["Description"])

# Keep only valid sales transactions
clean_df = clean_df[(clean_df["Quantity"] > 0) & (clean_df["UnitPrice"] > 0)]

# Clean data types
clean_df["CustomerID"] = clean_df["CustomerID"].astype(int).astype(str)
clean_df["StockCode"] = clean_df["StockCode"].astype(str)
clean_df["Description"] = clean_df["Description"].astype(str).str.strip()
clean_df["Country"] = clean_df["Country"].astype(str).str.strip()
clean_df["InvoiceDate"] = pd.to_datetime(clean_df["InvoiceDate"])

# Create new business columns
clean_df["Revenue"] = clean_df["Quantity"] * clean_df["UnitPrice"]
clean_df["InvoiceDateOnly"] = clean_df["InvoiceDate"].dt.date
clean_df["Year"] = clean_df["InvoiceDate"].dt.year
clean_df["Month"] = clean_df["InvoiceDate"].dt.month
clean_df["YearMonth"] = clean_df["InvoiceDate"].dt.to_period("M").astype(str)
clean_df["DayOfWeek"] = clean_df["InvoiceDate"].dt.day_name()
clean_df["Hour"] = clean_df["InvoiceDate"].dt.hour

# Final checks
final_rows = len(clean_df)
final_columns = clean_df.shape[1]
rows_removed = initial_rows - final_rows

print("\nCleaned dataset shape:")
print(clean_df.shape)

print("\nRows removed during cleaning:")
print(rows_removed)

print("\nCleaned missing values:")
print(clean_df.isnull().sum())

print("\nCleaned duplicate rows:")
print(clean_df.duplicated().sum())

print("\nCleaned date range:")
print("Start date:", clean_df["InvoiceDate"].min())
print("End date:", clean_df["InvoiceDate"].max())

print("\nKey business metrics after cleaning:")
print("Total Revenue:", round(clean_df["Revenue"].sum(), 2))
print("Total Transactions:", clean_df["InvoiceNo"].nunique())
print("Total Customers:", clean_df["CustomerID"].nunique())
print("Total Products:", clean_df["StockCode"].nunique())
print("Total Countries:", clean_df["Country"].nunique())

# Save cleaned data
clean_df.to_csv(processed_file, index=False)

# Save cleaning summary
summary = pd.DataFrame({
    "Metric": [
        "Initial Rows",
        "Initial Columns",
        "Duplicate Rows Removed",
        "Missing CustomerID Rows",
        "Missing Description Rows",
        "Cancelled Invoice Rows",
        "Rows With Quantity <= 0",
        "Rows With UnitPrice <= 0",
        "Final Rows",
        "Final Columns",
        "Rows Removed",
        "Total Revenue",
        "Total Transactions",
        "Total Customers",
        "Total Products",
        "Total Countries"
    ],
    "Value": [
        initial_rows,
        initial_columns,
        initial_duplicates,
        missing_customer_ids,
        missing_descriptions,
        cancelled_invoices,
        negative_or_zero_quantity,
        negative_or_zero_price,
        final_rows,
        final_columns,
        rows_removed,
        round(clean_df["Revenue"].sum(), 2),
        clean_df["InvoiceNo"].nunique(),
        clean_df["CustomerID"].nunique(),
        clean_df["StockCode"].nunique(),
        clean_df["Country"].nunique()
    ]
})

summary.to_csv(summary_file, index=False)

print("\nFiles saved successfully:")
print(processed_file)
print(summary_file)