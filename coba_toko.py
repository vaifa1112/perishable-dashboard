# -*- coding: utf-8 -*-

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_style("whitegrid")

# Load dataset
df = pd.read_csv("perishable_goods_management.csv")

print(df.head())
print(df.info())
print(df.describe())

# Cleaning
print(df.isnull().sum())
df = df.dropna()

print(df.duplicated().sum())
df = df.drop_duplicates()

# Distribusi Waste
plt.figure(figsize=(8,5))
sns.histplot(df['waste_pct'], bins=30, kde=True)
plt.title("Distribusi Waste Percentage")
plt.show()

# Waste per Category
top_waste = df.groupby("category")["units_wasted"].sum().sort_values(ascending=False)

top_waste.plot(kind="bar", figsize=(8,5))
plt.title("Waste per Category")
plt.show()

# Discount vs Units Sold
sns.scatterplot(x=df["discount_pct"], y=df["units_sold"])
plt.title("Discount vs Units Sold")
plt.show()

# Correlation Heatmap
plt.figure(figsize=(12,8))
sns.heatmap(df.corr(numeric_only=True), cmap="coolwarm")
plt.show()

# Waste per Region
waste_region = df.groupby("region")["units_wasted"].sum()
waste_region.plot(kind="bar")
plt.title("Waste by Region")
plt.show()

# Profit per Category
profit_category = df.groupby("category")["profit"].sum()
profit_category.plot(kind="bar")
plt.title("Profit by Category")
plt.show()

# Supplier vs Waste
sns.scatterplot(x=df["supplier_score"], y=df["waste_pct"])
plt.title("Supplier Score vs Waste")
plt.show()

# KPI
total_revenue = df["revenue"].sum()
total_profit = df["profit"].sum()
total_waste = df["units_wasted"].sum()

print("Total Revenue:", total_revenue)
print("Total Profit:", total_profit)
print("Total Waste:", total_waste)

# Top Product Profit
top_profit = df.groupby("product_name")["profit"].sum().sort_values(ascending=False).head(10)

top_profit.plot(kind="barh")
plt.title("Top 10 Most Profitable Products")
plt.show()