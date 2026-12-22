# 🛒 Real-Time E-Commerce Analytics

A real-time e-commerce analytics dashboard built using Python, FastAPI, PostgreSQL, Streamlit, Pandas, and Plotly.

## 📌 Project Overview

This project provides a real-time analytics platform for managing e-commerce orders, monitoring sales performance, tracking products, and analyzing customer activity.

It integrates a FastAPI backend with a PostgreSQL database and an interactive Streamlit dashboard.

## ✨ Key Features

- Real-time order management
- Create and manage customer orders
- Sales revenue analytics
- Total orders and average order value
- Product performance analysis
- Order status tracking and updates
- Daily revenue visualization
- Top-selling products analysis
- Customer analytics
- Date-based order filtering
- Download orders as CSV
- Interactive dashboard with charts and tables

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | REST API development |
| PostgreSQL | Database management |
| Streamlit | Interactive dashboard |
| Pandas | Data processing |
| Plotly | Data visualization |
| Requests | API integration |
| Git & GitHub | Version control |

## 📂 Project Structure

```text
Real_Time_Ecommerce_Analytics/
│
├── api/
│   ├── main.py
│   ├── database.py
│   └── requirements.txt
│
├── dashboard/
│   └── app.py
│
├── data/
│
├── python/
│   └── live_order_generator.py
│
├── .gitignore
├── README.md
└── requirements.txt
```

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/rahulcoder404/Real_Time_Ecommerce_Analytics.git
cd Real_Time_Ecommerce_Analytics
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

### 3. Activate Virtual Environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the project root:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=realtime_ecommerce
DB_USER=postgres
DB_PASSWORD=your_password
```

Never upload your `.env` file or database credentials to GitHub.

### 6. Start FastAPI Backend

```bash
python -m uvicorn api.main:app --reload
```

API Documentation:

```text
http://127.0.0.1:8000/docs
```

### 7. Start Streamlit Dashboard

Open another terminal, activate the virtual environment, and run:

```bash
python -m streamlit run dashboard/app.py
```

Dashboard:

```text
http://localhost:8501
```

## 📊 Dashboard Modules

- Sales Summary
- Product Analysis
- Order Status Analysis
- Daily Revenue
- Top Products
- Customer Analytics
- All Orders Management
- Order Status Updates

## 🎯 Project Objective

The objective of this project is to build an integrated e-commerce analytics system that combines REST API development, relational database management, data processing, and interactive visualization.

## 👨‍💻 Author

**Rahul Mali**

BCA Graduate | Python | SQL | Data Analytics | Backend Development

---

⭐ If you find this project useful, consider giving it a star!