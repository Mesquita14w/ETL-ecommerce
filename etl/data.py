import pandas as pd
import random
from faker import Faker

fake = Faker("pt_BR")


NUM_CUSTOMERS = 1000
NUM_PRODUCTS = 200
NUM_ORDERS = 5000


customers = []

for customer_id in range(1, NUM_CUSTOMERS + 1):
    customers.append({
        "customer_id": customer_id,
        "name": fake.name(),
        "city": fake.city(),
        "state": fake.estado_sigla(),
        "signup_date": fake.date_between(start_date="-3y", end_date="today")
    })

customers_df = pd.DataFrame(customers)


categories = [
    "Eletrônicos",
    "Roupas",
    "Casa",
    "Esportes",
    "Informática"
]

products = []

for product_id in range(1, NUM_PRODUCTS + 1):
    category = random.choice(categories)

    products.append({
        "product_id": product_id,
        "product_name": fake.word().capitalize(),
        "category": category,
        "price": round(random.uniform(50, 5000), 2)
    })

products_df = pd.DataFrame(products)


orders = []

for order_id in range(1, NUM_ORDERS + 1):

    customer_id = random.randint(1, NUM_CUSTOMERS)
    product_id = random.randint(1, NUM_PRODUCTS)

    quantity = random.randint(1, 5)

    product_price = products_df.loc[
        products_df["product_id"] == product_id,
        "price"
    ].values[0]

    total_value = round(product_price * quantity, 2)

    order_date = fake.date_between(start_date="-1y", end_date="today")

    orders.append({
        "order_id": order_id,
        "customer_id": customer_id,
        "product_id": product_id,
        "quantity": quantity,
        "total_value": total_value,
        "order_date": order_date
    })

orders_df = pd.DataFrame(orders)


payment_methods = [
    "Cartão de Crédito",
    "PIX",
    "Boleto",
    "PayPal"
]

payments = []

for payment_id in range(1, NUM_ORDERS + 1):

    payments.append({
        "payment_id": payment_id,
        "order_id": payment_id,
        "payment_method": random.choice(payment_methods),
        "payment_status": random.choice(["Aprovado", "Recusado"]),
    })

payments_df = pd.DataFrame(payments)


customers_df.to_csv("data/raw/customers.csv", index=False)
products_df.to_csv("data/raw/products.csv", index=False)
orders_df.to_csv("data/raw/orders.csv", index=False)
payments_df.to_csv("data/raw/payments.csv", index=False)