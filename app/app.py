import streamlit as st
import pandas as pd

df = pd.read_csv(
    r"C:\Users\Admin\Desktop\supply-chain-analytics\app\cleaned_supply_chain.csv"
)

st.set_page_config(
    page_title="Supply Chain Dashboard",
    layout="wide"
)

st.title("📦 Smart Supply Chain Analytics Dashboard")

# KPIs

total_sales = df["Sales"].sum()

total_orders = df["Order Id"].nunique()

total_products = df["Product Name"].nunique()

col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Sales",
    f"${total_sales:,.0f}"
)

col2.metric(
    "Total Orders",
    total_orders
)

col3.metric(
    "Products",
    total_products
)

st.divider()

# Sidebar Filter

st.sidebar.header("Filters")

category = st.sidebar.selectbox(
    "Select Category",
    df["Category Name"].unique()
)

filtered_df = df[
    df["Category Name"] == category
]

st.subheader("Filtered Dataset")

st.dataframe(filtered_df.head())

# Top Categories Chart

st.subheader("Top Categories by Sales")

category_sales = df.groupby(
    "Category Name"
)["Sales"].sum().sort_values(ascending=False).head(10)

st.bar_chart(category_sales)

# Shipping Analysis

st.subheader("Shipping Mode Analysis")

shipping = df.groupby(
    "Shipping Mode"
)["Sales"].sum()

st.bar_chart(shipping)

# Top Products

st.subheader("Top Products")

top_products = df.groupby(
    "Product Name"
)["Sales"].sum().sort_values(ascending=False).head(10)

st.bar_chart(top_products)