from fastapi import FastAPI, HTTPException
from datetime import datetime
from api.database import get_connection
import pg8000
from pydantic import BaseModel, Field, model_validator
from typing import Literal

app = FastAPI(
    title="Real-Time E-Commerce API",
    description="Live Order Management System",
    version="2.0.0"
)


class Order(BaseModel):
    order_id: str
    customer_name: str
    product_id: int

    product_name: str

    quantity: int = Field(gt=0)

    unit_price: float = Field(gt=0)

    total_amount: float = Field(gt=0)

    order_status: Literal[
        "Pending",
        "Processing",
        "Completed",
        "Cancelled"
    ]

    order_time: datetime

    @model_validator(mode="after")
    def validate_total_amount(self):

        expected_total = self.quantity * self.unit_price

        if abs(self.total_amount - expected_total) > 0.01:
            raise ValueError(
                "Total amount must equal quantity × unit price"
            )

        return self

# Home API
@app.get("/")
def home():
    return {
        "message": "Real-Time E-Commerce API is running!",
        "database": "PostgreSQL Connected"
    }


# Receive New Orders
@app.post("/orders")
def receive_order(order: Order):

    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute(
            """
            INSERT INTO orders (
                order_id,
                customer_name,
                product_id,
                product_name,
                quantity,
                unit_price,
                total_amount,
                order_status,
                order_time
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
            """,
            (
                order.order_id,
                order.customer_name,
                order.product_id,
                order.product_name,
                order.quantity,
                order.unit_price,
                order.total_amount,
                order.order_status,
                order.order_time
            )
        )

        conn.commit()

        return {
            "message": "Order saved successfully in PostgreSQL!",
            "order": order.model_dump(mode="json")
        }

    except pg8000.dbapi.IntegrityError:
        conn.rollback()

        raise HTTPException(
            status_code=409,
            detail="This order_id already exists!"
        )

    finally:
        cursor.close()
        conn.close()


# Get All Orders
@app.get("/orders")
def get_orders():

    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute(
            """
            SELECT
                order_id,
                customer_name,
                product_id,
                product_name,
                quantity,
                unit_price,
                total_amount,
                order_status,
                order_time
            FROM orders
            ORDER BY order_time DESC
            """
        )

        rows = cursor.fetchall()

        columns = [
            description[0]
            for description in cursor.description
        ]

        orders = [
            dict(zip(columns, row))
            for row in rows
        ]

        return {
            "total_orders": len(orders),
            "orders": orders
        }

    finally:
        cursor.close()
        conn.close()

# Sales Summary Analytics API
@app.get("/analytics/summary")
def sales_summary():

    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            SELECT
                COUNT(*) AS total_orders,
                COALESCE(SUM(total_amount), 0) AS total_revenue,
                COALESCE(AVG(total_amount), 0) AS average_order_value
            FROM orders
        """)

        result = cursor.fetchone()

        return {
            "total_orders": result[0],
            "total_revenue": float(result[1]),
            "average_order_value": float(result[2])
        }

    finally:
        cursor.close()
        conn.close()


# Product Sales Analytics API
@app.get("/analytics/products")
def product_analytics():

    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            SELECT
                product_name,
                SUM(quantity) AS total_quantity_sold,
                SUM(total_amount) AS total_revenue,
                COUNT(*) AS total_orders
            FROM orders
            GROUP BY product_name
            ORDER BY total_revenue DESC
        """)

        rows = cursor.fetchall()

        products = [
            {
                "product_name": row[0],
                "total_quantity_sold": row[1],
                "total_revenue": float(row[2]),
                "total_orders": row[3]
            }
            for row in rows
        ]

        return {
            "products": products
        }

    finally:
        cursor.close()
        conn.close()

# Order Status Analytics API
@app.get("/analytics/status")
def order_status_analytics():

    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            SELECT
                order_status,
                COUNT(*) AS total_orders,
                SUM(total_amount) AS total_revenue
            FROM orders
            GROUP BY order_status
            ORDER BY total_orders DESC
        """)

        rows = cursor.fetchall()

        status_data = [
            {
                "order_status": row[0],
                "total_orders": row[1],
                "total_revenue": float(row[2])
            }
            for row in rows
        ]

        return {
            "order_status_summary": status_data
        }

    finally:
        cursor.close()
        conn.close()

# Customer Analytics API
@app.get("/analytics/customers")
def customer_analytics():

    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            SELECT
                customer_name,
                COUNT(*) AS total_orders,
                SUM(total_amount) AS total_spent,
                AVG(total_amount) AS average_order_value
            FROM orders
            GROUP BY customer_name
            ORDER BY total_spent DESC
        """)

        rows = cursor.fetchall()

        customers = [
            {
                "customer_name": row[0],
                "total_orders": row[1],
                "total_spent": float(row[2]),
                "average_order_value": float(row[3])
            }
            for row in rows
        ]

        return {
            "customers": customers
        }

    finally:
        cursor.close()
        conn.close()


# Daily Revenue Analytics API
@app.get("/analytics/daily-revenue")
def daily_revenue_analytics():

    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            SELECT
                DATE(order_time) AS order_date,
                COUNT(*) AS total_orders,
                SUM(total_amount) AS daily_revenue
            FROM orders
            GROUP BY DATE(order_time)
            ORDER BY order_date DESC
        """)

        rows = cursor.fetchall()

        daily_data = [
            {
                "order_date": str(row[0]),
                "total_orders": row[1],
                "daily_revenue": float(row[2])
            }
            for row in rows
        ]

        return {
            "daily_revenue": daily_data
        }

    finally:
        cursor.close()
        conn.close()


# Top Products Analytics API
@app.get("/analytics/top-products")
def top_products_analytics():

    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            SELECT
                product_name,
                SUM(quantity) AS total_quantity_sold,
                SUM(total_amount) AS total_revenue
            FROM orders
            GROUP BY product_name
            ORDER BY total_quantity_sold DESC
            LIMIT 5
        """)

        rows = cursor.fetchall()

        products = [
            {
                "product_name": row[0],
                "total_quantity_sold": row[1],
                "total_revenue": float(row[2])
            }
            for row in rows
        ]

        return {
            "top_products": products
        }

    finally:
        cursor.close()
        conn.close()

# Order Status Update Model
class OrderStatusUpdate(BaseModel):
    order_status: Literal[
        "Pending",
        "Processing",
        "Completed",
        "Cancelled"
    ]


# Update Existing Order Status API
@app.patch("/orders/{order_id}/status")
def update_order_status(order_id: str, status: OrderStatusUpdate):

    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute(
            """
            UPDATE orders
            SET order_status = %s
            WHERE order_id = %s
            """,
            (
                status.order_status,
                order_id
            )
        )

        if cursor.rowcount == 0:
            raise HTTPException(
                status_code=404,
                detail="Order not found!"
            )

        conn.commit()

        return {
            "message": "Order status updated successfully!",
            "order_id": order_id,
            "new_status": status.order_status
        }

    finally:
        cursor.close()
        conn.close()