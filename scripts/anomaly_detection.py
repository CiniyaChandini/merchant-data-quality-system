import pandas as pd
import numpy as np
import os

BASE_DIR = os.path.dirname(os.path.dirname(__file__))

# LOAD DATA

def load_data():

    ecommerce_path = os.path.join(BASE_DIR, "outputs", "cleaned_transactions.csv")
    instacart_path = os.path.join(BASE_DIR, "processed_data", "instacart_cleaned.csv")

    ecommerce = pd.read_csv(ecommerce_path)
    instacart = pd.read_csv(instacart_path)

    return ecommerce, instacart

#  E-COMMERCE ANOMALY DETECTION

def ecommerce_anomalies(df):

    df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"], errors="coerce")
    df["date"] = df["InvoiceDate"].dt.date

    daily = df.groupby("date").agg(
        revenue=("amount", "sum"),
        transactions=("InvoiceNo", "nunique")
    ).reset_index()

    # Z-score calculation
    daily["rev_zscore"] = (daily["revenue"] - daily["revenue"].mean()) / daily["revenue"].std()
    daily["txn_zscore"] = (daily["transactions"] - daily["transactions"].mean()) / daily["transactions"].std()

    anomalies = []

    for _, row in daily.iterrows():

        if abs(row["rev_zscore"]) > 2:
            anomalies.append([
                "ecommerce",
                "revenue_anomaly",
                "high" if abs(row["rev_zscore"]) > 3 else "medium",
                row["date"],
                row["revenue"]
            ])

        if abs(row["txn_zscore"]) > 2:
            anomalies.append([
                "ecommerce",
                "transaction_anomaly",
                "high" if abs(row["txn_zscore"]) > 3 else "medium",
                row["date"],
                row["transactions"]
            ])

    return anomalies

#  INSTACART ANOMALY DETECTION

def instacart_anomalies(df):

    product_stats = df.groupby("product_id").agg(
        orders=("order_id", "count"),
        reorder_rate=("reordered", "mean")
    ).reset_index()

    # Z-score for demand
    product_stats["zscore"] = (
        product_stats["orders"] - product_stats["orders"].mean()
    ) / product_stats["orders"].std()

    anomalies = []

    for _, row in product_stats.iterrows():

        if abs(row["zscore"]) > 2:
            anomalies.append([
                "instacart",
                "product_demand_anomaly",
                "high" if abs(row["zscore"]) > 3 else "medium",
                row["product_id"],
                row["orders"]
            ])

        if row["reorder_rate"] < 0.1:
            anomalies.append([
                "instacart",
                "low_reorder_anomaly",
                "low",
                row["product_id"],
                row["reorder_rate"]
            ])

    return anomalies

# SAVE OUTPUT

def save(df, path):
    df.to_csv(path, index=False)

# MAIN PIPELINE

if __name__ == "__main__":

    print(" Starting Anomaly Detection Engine...")

    ecommerce, instacart = load_data()

    e_anomalies = ecommerce_anomalies(ecommerce)
    i_anomalies = instacart_anomalies(instacart)

    all_anomalies = pd.DataFrame(
        e_anomalies + i_anomalies,
        columns=["source", "anomaly_type", "severity", "entity", "value"]
    )

    output_path = os.path.join(BASE_DIR, "outputs", "anomaly_report.csv")
    save(all_anomalies, output_path)

    print(" Anomaly Detection Completed Successfully")