import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from src.data_preprocessing import load_data, clean_data
from src.feature_engineering import create_rfm
from src.clustering import perform_clustering

st.set_page_config(page_title="Customer Segmentation", layout="wide")

st.title("📊 Customer Segmentation Dashboard")

# Load and process data
df = load_data("data/Online Retail.xlsx")
df = clean_data(df)
rfm = create_rfm(df)
rfm, model = perform_clustering(rfm)

# -----------------------------
# 🔢 KPI CARDS
# -----------------------------
st.subheader("📌 Key Metrics")

col1, col2, col3 = st.columns(3)

col1.metric("Total Customers", rfm.shape[0])
col2.metric("Avg Spending", f"{rfm['Monetary'].mean():.2f}")
col3.metric("Avg Frequency", f"{rfm['Frequency'].mean():.2f}")

# -----------------------------
# 📊 CLUSTER DISTRIBUTION
# -----------------------------
st.subheader("📊 Customer Segments Distribution")

fig1, ax1 = plt.subplots()
rfm['Cluster'].value_counts().plot(kind='bar', ax=ax1)
ax1.set_title("Customers per Cluster")
st.pyplot(fig1)

# -----------------------------
# 📈 SCATTER PLOT
# -----------------------------
st.subheader("📈 Segmentation (Frequency vs Monetary)")

fig2, ax2 = plt.subplots()

sns.scatterplot(
    data=rfm,
    x='Frequency',
    y='Monetary',
    hue='Cluster',
    palette='Set2',
    ax=ax2
)

st.pyplot(fig2)

# -----------------------------
# 📋 CLUSTER INSIGHTS
# -----------------------------
st.subheader("💡 Cluster Insights")

cluster_summary = rfm.groupby('Cluster').mean().round(2)
st.dataframe(cluster_summary)

# -----------------------------
# 🧠 BUSINESS INTERPRETATION
# -----------------------------
st.subheader("🧠 Business Interpretation")

for cluster in cluster_summary.index:
    rec = cluster_summary.loc[cluster, 'Recency']
    freq = cluster_summary.loc[cluster, 'Frequency']
    mon = cluster_summary.loc[cluster, 'Monetary']

    if mon > rfm['Monetary'].mean():
        label = "💰 High Value Customers"
    elif freq > rfm['Frequency'].mean():
        label = "🔁 Loyal Customers"
    elif rec > rfm['Recency'].mean():
        label = "⚠️ At Risk Customers"
    else:
        label = "😴 Low Engagement"

    st.write(f"**Cluster {cluster} → {label}**")