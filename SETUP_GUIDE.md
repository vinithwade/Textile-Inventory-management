# Textile Management System - Setup Guide

## 🎯 Overview

A comprehensive textile management system with role-based access control, AI-powered features, and modern UI.

### Key Features
- **Multi-Role System**: Customer, Salesman, and Manager dashboards
- **AI-Powered Features**:
  - Product recommendations for customers
  - Sales prediction and forecasting
  - Inventory optimization suggestions
  - Demand analysis
- **Modern UI**: Responsive design with professional styling
- **Complete Backend**: RESTful API with Flask
- **Database**: SQLite with SQLAlchemy ORM

## 📋 Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Modern web browser (Chrome, Firefox, Safari, Edge)

## 🚀 Quick Start

### Option 1: Using the run script (Recommended)

```bash
cd /Users/wadevinith/Desktop/wt-se-project
chmod +x run.sh
./run.sh
```

### Option 2: Manual setup

```bash
# Navigate to project directory
cd /Users/wadevinith/Desktop/wt-se-project

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Initialize database (only first time)
python init_db.py

# Run the application
python app.py
```

## 🔑 Login Credentials

After initializing the database, you can login with these credentials:

### Manager Account
- **Username**: `manager`
- **Password**: `manager123`
- **Features**:
  - View comprehensive analytics dashboard
  - AI-powered inventory analysis
  - Sales predictions and forecasting
  - Manage all products and users
  - Export reports
  - Full system access

### Salesman Account
- **Username**: `salesman`
- **Password**: `sales123`
- **Features**:
  - Create and manage orders
  - Add new products
  - View all customers
  - Update order status and payment
  - Access sales dashboard

### Customer Account
- **Username**: `customer`
- **Password**: `customer123`
- **Features**:
  - Browse available products
  - AI-powered product recommendations
  - Add items to cart
  - Place orders
  - View order history
  - Track order status

## 📂 Project Structure

```
wt-se-project/
├── app.py                      # Main Flask application
├── models.py                   # Database models (User, Product, Order, etc.)
├── ai_models.py               # AI/ML features
├── init_db.py                 # Database initialization script
├── requirements.txt           # Python dependencies
├── run.sh                     # Quick start script
├── textile_management.db      # SQLite database (created after init)
│
├── static/
│   ├── css/
│   │   └── style.css         # Custom styles
│   └── js/
│       └── main.js           # JavaScript functions
│
└── templates/
    ├── login.html            # Login page
    ├── customer_dashboard.html
    ├── salesman_dashboard.html
    └── manager_dashboard.html
```

## 🎨 Features by Role

### Customer Portal
1. **Product Browsing**
   - View all available products
   - Search and filter products
   - See product details (price, stock, fabric type, etc.)

2. **AI Recommendations**
   - Personalized product suggestions
   - Based on purchase history
   - Similar items recommendations

3. **Shopping Cart**
   - Add/remove items
   - Update quantities
   - View total cost

4. **Order Management**
   - Place new orders
   - View order history
   - Track order status
   - View detailed order information

### Salesman Portal
1. **Dashboard**
   - Total orders overview
   - Pending orders count
   - Product and customer statistics

2. **Order Management**
   - Create orders for customers
   - Update order status
   - Update payment status
   - Filter orders by status
   - View all order details

3. **Product Management**
   - Add new products
   - View all products
   - Check stock levels
   - See low stock warnings

4. **Customer Management**
   - View all customers
   - Access customer details
   - Create orders for specific customers

### Manager Portal
1. **Analytics Dashboard**
   - Revenue metrics (30-day totals)
   - Order statistics
   - Product count
   - Low stock alerts
   - Top selling products
   - Revenue by category
   - Monthly revenue trends

2. **AI Inventory Analysis**
   - Low stock warnings (high priority)
   - Overstock detection (medium priority)
   - Fast-moving items identification
   - Dead stock alerts
   - Reorder suggestions

3. **Sales Predictions**
   - AI-powered forecasting
   - 30-day sales predictions
   - Product-specific predictions
   - Trend analysis

4. **Product Management**
   - Full CRUD operations
   - Edit product details
   - Update pricing and stock
   - Delete products

5. **User Management**
   - Create new users (any role)
   - View all users
   - Manage user accounts

6. **Reports**
   - Export sales reports
   - Export inventory reports
   - Export customer data

## 🤖 AI Features Explained

### 1. Product Recommendations (Customers)
- Analyzes customer purchase history
- Considers:
  - Previously purchased categories
  - Fabric type preferences
  - Price range affinity
- Provides top 5 recommended products
- Shows popular items for new customers

### 2. Sales Prediction (Managers)
- Uses Random Forest Regressor
- Features considered:
  - Month, day of week, week of year
  - Product category and fabric type
  - Historical pricing
- Predicts sales for next 30 days
- Helps with inventory planning

### 3. Inventory Analysis (Managers)
- **Low Stock Detection**: Alerts when stock ≤ reorder level
- **Overstock Warning**: Identifies slow-moving items with >6 months of stock
- **Fast-Moving Items**: Highlights products with >50 units sold in 30 days
- **Dead Stock**: Identifies products with no recent sales
- Prioritized recommendations (High, Medium, Low, Info)

### 4. Sales Insights
- Top selling products analysis
- Revenue breakdown by category
- Monthly trend analysis
- Average order value calculation

## 🔧 Configuration

### Database Configuration
The system uses SQLite by default. To change the database:

Edit `app.py`:
```python
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///textile_management.db'
# Change to PostgreSQL, MySQL, etc.
```

### Security
⚠️ **Important**: Change the secret key in production!

Edit `app.py`:
```python
app.config['SECRET_KEY'] = 'your-secret-key-change-in-production'
```

## 🌐 API Endpoints

### Authentication
- `POST /login` - User login
- `POST /register` - New customer registration
- `GET /logout` - Logout

### Customer APIs
- `GET /api/customer/products` - Get available products
- `GET /api/customer/recommendations` - Get AI recommendations
- `GET /api/customer/orders` - Get customer orders
- `POST /api/customer/orders` - Place new order

### Salesman APIs
- `GET /api/salesman/products` - Get all products
- `POST /api/salesman/products` - Add new product
- `GET /api/salesman/orders` - Get all orders
- `POST /api/salesman/orders` - Create order
- `PUT /api/salesman/orders/<id>` - Update order status
- `GET /api/salesman/customers` - Get all customers

### Manager APIs
- `GET /api/manager/analytics` - Get analytics dashboard data
- `GET /api/manager/inventory-analysis` - Get AI inventory suggestions
- `GET /api/manager/sales-prediction/<id>` - Get sales predictions
- `GET /api/manager/users` - Get all users
- `POST /api/manager/users` - Create new user
- `PUT /api/manager/products/<id>` - Update product
- `DELETE /api/manager/products/<id>` - Delete product

## 📊 Sample Data

The database is initialized with:
- **6 Users**: 1 Manager, 2 Salesmen, 3 Customers
- **15 Products**: Various textile categories (Cotton, Silk, Wool, Synthetic, Linen, Polyester)
- **60 Orders**: Spanning the last 90 days
- **178 Order Items**: Distributed across orders
- **10 Inventory Transactions**: Stock movements

## 🐛 Troubleshooting

### Database Issues
```bash
# Reset database
rm textile_management.db
python init_db.py
```

### Port Already in Use
Edit `app.py` and change the port:
```python
app.run(debug=True, host='0.0.0.0', port=5001)  # Change to 5001 or any available port
```

### Virtual Environment Issues
```bash
# Remove and recreate
rm -rf venv
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Import Errors
Make sure you're in the virtual environment:
```bash
source venv/bin/activate
```

## 🔄 Development Workflow

1. **Make Changes**: Edit Python files, templates, or static files
2. **Restart Server**: Stop (Ctrl+C) and restart `python app.py`
3. **Test**: Refresh browser to see changes
4. **Reset Data**: Run `python init_db.py` to reset database if needed

## 📱 Responsive Design

The application is fully responsive and works on:
- Desktop (1920px+)
- Laptop (1366px - 1920px)
- Tablet (768px - 1366px)
- Mobile (< 768px)

## 🚀 Deployment

### For Production:

1. **Update Secret Key**: Change in `app.py`
2. **Use Production Database**: PostgreSQL or MySQL
3. **Disable Debug Mode**: Set `debug=False` in `app.run()`
4. **Use WSGI Server**: Deploy with Gunicorn or uWSGI
5. **Set Environment Variables**: For sensitive data
6. **Enable HTTPS**: Use SSL certificates
7. **Set up Nginx**: As reverse proxy

Example with Gunicorn:
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

## 📝 License

This is a demonstration project for educational purposes.

## 🙋 Support

For issues or questions:
1. Check the troubleshooting section
2. Review the console output for error messages
3. Ensure all dependencies are installed
4. Verify the database is initialized

## 🎉 Getting Started

1. Follow the Quick Start instructions
2. Access http://localhost:5000
3. Login with one of the demo accounts
4. Explore the features!

---

**Made with ❤️ for Textile Management**

