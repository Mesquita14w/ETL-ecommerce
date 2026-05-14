import pandas as pd

def transform_data(customers, products, orders, payments):


    customers = customers.drop_duplicates()
    products = products.drop_duplicates()
    orders = orders.drop_duplicates()
    payments = payments.drop_duplicates()

    customers["signup_date"] = pd.to_datetime(
        customers["signup_date"]
    )

    orders["order_date"] = pd.to_datetime(
        orders["order_date"]
    )

    d_date = pd.DataFrame({
        "date_id": orders["order_date"].dt.date.unique()
    })

    d_date["date_id"] = pd.to_datetime(
        d_date["date_id"]
    )

    d_date["year"] = d_date["date_id"].dt.year
    d_date["month"] = d_date["date_id"].dt.month
    d_date["day"] = d_date["date_id"].dt.day
    d_date["weekday"] = d_date["date_id"].dt.day_name()

    f_sales = orders.merge(
        payments,
        on="order_id",
        how="left"
    )

    f_sales = f_sales[[
        "order_id",
        "customer_id",
        "product_id",
        "payment_id",
        "order_date",
        "quantity",
        "total_value"
    ]]

    d_payments = payments[[
        "payment_id",
        "payment_method",
        "payment_status"
    ]]

    return (
        customers,
        products,
        d_payments,
        d_date,
        f_sales
    )