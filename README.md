
# 🍽️ AI Restaurant Agent

An AI-powered restaurant chatbot built using Python, Streamlit, Pydantic AI, and Google Gemini.

The chatbot helps customers interact with Saffron Courtyard restaurant, ask questions about the menu, place food orders, book tables, and register complaints.

## ✨ Features

- Restaurant information and menu assistance.
- AI-powered customer conversations.
- Food ordering with automatic total calculation.
- Unique Order ID generation.
- Table reservations with availability checking.
- Unique Reservation ID generation.
- Complaint registration using valid Order IDs.
- CSV-based data storage.
- Email and input validation.
- Chat history in Streamlit.
- Privacy protection for customer information.

## 🛠️ Technologies Used

- Python
- Streamlit
- Pydantic AI
- Google Gemini API
- Pandas
- Python Dotenv
- CSV

## 📁 Project Structure

```text
restaurant_ai_agent/
│
├── app.py
├── agent.py
├── config.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
│
├── knowledge_base/
│   └── restaurant.md
│
├── data/
│   ├── orders.csv
│   ├── reservations.csv
│   └── complaints.csv
│
├── tools/
│   ├── __init__.py
│   ├── orders.py
│   ├── reservations.py
│   └── complaints.py
│
├── tests/
│   └── test_cases.md
│
└── screenshots/
    ├── menu_test.png.png
    ├── order_confirm_test.png.png
    ├── reservation_test.png.png
    └── complaint_test.png.png
```

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/IqraNaz09/restaurant-ai-agent.git
```

### 2. Open project directory

```bash
cd restaurant-ai-agent
```

### 3. Create virtual environment

```bash
python -m venv .venv
```

### 4. Activate virtual environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure API Key

Create a `.env` file in the project root and add:

```env
GOOGLE_API_KEY=your_google_gemini_api_key
```

Never upload your actual API key to GitHub.

### 7. Run the application

```bash
streamlit run app.py
```

## 📸 Application Screenshots

### Restaurant Menu

![Menu Screenshot](screenshots/menu_test.png.png)

### Order Confirmation

![Order Screenshot](screenshots/order_confirm_test.png.png)

### Table Reservation

![Reservation Screenshot](screenshots/reservation_test.png.png)

### Complaint Registration

![Complaint Screenshot](screenshots/complaint_test.png.png)

## 🧪 Testing

The project includes test cases covering:

- Restaurant menu questions.
- Successful food orders.
- Order ID generation.
- Successful table reservations.
- Double booking prevention.
- Complaint registration.
- Invalid Order ID handling.
- Email validation.
- Off-topic question handling.
- Customer data privacy.

See `tests/test_cases.md` for test cases.

## 🔐 Security

- API keys are stored in environment variables.
- `.env` is excluded from Git.
- Customer information is protected.
- The chatbot does not disclose other customers' private information.

## 👩‍💻 Author

AI Restaurant Agent – University Assignment

## 📌 Repository

https://github.com/IqraNaz09/restaurant-ai-agent
