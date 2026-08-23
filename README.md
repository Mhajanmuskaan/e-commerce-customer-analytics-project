# E-Commerce Customer Analytics & Retention Project

## Project Overview

This project analyzes e-commerce transaction data to understand customer behavior, revenue performance, customer retention, and product performance.

The project uses Python, Pandas, SQL, SQLite, Matplotlib, Power BI, and GitHub to perform an end-to-end business analytics workflow. The goal is to transform raw transaction data into actionable insights about customer value, repeat purchasing behavior, RFM customer segments, retention trends, and top-performing products and markets.

---

## Business Objective

The main objective of this project is to answer key business questions such as:

* What is the overall revenue, customer count, and transaction volume?
* Which countries generate the most revenue?
* Which products generate the highest revenue and quantity sold?
* How many customers are repeat customers?
* Which customer segments generate the most revenue?
* Which customers are at risk of churn or inactivity?
* How does customer retention change over time?
* How can the business improve customer retention and revenue growth?

---

## Tools Used

* Python
* Pandas
* Matplotlib
* SQL
* SQLite
* Power BI
* Excel
* CSV
* GitHub

---

## Dataset

The project uses the Online Retail dataset, which contains transaction records from an online retail business.

The raw dataset contains:

* 541,909 rows
* 8 columns
* Invoice details
* Product information
* Customer IDs
* Country information
* Quantity, unit price, and invoice date

After cleaning, the dataset contains:

* 392,692 rows
* 15 columns
* 18,532 transactions
* 4,338 customers
* 3,665 products
* 37 countries
* No missing values
* No duplicate rows

---

## Data Cleaning

The raw dataset was cleaned and prepared using Python and Pandas.

Steps performed:

* Loaded the Excel dataset
* Removed duplicate rows
* Removed cancelled invoices
* Removed rows with missing CustomerID
* Removed rows with missing product descriptions
* Removed invalid transactions with Quantity less than or equal to 0
* Removed invalid transactions with UnitPrice less than or equal to 0
* Converted CustomerID and StockCode to string format
* Created a Revenue column
* Created date-based columns such as Year, Month, YearMonth, DayOfWeek, and Hour
* Exported the cleaned dataset as `processed_online_retail.csv`

---

## Project Structure

```text
E-Commerce-Customer-Analytics-Project/
│
├── data/
│   ├── online_retail.xlsx
│   ├── processed_online_retail.csv
│   └── ecommerce_customer_analytics.db
│
├── python/
│   ├── 01_data_cleaning.py
│   ├── 02_business_overview_analysis.py
│   ├── 03_rfm_customer_segmentation.py
│   ├── 04_retention_cohort_analysis.py
│   ├── 05_charts.py
│   ├── 06_create_sql_database.py
│   └── 07_test_sql_queries.py
│
├── sql/
│   └── 01_business_analysis_queries.sql
│
├── outputs/
│   ├── data_cleaning_summary.csv
│   ├── overall_business_metrics.csv
│   ├── monthly_revenue_trend.csv
│   ├── country_summary.csv
│   ├── product_summary.csv
│   ├── customer_summary.csv
│   ├── rfm_customer_segments.csv
│   ├── rfm_segment_summary.csv
│   ├── cohort_customer_counts.csv
│   ├── cohort_retention_rates.csv
│   ├── cohort_revenue.csv
│   ├── monthly_retention_summary.csv
│   └── sql_outputs/
│
├── charts/
│   ├── monthly_revenue_trend.png
│   ├── monthly_transactions_trend.png
│   ├── returning_customer_rate_trend.png
│   ├── new_vs_returning_customers.png
│   ├── rfm_customer_count_by_segment.png
│   ├── rfm_revenue_by_segment.png
│   ├── top_10_countries_by_revenue.png
│   ├── top_10_products_by_revenue.png
│   └── cohort_retention_heatmap.png
│
├── powerBI/
│   └── E_Commerce_Customer_Analytics_Dashboard.pbix
│
├── dashboard_screenshots/
│   ├── executive_overview.png
│   ├── customer_segmentation_analysis.png
│   ├── retention_analysis.png
│   └── product_market_analysis.png
│
├── .gitignore
└── README.md
```

---

## Analysis Performed

### 1. Business Overview Analysis

This analysis focused on overall business performance, including revenue, transactions, customers, products, countries, and repeat customers.

Key findings:

* Total revenue was approximately $8.89M.
* Total transactions were 18,532.
* Total customers were 4,338.
* Average order value was approximately $479.56.
* Average customer value was approximately $2,048.69.
* Repeat customer rate was 65.58%.

---

### 2. Country and Market Analysis

This analysis identified the countries generating the highest revenue.

Key findings:

* United Kingdom generated approximately 81.97% of total revenue.
* Netherlands, EIRE, Germany, and France were also among the top revenue-generating countries.
* Revenue was highly concentrated in the United Kingdom market.

---

### 3. Product Performance Analysis

This analysis focused on top products by revenue and quantity sold.

Key findings:

* PAPER CRAFT, LITTLE BIRDIE was the highest revenue product.
* REGENCY CAKESTAND 3 TIER was one of the strongest products by revenue and transaction count.
* WHITE HANGING HEART T-LIGHT HOLDER and JUMBO BAG RED RETROSPOT were also top-performing products.
* Some top products had unusually large one-time purchases, which should be reviewed as potential outliers.

---

### 4. RFM Customer Segmentation

RFM analysis was used to segment customers based on:

* Recency: how recently the customer purchased
* Frequency: how often the customer purchased
* Monetary value: how much revenue the customer generated

Customer segments created:

* Champions
* Loyal Customers
* At Risk
* Big Spenders
* Hibernating
* Need Attention
* New Customers
* Other Customers

Key findings:

* Champions represented 21.72% of customers.
* Champions generated 64.56% of total revenue.
* Hibernating customers represented 24.39% of customers but only generated 4.35% of revenue.
* At Risk customers generated 8.59% of revenue and should be targeted with retention campaigns.
* Big Spenders had the highest average revenue per customer.

---

### 5. Retention and Cohort Analysis

Retention analysis was performed to understand new customers, returning customers, and customer retention over time.

Key findings:

* Returning customer rate increased strongly over time.
* Returning customers became more important than new customers in later months.
* November 2011 was the strongest revenue month.
* December 2011 should be interpreted carefully because it is a partial month.
* Cohort analysis showed how customers from each first-purchase month returned in later months.

---

## SQL Analysis

A SQLite database was created from the cleaned and processed datasets.

Database file:

```text
data/ecommerce_customer_analytics.db
```

Tables created:

* transactions
* rfm_customer_segments
* rfm_segment_summary
* monthly_revenue_trend
* monthly_retention_summary
* country_summary
* product_summary
* customer_summary

SQL queries were written to answer business questions such as:

* Overall business KPIs
* Monthly revenue trends
* Top countries by revenue
* Top products by revenue
* Top customers by revenue
* Repeat customer rate
* RFM customer segment summary
* Revenue concentration by customer segment
* At-risk customers for retention campaigns
* Monthly new vs returning customers
* Best revenue months
* Customer lifetime value ranking
* Product revenue dependency

SQL outputs were exported into:

```text
outputs/sql_outputs/
```

---

## Power BI Dashboard

A Power BI dashboard was created with four pages.

### Page 1: Executive Overview

Includes:

* Total Revenue
* Total Transactions
* Customer Count
* Average Order Value
* Monthly Revenue Trend
* Top Countries by Revenue
* Revenue by Customer Segment

### Page 2: Customer Segmentation Analysis

Includes:

* Total Customers
* Average Recency Days
* Average Customer Value
* Customer Count by Segment
* Revenue by Customer Segment
* Average Revenue per Customer by Segment

### Page 3: Retention Analysis

Includes:

* New Customers
* Returning Customers
* Average Returning Customer Rate
* Returning Customer Rate Trend
* New vs Returning Customers
* Average Revenue per Customer Trend

### Page 4: Product & Market Analysis

Includes:

* Total Product Revenue
* Total Quantity Sold
* Total Products
* Top Products by Revenue
* Top Countries by Revenue
* Top Products by Quantity Sold

---

## Dashboard Screenshots

### Executive Overview

![Executive Overview](dashboard_screenshots/executive_overview.png)

### Customer Segmentation Analysis

![Customer Segmentation Analysis](dashboard_screenshots/customer_segmentation_analysis.png)

### Retention Analysis

![Retention Analysis](dashboard_screenshots/retention_analysis.png)

### Product & Market Analysis

![Product Market Analysis](dashboard_screenshots/product_market_analysis.png)

---

## Key Business Insights

1. The business generated approximately $8.89M in revenue from 18,532 transactions.
2. The dataset contains 4,338 customers and 3,665 products after cleaning.
3. Repeat customer rate was strong at 65.58%.
4. United Kingdom generated approximately 81.97% of total revenue.
5. Champions were only 21.72% of customers but generated 64.56% of revenue.
6. Hibernating customers were the largest segment by customer count but contributed a small share of revenue.
7. At Risk customers represent an important retention opportunity.
8. Returning customer rate increased over time.
9. November 2011 was the highest revenue month.
10. Revenue is concentrated among a small group of high-value customers and top products.

---

## Business Recommendations

Based on the analysis, the business should:

* Prioritize retention campaigns for At Risk customers.
* Create loyalty programs for Champions and Loyal Customers.
* Investigate why Hibernating customers stopped purchasing.
* Target Big Spenders with premium product recommendations.
* Protect and grow the United Kingdom market because it drives most revenue.
* Explore growth opportunities in countries such as Netherlands, EIRE, Germany, and France.
* Review top products for inventory planning and marketing campaigns.
* Investigate unusually large one-time purchases as potential outliers.
* Use returning customer trends to plan customer retention strategies.
* Focus on high-value customer segments instead of only increasing total customer count.

---

## How to Run the Project

### 1. Install required Python libraries

```bash
pip install pandas openpyxl matplotlib
```

### 2. Run data cleaning

```bash
python python/01_data_cleaning.py
```

### 3. Run business overview analysis

```bash
python python/02_business_overview_analysis.py
```

### 4. Run RFM customer segmentation

```bash
python python/03_rfm_customer_segmentation.py
```

### 5. Run retention and cohort analysis

```bash
python python/04_retention_cohort_analysis.py
```

### 6. Create charts

```bash
python python/05_charts.py
```

### 7. Create SQLite database

```bash
python python/06_create_sql_database.py
```

### 8. Test SQL queries

```bash
python python/07_test_sql_queries.py
```

---

## Dashboard File

The Power BI dashboard is available in:

```text
powerBI/E_Commerce_Customer_Analytics_Dashboard.pbix
```

---

## Project Status

Completed:

* Data cleaning
* Business overview analysis
* RFM customer segmentation
* Retention and cohort analysis
* Chart generation
* SQLite database creation
* SQL business analysis
* Power BI dashboard
* Dashboard screenshots
* Business insights and recommendations

---

## Author

Muskaan Mahajan
