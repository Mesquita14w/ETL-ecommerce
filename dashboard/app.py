import streamlit as st
import pandas as pd
import plotly.express as px
from sqlalchemy import create_engine


st.set_page_config(
    page_title="ETL E-Commerce",
    layout="wide"
)

engine = create_engine(
    "postgresql+psycopg2://USUARIO:SENHA@localhost:5432/etl_ecommerce_project"
)


query_sales = """
SELECT * FROM f_sales
"""

query_products = """
SELECT * FROM d_products
"""

query_customers = """
SELECT * FROM d_customers
"""

sales = pd.read_sql(query_sales, engine)
products = pd.read_sql(query_products, engine)
customers = pd.read_sql(query_customers, engine)

df = sales.merge(products, on="product_id")
df = df.merge(customers, on="customer_id")

faturamento_total = df["total_value"].sum()
ticket_medio = df["total_value"].mean()
total_pedidos = df["order_id"].nunique()
clientes_unicos = df["customer_id"].nunique()

st.title("📊 E-commerce Analytics Dashboard")
st.markdown("---")


col1, col2, col3, col4 = st.columns(4)

col1.metric("Faturamento Total", f"R$ {faturamento_total:,.2f}")
col2.metric("Ticket Médio", f"R$ {ticket_medio:,.2f}")
col3.metric("Pedidos", total_pedidos)
col4.metric("Clientes Únicos", clientes_unicos)

st.markdown("---")


category_sales = (df.groupby("category")["total_value"].sum().reset_index())

fig_category = px.bar(category_sales, x="category", y="total_value", title="Faturamento por Categoria")

st.plotly_chart(fig_category, use_container_width=True)


df["order_date"] = pd.to_datetime(df["order_date"])

monthly_sales = (df.groupby(df["order_date"].dt.to_period("M"))["total_value"].sum().reset_index())

monthly_sales["order_date"] = (monthly_sales["order_date"].astype(str))

fig_monthly = px.line(monthly_sales, x="order_date", y="total_value", title="Faturamento Mensal")

st.plotly_chart(fig_monthly, use_container_width=True)


top_products = (df.groupby("product_name")["quantity"].sum().sort_values(ascending=False).head(10).reset_index())

fig_products = px.bar(top_products, x="product_name", y="quantity", title="Top 10 Produtos Mais Vendidos")

st.plotly_chart(fig_products, use_container_width=True)


top_customers = (df.groupby("name")["total_value"].sum().sort_values(ascending=False).head(10).reset_index())

fig_customers = px.bar(top_customers, x="name", y="total_value", title="Clientes que Mais Gastam")

st.plotly_chart(fig_customers, use_container_width=True)