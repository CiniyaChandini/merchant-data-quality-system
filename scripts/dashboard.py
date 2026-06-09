import pandas as pd
import matplotlib.pyplot as plt
import os

# BASE DIRECTORY

BASE_DIR = os.path.dirname(os.path.dirname(__file__))

# LOAD DATA

monthly = pd.read_csv(
    os.path.join(BASE_DIR, "outputs", "ecommerce_monthly_trends.csv")
)

merchant = pd.read_csv(
    os.path.join(BASE_DIR, "outputs", "ecommerce_merchant_summary.csv")
)

products = pd.read_csv(
    os.path.join(BASE_DIR, "outputs", "instacart_product_trends.csv")
)

anomalies = pd.read_csv(
    os.path.join(BASE_DIR, "outputs", "anomaly_report.csv")
)

# CREATE DASHBOARD

fig = plt.figure(figsize=(16, 10))

# 1. Monthly Revenue Trend

ax1 = plt.subplot(2, 2, 1)

monthly = monthly.sort_values("month")

ax1.plot(
    monthly["month"].astype(str),
    monthly["total_revenue"]
)

ax1.set_title("Monthly Revenue Trend")
ax1.tick_params(axis="x", rotation=45)

# 2. Top Merchants

ax2 = plt.subplot(2, 2, 2)

top_merchants = merchant.sort_values(
    "total_revenue",
    ascending=False
).head(10)

ax2.bar(
    top_merchants["merchant"],
    top_merchants["total_revenue"]
)

ax2.set_title("Top Merchants by Revenue")
ax2.tick_params(axis="x", rotation=45)

# 3. Product Demand

ax3 = plt.subplot(2, 2, 3)

top_products = products.sort_values(
    "demand_score",
    ascending=False
).head(10)

ax3.bar(
    top_products["product_id"].astype(str),
    top_products["demand_score"]
)

ax3.set_title("Top Products by Demand Score")
ax3.tick_params(axis="x", rotation=45)

# 4. Anomaly Severity

ax4 = plt.subplot(2, 2, 4)

severity_counts = anomalies["severity"].value_counts()

ax4.pie(
    severity_counts,
    labels=severity_counts.index,
    autopct="%1.1f%%"
)

ax4.set_title("Anomaly Severity Distribution")

# Final Layout

plt.suptitle(
    "Merchant Data Quality & Trend Monitoring Dashboard",
    fontsize=16
)

plt.tight_layout()

# SAVE DASHBOARD

output_path = os.path.join(
    BASE_DIR,
    "dashboards",
    "merchant_dashboard.png"
)

plt.savefig(output_path, bbox_inches="tight")

print(" Dashboard created successfully")
print(f"Saved to: {output_path}")