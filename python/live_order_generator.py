import random
import time
import uuid
import requests
from datetime import datetime

API_URL = "http://127.0.0.1:8000/orders"

products = [
    {"product_id": 101, "product": "Laptop", "price": 55000},
    {"product_id": 102, "product": "Mobile", "price": 25000},
    {"product_id": 103, "product": "Headphones", "price": 2000},
    {"product_id": 104, "product": "Keyboard", "price": 1500},
    {"product_id": 105, "product": "Mouse", "price": 800},
]

customers = [
    "Rahul", "Amit", "Priya",
    "Neha", "Vikas", "Anjali"
]

print("LIVE E-COMMERCE ORDER GENERATOR STARTED")
print("Sending new orders every 2 seconds...")
print("Press CTRL + C to stop\n")

try:
    while True:

        product = random.choice(products)
        quantity = random.randint(1, 5)

        order = {
            "order_id": str(uuid.uuid4())[:8],
            "customer_name": random.choice(customers),
            "product_id": product["product_id"],
            "product_name": product["product"],
            "quantity": quantity,
            "unit_price": product["price"],
            "total_amount": quantity * product["price"],
            "order_status": random.choice(
                ["Placed", "Processing", "Shipped"]
            ),
            "order_time": datetime.now().isoformat()
        }

        try:
            response = requests.post(
                API_URL,
                json=order,
                timeout=5
            )

            response.raise_for_status()

            print("NEW ORDER SENT SUCCESSFULLY!")
            print(order)
            print("-" * 50)

        except requests.RequestException as error:
            print("API ERROR:", error)

        time.sleep(2)

except KeyboardInterrupt:
    print("\nOrder Generator Stopped!")