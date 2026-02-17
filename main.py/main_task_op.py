import pandas as pd
import sqlite3

# -----------------------
# EXTRACT
# -----------------------
print("Loading raw data...")
df = pd.read_csv("raw/global_superstore_2016.csv")

print("Initial shape:", df.shape)

# -----------------------
# TRANSFORM
# -----------------------

# Remove duplicates
df = df.drop_duplicates()

# Standardize column names
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

# Convert datatypes
df['order_date'] = pd.to_datetime(df['order_date'])
df['sales'] = df['sales'].astype(float)
df['profit'] = df['profit'].astype(float)

# Create derived column
df['profit_margin'] = df['profit'] / df['sales']

print("After cleaning:", df.shape)

# -----------------------
# SPLIT TABLES
# -----------------------

customers = df[['customer_id', 'customer_name', 'segment']].drop_duplicates()
orders = df[['order_id', 'order_date', 'customer_id', 'sales', 'profit']]
products = df[['product_id', 'product_name', 'category']].drop_duplicates()

# -----------------------
# LOAD
# -----------------------

conn = sqlite3.connect("database.sqlite")

customers.to_sql("customers", conn, if_exists="replace", index=False)
orders.to_sql("orders", conn, if_exists="replace", index=False)
products.to_sql("products", conn, if_exists="replace", index=False)

conn.close()

# Save processed file
df.to_csv("processed/processed_data.csv", index=False)

print("ETL Process Completed Successfully!")
# Reconnect to database
conn = sqlite3.connect("database.sqlite")

# Total Sales
total_sales = pd.read_sql("SELECT SUM(sales) as total_sales FROM orders", conn)

# Total Profit
total_profit = pd.read_sql("SELECT SUM(profit) as total_profit FROM orders", conn)

conn.close()

# Combine into one dataframe
summary = pd.concat([total_sales, total_profit], axis=1)

# Save inside output folder
summary.to_csv("output/business_summary.csv", index=False)

print("Business summary saved in output folder!")
