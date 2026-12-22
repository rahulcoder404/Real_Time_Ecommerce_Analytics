import streamlit as st
import requests
import pandas as pd
import plotly.express as px
from datetime import datetime

# Page Configuration
st.set_page_config(
    page_title="Real-Time E-Commerce Analytics",
    page_icon="🛒",
    layout="wide"
)


# Custom Dashboard Styling
st.markdown("""
<style>

    [data-testid="stAppViewContainer"] {
        background-color: #f5f7fb;
    }

    .main {
        background-color: #f5f7fb;
    }
    [data-testid="stMain"] {
        background-color: #f5f7fb;
        color: #1e293b !important;
    }

    [data-testid="stAlert"] {
        background-color: #e0f2fe !important;
        color: #1e293b !important;
    }

    [data-testid="stAlert"] p {
        color: #1e293b !important;
    }

    [data-testid="stButton"] button {
        color: #ffffff !important;
        background-color: #2563eb !important;
        border-radius: 8px;
    }

    h1 {
        color: #1e293b;
        font-weight: 800;
    }

    h2, h3 {
        color: #334155;
        font-weight: 700;
    }

    [data-testid="stMetric"] {
        background-color: white;
        padding: 20px;
        border-radius: 12px;
        border: 1px solid #e2e8f0;
        box-shadow: 0 2px 8px rgba(0,0,0,0.05);
    }

    [data-testid="stMetricLabel"] {
        color: #475569 !important;
    }

    [data-testid="stMetricValue"] {
        color: #1e293b !important;
        font-weight: 800;
    }

    [data-testid="stSidebar"] {
        background-color: #172554;
    }

    [data-testid="stSidebar"] * {
        color: white;
    }

    div[data-testid="stDataFrame"] {
        border-radius: 10px;
    }
        /* Main Dashboard Text */
    [data-testid="stMain"] [data-testid="stWidgetLabel"] p {
        color: #1e293b !important;
        font-weight: 600 !important;
    }

    /* Info Messages */
    [data-testid="stAlert"] p {
        color: #1e293b !important;
        font-weight: 600 !important;
    }

    /* Sidebar Information */
    [data-testid="stSidebar"] [data-testid="stAlert"] p {
        color: white !important;
    }

    /* Input Labels */
    [data-testid="stMain"] label {
        color: #1e293b !important;
    }

    /* Select Box Text */
    [data-testid="stMain"] [data-baseweb="select"] {
        color: #1e293b !important;
    }

    /* Download Button Styling */
    [data-testid="stDownloadButton"] button {
        background-color: #2563eb !important;
        color: white !important;
        border: none !important;
        border-radius: 8px !important;
        font-weight: 700 !important;
    }

    [data-testid="stDownloadButton"] button p {
        color: white !important;
    }

    /* Save Order Button Text Fix */
    [data-testid="stFormSubmitButton"] button {
        background-color: #16a34a !important;
        color: white !important;
        border: none !important;
        border-radius: 8px !important;
        font-weight: 700 !important;
    }

    [data-testid="stFormSubmitButton"] button p,
    [data-testid="stFormSubmitButton"] button span {
        color: white !important;
    }
</style>
""", unsafe_allow_html=True)



# API URL
API_URL = "http://127.0.0.1:8000"



# Sidebar
st.sidebar.title("🛒 E-Commerce Analytics")

st.sidebar.markdown("---")

st.sidebar.subheader("Dashboard Controls")

if st.sidebar.button("🔄 Refresh Dashboard"):
    st.rerun()

st.sidebar.markdown("---")

st.sidebar.info(
    "Live Analytics Dashboard\n\n"
    "Powered by FastAPI & PostgreSQL"
)


# Dashboard Title
st.title("🛒 Real-Time E-Commerce Analytics Dashboard")

st.markdown("---")


# New Order Form
st.header("➕ Add New Order")

with st.form("new_order_form"):

    col1, col2 = st.columns(2)

    with col1:
        order_id = st.text_input("Order ID")
        customer_name = st.text_input("Customer Name")
        product_id = st.number_input(
            "Product ID",
            min_value=1,
            step=1
        )
        product_name = st.text_input("Product Name")

    with col2:
        quantity = st.number_input(
            "Quantity",
            min_value=1,
            step=1
        )

        unit_price = st.number_input(
            "Unit Price (₹)",
            min_value=0.01,
            step=100.0
        )

        order_status = st.selectbox(
            "Order Status",
            ["Pending", "Processing", "Completed", "Cancelled"]
        )

    total_amount = quantity * unit_price

    st.write(f"**Total Amount: ₹{total_amount:,.2f}**")

    submit_order = st.form_submit_button("Save Order")

    if submit_order:

        if not order_id or not customer_name or not product_name:
            st.warning("Please fill all fields.")

        else:

            order_data = {
                "order_id": order_id,
                "customer_name": customer_name,
                "product_id": int(product_id),
                "product_name": product_name,
                "quantity": int(quantity),
                "unit_price": unit_price,
                "total_amount": total_amount,
                "order_status": order_status,
                "order_time": datetime.now().isoformat()
            }

            try:
                response = requests.post(
                    f"{API_URL}/orders",
                    json=order_data,
                    timeout=10
                )

                if response.status_code == 200:
                    st.success("Order saved successfully!")
                    st.json(response.json())

                elif response.status_code == 409:
                    st.error("This Order ID already exists!")

                else:
                    st.error(f"Error: {response.text}")

            except requests.RequestException as e:
                st.error(f"Unable to connect to API: {e}")

st.markdown("---")


# Sales Summary
try:
    response = requests.get(
        f"{API_URL}/analytics/summary",
        timeout=10
    )

    response.raise_for_status()
    summary = response.json()

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Orders", summary["total_orders"])

    col2.metric(
        "Total Revenue",
        f"₹{summary['total_revenue']:,.2f}"
    )

    col3.metric(
        "Average Order Value",
        f"₹{summary['average_order_value']:,.2f}"
    )

except requests.RequestException as e:
    st.error(f"Unable to connect to API: {e}")

st.markdown("---")

# Product Analysis
st.subheader("📦 Product Analysis")

try:
    response = requests.get(
        f"{API_URL}/analytics/products",
        timeout=10
    )

    response.raise_for_status()

    products = response.json()["products"]

    df = pd.DataFrame(products)

    # Product Revenue Chart
    fig = px.bar(
        df,
        x="product_name",
        y="total_revenue",
        title="Product Wise Revenue",
        text="total_revenue",
        labels={
            "product_name": "Product",
            "total_revenue": "Revenue (₹)"
        }
    )

    st.plotly_chart(fig, width="stretch")

    # Product Data Table
    st.dataframe(df, width="stretch")

except requests.RequestException as e:
    st.error(f"Unable to fetch product data: {e}")

st.markdown("---")



# Order Status Analysis
st.markdown("---")
st.subheader("📊 Order Status Analysis")

try:
    response = requests.get(
        f"{API_URL}/analytics/status",
        timeout=10
    )

    response.raise_for_status()

    status_data = response.json()["order_status_summary"]

    status_df = pd.DataFrame(status_data)

    # Order Status Doughnut Chart
    fig = px.pie(
        status_df,
        names="order_status",
        values="total_orders",
        title="Orders by Status",
        hole=0.4
    )

    st.plotly_chart(fig, width="stretch")

    # Status Data Table
    st.dataframe(status_df, width="stretch")

except requests.RequestException as e:
    st.error(f"Unable to fetch order status: {e}")


# Daily Revenue Analysis
st.markdown("---")
st.subheader("📈 Daily Revenue Analysis")

try:
    response = requests.get(
        f"{API_URL}/analytics/daily-revenue",
        timeout=10
    )

    response.raise_for_status()

    revenue_data = response.json()["daily_revenue"]

    revenue_df = pd.DataFrame(revenue_data)

    revenue_df["order_date"] = pd.to_datetime(
        revenue_df["order_date"]
    )

    # Daily Revenue Line Chart
    fig = px.line(
        revenue_df,
        x="order_date",
        y="daily_revenue",
        markers=True,
        title="Daily Revenue Trend",
        labels={
            "order_date": "Date",
            "daily_revenue": "Revenue (₹)"
        }
    )

    st.plotly_chart(fig, width="stretch")

    # Daily Revenue Table
    st.dataframe(revenue_df, width="stretch")

except requests.RequestException as e:
    st.error(f"Unable to fetch daily revenue: {e}")


# Top Products Analysis
st.markdown("---")
st.subheader("🏆 Top-Selling Products")

try:
    response = requests.get(
        f"{API_URL}/analytics/top-products",
        timeout=10
    )

    response.raise_for_status()

    top_products = response.json()["top_products"]

    top_df = pd.DataFrame(top_products)

    # Top Products Bar Chart
    fig = px.bar(
        top_df,
        x="product_name",
        y="total_quantity_sold",
        title="Best-Selling Products by Quantity",
        text="total_quantity_sold",
        labels={
            "product_name": "Product",
            "total_quantity_sold": "Quantity Sold"
        }
    )

    st.plotly_chart(fig, width="stretch")

    # Top Products Table
    st.dataframe(top_df, width="stretch")

except requests.RequestException as e:
    st.error(f"Unable to fetch top products: {e}")



# Customer Analytics
st.markdown("---")
st.subheader("👥 Customer Analytics")

try:
    response = requests.get(
        f"{API_URL}/analytics/customers",
        timeout=10
    )

    response.raise_for_status()

    customers = response.json()["customers"]

    customer_df = pd.DataFrame(customers)

    # Customer Spending Chart
    fig = px.bar(
        customer_df,
        x="customer_name",
        y="total_spent",
        title="Customer Wise Total Spending",
        text="total_spent",
        labels={
            "customer_name": "Customer",
            "total_spent": "Total Spending (₹)"
        }
    )

    st.plotly_chart(fig, width="stretch")

    # Customer Data Table
    st.dataframe(customer_df, width="stretch")

except requests.RequestException as e:
    st.error(f"Unable to fetch customer data: {e}")


# All Orders Table
st.markdown("---")
st.subheader("📋 All Orders")

try:
    response = requests.get(
        f"{API_URL}/orders",
        timeout=10
    )

    response.raise_for_status()

    orders = response.json()["orders"]

    orders_df = pd.DataFrame(orders)

    if not orders_df.empty:

        orders_df["order_time"] = pd.to_datetime(
            orders_df["order_time"],
            format="mixed",
            errors="coerce"
    )

        min_date = orders_df["order_time"].min().date()
        max_date = orders_df["order_time"].max().date()

        st.sidebar.subheader("📅 Order Date Filter")

        selected_dates = st.sidebar.date_input(
            "Select Date Range",
            value=(min_date, max_date),
            min_value=min_date,
            max_value=max_date
        )

        if len(selected_dates) == 2:

            start_date, end_date = selected_dates

            filtered_df = orders_df[
                (orders_df["order_time"].dt.date >= start_date) &
                (orders_df["order_time"].dt.date <= end_date)
            ]

            st.dataframe(
    filtered_df,
    width="stretch",
    hide_index=True,
    column_config={
        "order_id": "Order ID",
        "customer_name": "Customer Name",
        "product_id": "Product ID",
        "product_name": "Product",
        "quantity": "Quantity",
        "unit_price": st.column_config.NumberColumn(
            "Unit Price (₹)",
            format="₹%.2f"
        ),
        "total_amount": st.column_config.NumberColumn(
            "Total Amount (₹)",
            format="₹%.2f"
        ),
        "order_status": "Order Status",
        "order_time": st.column_config.DatetimeColumn(
            "Order Time",
            format="DD MMM YYYY, hh:mm A"
        )
    }
)
            # Download Orders CSV
            csv_data = filtered_df.to_csv(
                index=False
            ).encode("utf-8-sig")

            st.download_button(
                label="📥 Download Orders CSV",
                data=csv_data,
                file_name="ecommerce_orders.csv",
                mime="text/csv"
            )

        else:
            st.info("Please select both start and end dates.")

    else:
        st.info("No orders available.")


except requests.RequestException as e:
    st.error(f"Unable to fetch orders: {e}")


# Order Status Update Section
st.markdown("---")
st.subheader("🔄 Update Order Status")

try:
    response = requests.get(
        f"{API_URL}/orders",
        timeout=10
    )

    response.raise_for_status()

    orders = response.json()["orders"]

    if orders:

        order_options = {
            order["order_id"]: order
            for order in orders
        }

        selected_order_id = st.selectbox(
            "Select Order ID",
            list(order_options.keys())
        )

        selected_order = order_options[selected_order_id]

        st.markdown(
        f"""
        <div style="
            background-color: #dbeafe;
            color: #1e3a8a;
            padding: 15px;
            border-radius: 8px;
            border-left: 5px solid #2563eb;
            font-weight: bold;
            font-size: 17px;
        ">
            Current Status: {selected_order['order_status']}
        </div>
        """,
        unsafe_allow_html=True
    )
        new_status = st.selectbox(
            "Select New Status",
            ["Pending", "Processing", "Completed", "Cancelled"]
        )

        if st.button("Update Order Status"):

            update_response = requests.patch(
                f"{API_URL}/orders/{selected_order_id}/status",
                json={"order_status": new_status},
                timeout=10
            )

            if update_response.status_code == 200:
                st.success("Order status updated successfully!")
                st.rerun()
            else:
                st.error(update_response.text)

    else:
        st.info("No orders available.")

except requests.RequestException as e:
    st.error(f"Unable to update order status: {e}")


st.caption("Powered by FastAPI | PostgreSQL | Streamlit")

