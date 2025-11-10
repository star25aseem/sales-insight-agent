# app.py
import streamlit as st
from cache_utils import load_cached_orders, cache_orders
from analytics import total_revenue, average_order_value, best_selling_items
from main import fetch_orders

st.set_page_config(page_title="Sales Insight Dashboard", layout="wide")

st.title("📊 Sales Insight Agent")

# Sidebar for data control
st.sidebar.header("Data Controls")
use_cache = st.sidebar.checkbox("Use cached data if available", value=True)
refresh = st.sidebar.button("🔄 Refresh Data from API")

if use_cache:
    orders = load_cached_orders()
else:
    orders = []

if refresh or not orders:
    st.info("Fetching latest data from API...")
    orders = fetch_orders()
    cache_orders(orders)
    st.success("✅ Data updated successfully!")

if not orders:
    st.warning("No orders found.")
    st.stop()

st.success(f"Loaded {len(orders)} orders.")

# Show key metrics
col1, col2, col3 = st.columns(3)
col1.metric("💰 Total Revenue", f"${total_revenue(orders):.2f}")
col2.metric("📦 Average Order Value", f"${average_order_value(orders):.2f}")
col3.metric("🏆 Top Items", len(best_selling_items(orders)))

# Top items table
st.subheader("Top Selling Items")
top_items = best_selling_items(orders, top_n=10)
st.table(top_items)

