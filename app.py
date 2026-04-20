import streamlit as st
import pandas as pd
import plotly.express as px

df = pd.read_excel("Ecommerce_Dashboard_Data.xlsx")

st.title("E-Commerce Dashboard")

# KPIs
st.metric("Total Sales", int(df["Sales"].sum()))
st.metric("Total Profit", int(df["Profit"].sum()))

# Sales by category
fig1 = px.bar(df, x="Category", y="Sales", title="Sales by Category")
st.plotly_chart(fig1)

# Sales over time
fig2 = px.line(df, x="Date", y="Sales", title="Sales Over Time")
st.plotly_chart(fig2)