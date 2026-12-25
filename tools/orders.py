
import csv
import uuid
from datetime import datetime
from pathlib import Path

# CSV file ka correct path
DATA_DIR = Path(__file__).resolve().parents[1] / "data"
ORDERS_FILE = DATA_DIR / "orders.csv"


def create_order(name, email, address, items, quantity, total):
    """Customer ka confirmed order CSV file mein save karta hai."""

    order_id = "ORD-" + uuid.uuid4().hex[:8].upper()

    order = {
        "order_id": order_id,
        "name": name,
        "email": email,
        "address": address,
        "items": items,
        "quantity": quantity,
        "total": total,
        "status": "Confirmed",
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    DATA_DIR.mkdir(exist_ok=True)

    file_exists = ORDERS_FILE.exists() and ORDERS_FILE.stat().st_size > 0

    with open(ORDERS_FILE, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=order.keys())

        if not file_exists:
            writer.writeheader()

        writer.writerow(order)

    return order_id


def find_order(order_id):
    """Order ID se existing order search karta hai."""

    if not ORDERS_FILE.exists():
        return None

    with open(ORDERS_FILE, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for order in reader:
            if order["order_id"].strip().upper() == order_id.strip().upper():
                return order

    return None
