import streamlit as st

st.title("Sales Dashboard")

# Create 3 columns
col1, col2, col3 = st.columns(3)

# Column 1 → Sales
with col1:
    st.subheader("Total Sales")
    sales = 50000
    st.metric(label="Sales", value=f"₹{sales}", delta="+10%")

# Column 2 → Customers
with col2:
    st.subheader("Customers")
    customers = 1200
    st.metric(label="Users", value=customers, delta="+5%")

# Column 3 → Profit
with col3:
    st.subheader("Profit")
    profit = 15000
    st.metric(label="Profit", value=f"₹{profit}", delta="+8%")
