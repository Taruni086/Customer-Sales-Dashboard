import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Customer Sales Analytics Dashboard", layout="wide")

st.title("Customer Sales Analytics Dashboard")

df = pd.read_csv("sales_data.csv")

df["OrderDate"] = pd.to_datetime(df["OrderDate"])
df["Month"] = df["OrderDate"].dt.strftime("%B")

total_revenue = df["Revenue"].sum()
total_customers = df["CustomerID"].nunique()
total_orders = df["OrderID"].nunique()
avg_order_value = total_revenue / total_orders

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Revenue", f"₹{total_revenue:,.0f}")
col2.metric("Total Customers", total_customers)
col3.metric("Total Orders", total_orders)
col4.metric("Average Order Value", f"₹{avg_order_value:,.0f}")

st.subheader("Revenue by Product Category")
category_sales = df.groupby("Category")["Revenue"].sum().reset_index()
fig1 = px.bar(category_sales, x="Category", y="Revenue", text="Revenue")
st.plotly_chart(fig1, use_container_width=True)

st.subheader("Revenue by Region")
region_sales = df.groupby("Region")["Revenue"].sum().reset_index()
fig2 = px.pie(region_sales, names="Region", values="Revenue")
st.plotly_chart(fig2, use_container_width=True)

st.subheader("Monthly Sales Trend")
monthly_sales = df.groupby("Month")["Revenue"].sum().reset_index()
fig3 = px.line(monthly_sales, x="Month", y="Revenue", markers=True)
st.plotly_chart(fig3, use_container_width=True)

st.subheader("Customer Segmentation")

customer_sales = df.groupby("CustomerID")["Revenue"].sum().reset_index()

def segment_customer(value):
    if value >= 50000:
        return "High Value Customer"
    elif value >= 20000:
        return "Medium Value Customer"
    else:
        return "Low Value Customer"

customer_sales["Segment"] = customer_sales["Revenue"].apply(segment_customer)

segment_count = customer_sales["Segment"].value_counts().reset_index()
segment_count.columns = ["Segment", "Customer Count"]

fig4 = px.bar(segment_count, x="Segment", y="Customer Count", text="Customer Count")
st.plotly_chart(fig4, use_container_width=True)

st.subheader("Top 10 Customers by Revenue")
top_customers = customer_sales.sort_values(by="Revenue", ascending=False).head(10)
st.dataframe(top_customers)

st.subheader("Raw Sales Data")
st.dataframe(df)