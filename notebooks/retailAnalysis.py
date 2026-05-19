from sqlalchemy import create_engine
import pandas as pd
import numpy as np


engine = create_engine(
    "postgresql+psycopg2://postgres:Mahek123@localhost:5433/retail"
)

customers_df = pd.read_sql("SELECT * FROM customers", engine)
products_df = pd.read_sql("SELECT * FROM products", engine)
orders_df = pd.read_sql("SELECT * FROM orders", engine)


merged_df = orders_df.merge(
    customers_df,
    on="customer_id"
)

merged_df = merged_df.merge(
    products_df,
    on="product_id"
)


merged_df["Revenue"] = (
    merged_df["quantity"] *
    merged_df["price"]
)

print("Mean Revenue:")
print(np.mean(merged_df["Revenue"]))

print("Revenue Std Dev:")
print(np.std(merged_df["Revenue"]))

print("Average Quantity:")
print(np.mean(merged_df["quantity"]))

print(merged_df.describe())