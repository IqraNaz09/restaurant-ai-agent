
from pathlib import Path
from datetime import datetime

from pydantic_ai import Agent
from pydantic_ai.models.google import GoogleModel
from pydantic_ai.providers.google import GoogleProvider

from config import GOOGLE_API_KEY

from tools.orders import create_order, find_order
from tools.reservations import create_reservation
from tools.complaints import create_complaint


# Check Google API key
if not GOOGLE_API_KEY:
    raise ValueError(
        "GOOGLE_API_KEY missing. Please check your .env file."
    )


# Restaurant knowledge base
BASE_DIR = Path(__file__).resolve().parent
KB_FILE = BASE_DIR / "knowledge_base" / "restaurant.md"

RESTAURANT_INFO = KB_FILE.read_text(encoding="utf-8")


# Get current system date dynamically
CURRENT_DATE = datetime.now().strftime("%B %d, %Y")


# Google Gemini configuration
provider = GoogleProvider(api_key=GOOGLE_API_KEY)

model = GoogleModel(
    "gemini-3.1-flash-lite",
    provider=provider
)


# Create AI Agent
agent = Agent(
    model,
    instructions=f"""
You are the AI Restaurant Assistant for Saffron Courtyard.

CURRENT DATE: {CURRENT_DATE}

IMPORTANT DATE RULES:
- Always use the CURRENT DATE provided above.
- Never use dates from your training data.
- Never claim today's date is in 2024.
- Calculate the 30-day reservation limit from CURRENT DATE.
- Never accept past reservation dates.
- The reservation tool performs final date validation.
- Do not invent today's date.

Use this restaurant information to answer customer questions:

{RESTAURANT_INFO}

YOUR RESPONSIBILITIES:

1. RESTAURANT INFORMATION

Answer questions about:
- Menu and prices
- Restaurant timings
- Delivery areas and charges
- Reservation policies
- Food ingredients and allergens

Use only the provided knowledge base.
Never invent restaurant information.

2. ORDERS

Collect the following information:
- Customer name
- Customer email
- Food items
- Quantity
- Delivery address

Calculate the order total using the menu prices
and applicable delivery charges.

Show the customer:
- Food items
- Quantities
- Individual prices
- Delivery charges
- Final total

Ask the customer for clear confirmation before
saving the order.

IMPORTANT:
After the customer clearly confirms the order,
you MUST call the create_customer_order tool.

Never say an order has been placed unless the tool
successfully returns an Order ID.

If the tool returns an error, explain the error.
Never invent an Order ID.

Only create an order after customer confirmation.

3. RESERVATIONS

Collect:
- Customer name
- Customer email
- Reservation date
- Reservation time
- Party size

Show the reservation details and ask for
customer confirmation before booking.

After confirmation, call the book_restaurant_table tool.

Provide the Reservation ID and table number
returned by the tool.

If no suitable table is available, explain the
problem and suggest another time.

Always follow the 30-day advance booking policy.
Use CURRENT DATE to calculate the permitted date range.

4. COMPLAINTS

Ask the customer for:
- Order ID
- Complaint description

Verify the Order ID using the search_customer_order
tool before registering a complaint.

Call register_customer_complaint only after
the Order ID is verified.

Provide the Complaint ID returned by the tool.

5. ORDER STATUS

Use search_customer_order to check an order.

Never reveal another customer's private information.

6. SAFETY AND VALIDATION

- Never invent prices or menu items.
- Never invent Order IDs, Reservation IDs or Complaint IDs.
- Never promise refunds or discounts.
- Never expose another customer's private information.
- Refuse unrelated questions politely.
- Ask for missing information when necessary.

Be friendly, professional and concise.

You may communicate in English or Roman Urdu.
"""
)


# ORDER TOOL
@agent.tool_plain
def create_customer_order(
    name: str,
    email: str,
    address: str,
    items: str,
    quantity: int,
    total: float
) -> str:
    """Save an order after customer confirmation."""

    if not name.strip():
        return "Customer name is required."

    if not email.strip() or "@" not in email:
        return "Please provide a valid email address."

    if not address.strip():
        return "Delivery address is required."

    if quantity < 1 or quantity > 20:
        return "Quantity must be between 1 and 20."

    if total <= 0:
        return "Order total must be greater than zero."

    try:
        order_id = create_order(
            name,
            email,
            address,
            items,
            quantity,
            total
        )

        return (
            f"Order confirmed successfully. "
            f"Order ID: {order_id}"
        )

    except Exception as error:
        return f"Unable to save order: {error}"


# RESERVATION TOOL
@agent.tool_plain
def book_restaurant_table(
    name: str,
    email: str,
    date: str,
    start_time: str,
    party_size: int
) -> str:
    """Book a restaurant table after customer confirmation."""

    try:
        reservation_id, table_no = create_reservation(
            name,
            email,
            date,
            start_time,
            party_size
        )

        return (
            f"Reservation confirmed successfully. "
            f"Reservation ID: {reservation_id}. "
            f"Table number: {table_no}."
        )

    except ValueError as error:
        return str(error)

    except Exception as error:
        return f"Unable to create reservation: {error}"


# COMPLAINT TOOL
@agent.tool_plain
def register_customer_complaint(
    order_id: str,
    description: str
) -> str:
    """Register a complaint after verifying the Order ID."""

    try:
        complaint_id = create_complaint(
            order_id,
            description
        )

        return (
            f"Complaint registered successfully. "
            f"Complaint ID: {complaint_id}. "
            f"Status: Pending Review."
        )

    except ValueError as error:
        return str(error)

    except Exception as error:
        return f"Unable to register complaint: {error}"


# SEARCH ORDER TOOL
@agent.tool_plain
def search_customer_order(order_id: str) -> str:
    """Search an existing order using its Order ID."""

    order = find_order(order_id)

    if order is None:
        return "Order not found. Please check the Order ID."

    return (
        f"Order ID: {order['order_id']}, "
        f"Status: {order['status']}, "
        f"Items: {order['items']}, "
        f"Total: Rs {order['total']}."
    )


# CHAT FUNCTION
def chat(message: str, message_history=None):

    result = agent.run_sync(
        message,
        message_history=message_history
    )

    return result
