
import csv
import uuid
from datetime import datetime, timedelta
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parents[1] / "data"
RESERVATIONS_FILE = DATA_DIR / "reservations.csv"

# Table number aur seating capacity
TABLES = {
    1: 2,
    2: 2,
    3: 2,
    4: 4,
    5: 4,
    6: 4,
    7: 4,
    8: 6,
    9: 6,
    10: 10
}

BOOKING_DURATION = timedelta(minutes=90)


def create_reservation(name, email, date, start_time, party_size):
    """Available table assign karke reservation CSV mein save karta hai."""

    try:
        booking_date = datetime.strptime(date, "%Y-%m-%d").date()
        booking_start_time = datetime.strptime(start_time, "%H:%M").time()
        party_size = int(party_size)
    except (ValueError, TypeError):
        raise ValueError(
            "Date YYYY-MM-DD, time HH:MM aur party size valid enter karein."
        )

    today = datetime.now().date()

    if booking_date < today:
        raise ValueError("Past date par reservation nahi ho sakti.")

    if booking_date > today + timedelta(days=30):
        raise ValueError("Reservation maximum 30 days ahead ho sakti hai.")

    if party_size < 1 or party_size > 10:
        raise ValueError("Party size 1 se 10 persons ke darmiyan honi chahiye.")

    # Friday ko restaurant 14:00 par open hota hai.
    opening_time = (
        datetime.strptime("14:00", "%H:%M").time()
        if booking_date.weekday() == 4
        else datetime.strptime("12:00", "%H:%M").time()
    )

    closing_time = datetime.strptime("23:00", "%H:%M").time()
    last_booking_time = datetime.strptime("21:30", "%H:%M").time()

    if booking_start_time < opening_time:
        raise ValueError("Restaurant abhi open nahi hoga.")

    if booking_start_time > last_booking_time:
        raise ValueError("Last reservation time 21:30 hai.")

    booking_start = datetime.combine(booking_date, booking_start_time)
    booking_end = booking_start + BOOKING_DURATION

    if booking_end.time() > closing_time:
        raise ValueError("Reservation restaurant closing time se pehle end honi chahiye.")

    # Existing reservations read karein.
    existing_reservations = []

    if RESERVATIONS_FILE.exists():
        with open(RESERVATIONS_FILE, "r", newline="", encoding="utf-8") as file:
            existing_reservations = list(csv.DictReader(file))

    # Smallest suitable table pehle check hoga.
    suitable_tables = sorted(
        [
            (table_no, capacity)
            for table_no, capacity in TABLES.items()
            if capacity >= party_size
        ],
        key=lambda item: item[1]
    )

    available_table = None

    for table_no, capacity in suitable_tables:
        is_available = True

        for reservation in existing_reservations:
            if reservation["status"].lower() == "cancelled":
                continue

            if (
                reservation["date"] == date
                and int(reservation["table_no"]) == table_no
            ):
                existing_start = datetime.combine(
                    booking_date,
                    datetime.strptime(
                        reservation["start_time"], "%H:%M"
                    ).time()
                )
                existing_end = existing_start + BOOKING_DURATION

                # Check whether the two 90-minute bookings overlap.
                if booking_start < existing_end and booking_end > existing_start:
                    is_available = False
                    break

        if is_available:
            available_table = table_no
            break

    if available_table is None:
        raise ValueError(
            "Is time par suitable table available nahi hai. "
            "Please another time try karein."
        )

    reservation_id = "RES-" + uuid.uuid4().hex[:8].upper()

    reservation = {
        "reservation_id": reservation_id,
        "name": name,
        "email": email,
        "date": date,
        "start_time": start_time,
        "party_size": party_size,
        "table_no": available_table,
        "status": "Confirmed"
    }

    DATA_DIR.mkdir(exist_ok=True)

    file_exists = (
        RESERVATIONS_FILE.exists()
        and RESERVATIONS_FILE.stat().st_size > 0
    )

    with open(
        RESERVATIONS_FILE, "a", newline="", encoding="utf-8"
    ) as file:
        writer = csv.DictWriter(
            file, fieldnames=reservation.keys()
        )

        if not file_exists:
            writer.writeheader()

        writer.writerow(reservation)

    return reservation_id, available_table
