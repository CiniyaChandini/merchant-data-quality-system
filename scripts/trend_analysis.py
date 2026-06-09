import pandas as pd
import os

BASE_DIR = os.path.dirname(os.path.dirname(__file__))

# LOAD DATASETS

def load_data():
    ecommerce_path = os.path.join(BASE_DIR, "outputs", "cleaned_transactions.csv")
    instacart_path = os.path.join(BASE_DIR, "processed_data", "instacart_cleaned.csv")

    ecommerce = pd.read_csv(ecommerce_path)
    instacart = pd.read_csv(instacart_path)

    return ecommerce, instacart



#  E-COMMERCE TRENDS (FINANCIAL QA LAYER)

def ecommerce_trends(df):

    df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"], errors="coerce")
    df["month"] = df["InvoiceDate"].dt.to_period("M")

    monthly = df.groupby("month").agg(
        total_revenue=("amount", "sum"),
        transaction_count=("InvoiceNo", "nunique"),
        avg_order_value=("amount", "mean")
    ).reset_index()

    monthly["source"] = "ecommerce"

    # Merchant-level summary
    merchant = df.groupby("merchant").agg(
        total_revenue=("amount", "sum"),
        transaction_count=("InvoiceNo", "nunique"),
        avg_order_value=("amount", "mean")
    ).reset_index()

    merchant["source"] = "merchant_summary"

    return monthly, merchant

#  INSTACART TRENDS (BEHAVIOR INTELLIGENCE LAYER)

def instacart_trends(df):

    # Product demand
    product_trend = df.groupby("product_id").agg(
        total_orders=("order_id", "count"),
        reorder_rate=("reordered", "mean")
    ).reset_index()

    product_trend["demand_score"] = (
        product_trend["total_orders"] * product_trend["reorder_rate"]
    )

    product_trend["source"] = "instacart"

    # User behavior (advanced signal)
    user_behavior = df.groupby("user_id").agg(
        total_orders=("order_id", "nunique"),
        avg_products_per_order=("product_id", "count")
    ).reset_index()

    user_behavior["source"] = "user_behavior"

    return product_trend, user_behavior

# SAVE OUTPUTS

def save(df, path):
    df.to_csv(path, index=False)

# MAIN PIPELINE

if __name__ == "__main__":

    print("📊 Starting Trend Analysis Engine...")

    ecommerce, instacart = load_data()

    # ECOMMERCE
   
    monthly, merchant = ecommerce_trends(ecommerce)

    save(monthly, os.path.join(BASE_DIR, "outputs", "ecommerce_monthly_trends.csv"))
    save(merchant, os.path.join(BASE_DIR, "outputs", "ecommerce_merchant_summary.csv"))

    # INSTACART
   
    product, user = instacart_trends(instacart)

    save(product, os.path.join(BASE_DIR, "outputs", "instacart_product_trends.csv"))
    save(user, os.path.join(BASE_DIR, "outputs", "instacart_user_behavior.csv"))

    print(" Trend Analysis Completed Successfully")