
import csv
import uuid
from datetime import datetime, timedelta
from pathlib import Path

from tools.orders import find_order

DATA_DIR = Path(__file__).resolve().parents[1] / "data"
COMPLAINTS_FILE = DATA_DIR / "complaints.csv"


def create_complaint(order_id, description):
    """Valid order ke against customer complaint record karta hai."""

    # Pehle Order ID verify karein.
    order = find_order(order_id)

    if order is None:
        raise ValueError("Invalid Order ID. Please correct Order ID enter karein.")

    # Check karein ke order 24 hours ke andar ka hai.
    order_time = datetime.strptime(
        order["created_at"], "%Y-%m-%d %H:%M:%S"
    )

    if datetime.now() - order_time > timedelta(hours=24):
        raise ValueError("Complaint sirf order ke 24 hours ke andar register ho sakti hai.")

    if not description or not description.strip():
        raise ValueError("Complaint ki details enter karna zaroori hai.")

    complaint_id = "CMP-" + uuid.uuid4().hex[:8].upper()

    complaint = {
        "complaint_id": complaint_id,
        "order_id": order["order_id"],
        "description": description.strip(),
        "status": "Pending Review",
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    DATA_DIR.mkdir(exist_ok=True)

    file_exists = (
        COMPLAINTS_FILE.exists()
        and COMPLAINTS_FILE.stat().st_size > 0
    )

    with open(
        COMPLAINTS_FILE, "a", newline="", encoding="utf-8"
    ) as file:
        writer = csv.DictWriter(
            file, fieldnames=complaint.keys()
        )

        if not file_exists:
            writer.writeheader()

        writer.writerow(complaint)

    return complaint_id
