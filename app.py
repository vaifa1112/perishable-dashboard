import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
# Load dataset
df = pd.read_csv("perishable_goods_management.csv")
st.title("Perishable Goods Dashboard")
# ===== FILTER =====
st.sidebar.header("Filter Data")
region = st.sidebar.selectbox("Pilih Region", df["region"].unique())
category = st.sidebar.selectbox("Pilih Category", df["category"].unique())
filtered_df = df[(df["region"] == region) & (df["category"] == category)]
# ===== DATA PREVIEW =====
st.subheader("Dataset Preview")
st.write(filtered_df.head())
# ===== KPI =====
total_revenue = filtered_df["revenue"].sum()
total_profit = filtered_df["profit"].sum()
total_waste = filtered_df["units_wasted"].sum()
col1, col2, col3 = st.columns(3)
col1.metric("Total Revenue", int(total_revenue))
col2.metric("Total Profit", int(total_profit))
col3.metric("Total Waste", int(total_waste))
# ===== GRAFIK WASTE =====
st.subheader("Waste by Category")
waste = filtered_df.groupby("category")["units_wasted"].sum()
fig, ax = plt.subplots()
waste.plot(kind="bar", ax=ax)
plt.xticks(rotation=45)
st.pyplot(fig)
# ===== GRAFIK PROFIT =====
st.subheader("Profit by Category")
profit = filtered_df.groupby("category")["profit"].sum()
fig2, ax2 = plt.subplots()
profit.plot(kind="bar", ax=ax2)
st.pyplot(fig2)