from faker import Faker
from sqlalchemy import create_engine, text
import pandas as pd
import random

fake = Faker()


USERNAME = "postgres"
PASSWORD = "Mahek123"
HOST = "localhost"
PORT = "5433"
DATABASE = "retail"

engine = create_engine(
    f"postgresql+psycopg2://{USERNAME}:{PASSWORD}@{HOST}:{PORT}/{DATABASE}"
)


cities = [
    "Chennai",
    "Mumbai",
    "Delhi",
    "Bangalore",
    "Hyderabad",
    "Pune",
    "Kolkata",
    "Ahmedabad"
]

customers = []

for i in range(500):

    customers.append({
        "customer_name": fake.name(),
        "city": random.choice(cities),
        "age": random.randint(18, 60),
        "gender": random.choice(["Male", "Female"]),
        "signup_date" : fake.date_between(
           start_date='-3y',
           end_date='today'
        )
    })

customers_df = pd.DataFrame(customers)

customers_df.to_sql(
    "customers",
    engine,
    if_exists="append",
    index=False,
    method="multi"
)

print("Customers Inserted")


categories = [
    "Electronics",
    "Fashion",
    "Groceries",
    "Beauty",
    "Sports",
    "Home Appliances"
]

products = []

for i in range(100):

    products.append({
        "product_name": fake.word().capitalize(),
        "category": random.choice(categories),
        "price": round(random.uniform(100, 5000), 2)
    })

products_df = pd.DataFrame(products)

products_df.to_sql(
    "products",
    engine,
    if_exists="append",
    index=False,
    method="multi"
)

print("Products Inserted")


payment_modes = [
    "UPI",
    "Card",
    "Cash",
    "Net Banking"
]

orders = []

for i in range(1,5001):

    orders.append({
        "customer_id": random.randint(1, 500),
        "product_id": random.randint(1, 100),
        "quantity": random.randint(1, 5),
        "order_date": fake.date_between(
            start_date='-1y',
            end_date='today'
        ),
        "payment_mode": random.choice(payment_modes),
        "delivery_city": random.choice(cities)
    })

orders_df = pd.DataFrame(orders)

orders_df.to_sql(
    "orders",
    engine,
    if_exists="append",
    index=False,
    method="multi"
)
print("Orders Inserted")
