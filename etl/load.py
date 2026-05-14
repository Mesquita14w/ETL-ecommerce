from sqlalchemy import create_engine
from extract import extract_data
from transform import transform_data

engine = create_engine(
    "postgresql+psycopg2://USUARIO:SENHA@localhost:5432/etl_ecommerce_project"
)

customers, products, orders, payments = extract_data()

(
    d_customers,
    d_products,
    d_payments,
    d_date,
    f_sales
) = transform_data(
    customers,
    products,
    orders,
    payments
)

d_customers.to_sql(
    "d_customers",
    engine,
    if_exists="append",
    index=False
)

d_products.to_sql(
    "d_products",
    engine,
    if_exists="append",
    index=False
)

d_payments.to_sql(
    "d_payments",
    engine,
    if_exists="append",
    index=False
)

d_date.to_sql(
    "d_date",
    engine,
    if_exists="append",
    index=False
)

f_sales.to_sql(
    "f_sales",
    engine,
    if_exists="append",
    index=False
)