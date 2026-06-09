import pandas as pd
import os

# BASE DIRECTORY (PROJECT ROOT)

BASE_DIR = os.path.dirname(os.path.dirname(__file__))

# 1. LOAD ECOMMERCE DATA

def load_ecommerce():
    path = os.path.join(BASE_DIR, "raw_data", "ecommerce", "data.csv")
    df = pd.read_csv(path, encoding="latin1")
    return df

# 2. CLEAN ECOMMERCE DATA

def clean_ecommerce(df):

    # Remove duplicates
    df = df.drop_duplicates()

    # Remove missing values
    df = df.dropna()

    # Convert date safely
    df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"], errors="coerce")
    df = df.dropna(subset=["InvoiceDate"])

    # Keep valid transactions only
    df = df[df["Quantity"] > 0]
    df = df[df["UnitPrice"] > 0]

    # Standardize merchant
    df["merchant"] = "ECOMMERCE"

    # Revenue calculation
    df["amount"] = df["Quantity"] * df["UnitPrice"]

    return df

# 3. LOAD + CLEAN INSTACART DATA

def load_instacart():

    orders_path = os.path.join(BASE_DIR, "raw_data", "instacart", "orders.csv")
    prior_path = os.path.join(BASE_DIR, "raw_data", "instacart", "order_products__prior.csv")
    train_path = os.path.join(BASE_DIR, "raw_data", "instacart", "order_products__train.csv")

    orders = pd.read_csv(orders_path)
    prior = pd.read_csv(prior_path)
    train = pd.read_csv(train_path)

    return orders, prior, train

def clean_instacart(orders, prior, train):

    # reduce memory first
    orders = orders[['order_id', 'user_id', 'order_dow', 'order_hour_of_day']]
    prior = prior[['order_id', 'product_id', 'add_to_cart_order', 'reordered']]
    train = train[['order_id', 'product_id', 'add_to_cart_order', 'reordered']]

    # combine safely
    order_products = pd.concat([prior, train], ignore_index=True)

    # remove duplicates EARLY
    order_products = order_products.drop_duplicates()

    orders = orders.drop_duplicates()

    # merge
    merged = order_products.merge(orders, on="order_id", how="inner")

    # final cleanup
    merged = merged.dropna()

    return merged

# 4. SAVE FUNCTION

def save_df(df, path):
    df.to_csv(path, index=False)

# MAIN PIPELINE

if __name__ == "__main__":

    print("🚀 Starting Data Cleaning Pipeline...")

    # ECOMMERCE PIPELINE
   
    ecommerce_df = load_ecommerce()
    ecommerce_cleaned = clean_ecommerce(ecommerce_df)

    ecommerce_output = os.path.join(BASE_DIR, "outputs", "cleaned_transactions.csv")
    save_df(ecommerce_cleaned, ecommerce_output)

    print("✅ E-commerce cleaned successfully")

    # INSTACART PIPELINE
  
    orders, prior, train = load_instacart()
    instacart_cleaned = clean_instacart(orders, prior, train)

    instacart_output = os.path.join(BASE_DIR, "processed_data", "instacart_cleaned.csv")
    save_df(instacart_cleaned, instacart_output)

    print("✅ Instacart cleaned successfully")


    print("🎉 ALL DATA CLEANING COMPLETED SUCCESSFULLY")