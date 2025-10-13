# 🚀 Quick Start - Textile Management System

## Start the Application

```bash
cd /Users/wadevinith/Desktop/wt-se-project
./run.sh
```

Or manually:
```bash
cd /Users/wadevinith/Desktop/wt-se-project
source venv/bin/activate
python app.py
```

## Access the Application

Open your browser and go to: **http://localhost:5000**

## Login Credentials

| Role | Username | Password |
|------|----------|----------|
| **Manager** | manager | manager123 |
| **Salesman** | salesman | sales123 |
| **Customer** | customer | customer123 |

## What Each Role Can Do

### 👤 Customer
- Browse 15+ textile products
- Get AI-powered product recommendations
- Add items to shopping cart
- Place orders
- Track order status

### 💼 Salesman  
- Create orders for customers
- Add new products to inventory
- Manage order status and payments
- View customer list
- Access sales dashboard

### 👨‍💼 Manager (Full AI Features)
- View comprehensive analytics
- **AI Inventory Analysis** - Get smart stock recommendations
- **AI Sales Predictions** - 30-day forecasts
- Manage all products and users
- Export reports
- Full system control

## Stop the Server

Press `Ctrl + C` in the terminal

## Reset Database

```bash
cd /Users/wadevinith/Desktop/wt-se-project
source venv/bin/activate
python init_db.py
```

## Tech Stack

- **Backend**: Python Flask
- **Database**: SQLite
- **AI/ML**: scikit-learn (Random Forest)
- **Frontend**: HTML5, CSS3, JavaScript
- **UI Framework**: Bootstrap Icons

---

**Need help?** Check `SETUP_GUIDE.md` for detailed documentation!

