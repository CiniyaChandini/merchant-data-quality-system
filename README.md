# Merchant Data Quality & Trend Monitoring System

## Project Overview

The Merchant Data Quality & Trend Monitoring System is an end-to-end data analytics and quality assurance pipeline designed to monitor merchant performance, identify data quality issues, analyze consumer behavior, and detect business anomalies.

The project combines transaction-level e-commerce data with Instacart consumer purchasing behavior data to simulate a production-style analytics workflow similar to those used by financial analytics and market intelligence companies.

## Business Problem

Organizations rely on accurate transaction and behavioral data to make strategic decisions.

Poor data quality can lead to:

* Incorrect revenue reporting
* Duplicate transaction records
* Missing business insights
* Undetected anomalies
* Inaccurate trend forecasting

This project addresses these challenges by implementing automated data cleaning, quality monitoring, trend analysis, anomaly detection, and dashboard reporting.

## Datasets Used

### 1. E-Commerce Dataset

Purpose:
Merchant transaction analysis and revenue monitoring.

Fields Used:

* InvoiceNo
* StockCode
* Description
* Quantity
* InvoiceDate
* UnitPrice
* CustomerID
* Country

### 2. Instacart Market Basket Analysis Dataset

Purpose:
Consumer purchasing behavior and product demand analysis.

Files Used:

* orders.csv
* order_products__prior.csv
* order_products__train.csv
* products.csv
* aisles.csv
* departments.csv

## Project Architecture

Raw Data
↓
Data Cleaning & Standardization
↓
Quality Validation Checks
↓
Trend Analysis
↓
Anomaly Detection
↓
Dashboard Generation
↓
QA Reporting

## Repository Structure

merchant-data-quality-system/

├── raw_data/

├── processed_data/

├── scripts/
│   ├── data_cleaning.py
│   ├── trend_analysis.py
│   ├── anomaly_detection.py
│   └── dashboard.py

├── outputs/
│   ├── cleaned_transactions.csv
│   ├── ecommerce_monthly_trends.csv
│   ├── ecommerce_merchant_summary.csv
│   ├── instacart_product_trends.csv
│   ├── instacart_user_behavior.csv
│   └── anomaly_report.csv

├── dashboards/
│   ├── merchant_dashboard.png
 
├── reports/
│   └── QA_Report.pdf

├── README.md

└── requirements.txt

## Data Management & Repository Strategy

To maintain a lightweight and production-ready repository, large datasets and generated outputs are not stored in this GitHub project.

### 1. Raw Data
The raw datasets (E-commerce and Instacart data from Kaggle) are excluded from version control due to size constraints and licensing considerations.

They can be downloaded from:
- https://www.kaggle.com/datasets/carrie1/ecommerce-data
- https://www.kaggle.com/c/instacart-market-basket-analysis

### 2. Processed Data
Intermediate processed datasets generated during pipeline execution are excluded from the repository to avoid redundancy and large file storage.

These files are recreated dynamically by running the scripts in the `scripts/` folder.

### 3. Output Data
Final outputs such as:
- cleaned_transactions.csv
- merchant trends
- anomaly detection reports

are generated dynamically when the pipeline is executed locally.

Due to size constraints and reproducibility design, all outputs are excluded from version control and can be regenerated using the provided scripts.

## Data Quality Checks

The following validation rules were implemented:

### Missing Value Detection

* Identification of null records
* Handling incomplete transactions

### Duplicate Detection

* Removal of duplicate transaction records
* Deduplication of merged datasets

### Merchant Standardization

Examples:

amazon → AMAZON

Amazon → AMAZON

AMAZON → AMAZON

### Data Type Validation

* Date parsing and formatting
* Numeric field validation
* Revenue calculations

### Invalid Transaction Filtering

* Negative transaction removal
* Zero-value transaction removal

## Trend Analysis

### Merchant Analytics

Generated Metrics:

* Monthly Revenue
* Transaction Volume
* Merchant Performance Ranking

Outputs:

* ecommerce_monthly_trends.csv
* ecommerce_merchant_summary.csv

### Consumer Behavior Analytics

Generated Metrics:

* Product Demand Score
* Reorder Rate
* User Activity Metrics

Outputs:

* instacart_product_trends.csv
* instacart_user_behavior.csv

## Anomaly Detection

A statistical anomaly detection framework was implemented using Z-score analysis.

Detected Anomalies:

### Revenue Anomalies

* Revenue spikes
* Revenue drops

### Transaction Anomalies

* Abnormal transaction volumes

### Product Demand Anomalies

* Unexpected demand surges
* Product activity outliers

### Consumer Behavior Anomalies

* Low reorder patterns
* Unusual purchasing behavior

Severity Levels:

* Low
* Medium
* High

Output:

* anomaly_report.csv

## Dashboard

The project includes a consolidated analytics dashboard generated using Python.

Dashboard Components:

* Monthly Revenue Trend
* Top Merchants by Revenue
* Product Demand Analysis
* Anomaly Severity Distribution

Dashboard Output:

* dashboards/merchant_dashboard.png

## Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib

## How to Run

### 1. Install Dependencies

pip install -r requirements.txt

### 2. Run Data Cleaning

python scripts/data_cleaning.py

### 3. Run Trend Analysis

python scripts/trend_analysis.py

### 4. Run Anomaly Detection

python scripts/anomaly_detection.py

### 5. Generate Dashboard

python scripts/dashboard.py

## Key Outputs

### Cleaned Data

* cleaned_transactions.csv

### Trend Analysis

* ecommerce_monthly_trends.csv
* ecommerce_merchant_summary.csv
* instacart_product_trends.csv
* instacart_user_behavior.csv

### Quality Monitoring

* anomaly_report.csv

### Reporting

* QA_Report.pdf
* merchant_dashboard.png

## Skills Demonstrated

* Data Cleaning
* Data Quality Assurance
* Data Validation
* Data Transformation
* Trend Analysis
* Anomaly Detection
* Business Intelligence
* Data Visualization
* Python Analytics Development

## Future Enhancements

* SQL-based data quality checks
* Automated pipeline scheduling
* Power BI integration
* Advanced anomaly detection models
* Real-time monitoring framework

## Author

Portfolio Project – Data Quality Assurance & Analytics

Designed to demonstrate practical skills in data quality monitoring, trend analysis, anomaly detection, and business intelligence reporting.
