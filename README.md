# Textile Management System

A comprehensive textile management system with role-based access control, AI-powered features, and modern UI.

## Features

### Roles & Capabilities
- **Customer**: Browse products, place orders, track orders, view order history
- **Salesman**: Manage customer orders, add products, AI-powered sales recommendations
- **Manager**: View analytics, manage inventory, sales predictions, employee management

### AI Features
- Sales prediction model
- Product recommendations
- Inventory optimization suggestions
- Demand forecasting

### Tech Stack
- **Backend**: Flask (Python)
- **Database**: SQLite with SQLAlchemy ORM
- **Frontend**: HTML5, CSS3, JavaScript (Bootstrap 5)
- **AI/ML**: scikit-learn for predictive models
- **Authentication**: Flask-Login with bcrypt password hashing

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Initialize the database:
```bash
python init_db.py
```

3. Run the application:
```bash
python app.py
```

4. Access the application at `http://localhost:5000`

## Default Login Credentials

- **Manager**: username: `manager`, password: `manager123`
- **Salesman**: username: `salesman`, password: `sales123`
- **Customer**: username: `customer`, password: `customer123`

## Project Structure

```
wt-se-project/
├── app.py                 # Main Flask application
├── models.py              # Database models
├── ai_models.py           # AI/ML models
├── init_db.py             # Database initialization
├── requirements.txt       # Python dependencies
├── static/
│   ├── css/
│   │   └── style.css     # Custom styles
│   └── js/
│       └── main.js       # JavaScript functions
└── templates/
    ├── login.html
    ├── customer_dashboard.html
    ├── salesman_dashboard.html
    └── manager_dashboard.html
```

