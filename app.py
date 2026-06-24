import streamlit as st
import pandas as pd
import sqlite3
import matplotlib.pyplot as plt
import seaborn as sns

# ==========================================
# 1. PAGE AND CONFIGURATION SETUP
# ==========================================
st.set_page_config(page_title="Zomato Analytics Dashboard", page_icon="🍔", layout="wide")

st.title("🍔 Zomato & Swiggy Data Analytics Dashboard")
st.markdown("### BCA 2nd Year Project — Database & Visual Analytics Integration")
st.markdown("---")

# ==========================================
# 2. DATABASE DATA EXTRACTION
# ==========================================
conn = sqlite3.connect('zomato_data.db')
df = pd.read_sql_query("SELECT * FROM ZomatoData", conn)
conn.close()

# ==========================================
# 3. DYNAMIC SIDEBAR FILTERS
# ==========================================
st.sidebar.header("🔍 Filter Options")
selected_location = st.sidebar.selectbox("Select Restaurant Location:", ["All Outlets"] + list(df['location'].unique()))

# Filtering data based on user selection
if selected_location != "All Outlets":
    filtered_df = df[df['location'] == selected_location]
else:
    filtered_df = df

# ==========================================
# 4. EXECUTIVE KPI METRICS
# ==========================================
col1, col2, col3 = st.columns(3)
with col1:
    st.metric(label="Total Restaurants", value=len(filtered_df))
with col2:
    st.metric(label="Average Rating", value=f"⭐ {round(filtered_df['rating'].mean(), 2)}")
with col3:
    st.metric(label="Avg Cost for Two", value=f"₹{round(filtered_df['approx_cost_two'].mean(), 2)}")

st.markdown("---")

# ==========================================
# 5. DATA VISUALIZATION SECTION
# ==========================================
col_left, col_right = st.columns(2)

with col_left:
    st.subheader("📍 Location-wise Restaurant Density")
    fig1, ax1 = plt.subplots(figsize=(6, 4))
    sns.countplot(data=df, y='location', order=df['location'].value_counts().index, palette='viridis', ax=ax1)
    ax1.set_xlabel("Number of Outlets")
    ax1.set_ylabel("Location")
    plt.tight_layout()
    st.pyplot(fig1)

with col_right:
    st.subheader("💰 Cost for Two vs Rating Patterns")
    fig2, ax2 = plt.subplots(figsize=(6, 4))
    sns.scatterplot(data=filtered_df, x='approx_cost_two', y='rating', hue='online_order', palette='Set1', s=100, ax=ax2)
    ax2.set_xlabel("Approx Cost for Two (₹)")
    ax2.set_ylabel("Rating (Out of 5)")
    plt.tight_layout()
    st.pyplot(fig2)

# ==========================================
# 6. RAW DATABASE VIEWER
# ==========================================
st.markdown("---")
if st.checkbox("Show Live Database Records"):
    st.subheader("Tabular Database View (SQL Backend)")
    st.dataframe(filtered_df)