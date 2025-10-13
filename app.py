from flask import Flask, render_template, request, jsonify, redirect, url_for, session
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from models import db, User, Product, Order, OrderItem, Inventory
from ai_models import ai_assistant
from datetime import datetime, timedelta
from functools import wraps
import os
import random
import string

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-change-in-production'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///textile_management.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize extensions
db.init_app(app)
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

def role_required(role):
    """Decorator to check user role"""
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if not current_user.is_authenticated or current_user.role != role:
                return jsonify({'error': 'Unauthorized access'}), 403
            return f(*args, **kwargs)
        return decorated_function
    return decorator

def generate_order_number():
    """Generate unique order number"""
    timestamp = datetime.now().strftime('%Y%m%d')
    random_str = ''.join(random.choices(string.digits, k=4))
    return f"ORD-{timestamp}-{random_str}"

# ==================== Authentication Routes ====================

@app.route('/')
def index():
    if current_user.is_authenticated:
        return redirect(url_for(f'{current_user.role}_dashboard'))
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        data = request.get_json()
        user = User.query.filter_by(username=data.get('username')).first()
        
        if user and user.check_password(data.get('password')):
            login_user(user)
            return jsonify({
                'success': True,
                'role': user.role,
                'redirect': url_for(f'{user.role}_dashboard')
            })
        return jsonify({'success': False, 'message': 'Invalid credentials'}), 401
    
    return render_template('login.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('login'))

@app.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    
    if User.query.filter_by(username=data.get('username')).first():
        return jsonify({'success': False, 'message': 'Username already exists'}), 400
    
    if User.query.filter_by(email=data.get('email')).first():
        return jsonify({'success': False, 'message': 'Email already exists'}), 400
    
    user = User(
        username=data.get('username'),
        email=data.get('email'),
        role=data.get('role', 'customer'),
        full_name=data.get('full_name'),
        phone=data.get('phone')
    )
    user.set_password(data.get('password'))
    
    db.session.add(user)
    db.session.commit()
    
    return jsonify({'success': True, 'message': 'Registration successful'})

# ==================== Customer Routes ====================

@app.route('/customer/dashboard')
@login_required
def customer_dashboard():
    if current_user.role != 'customer':
        return redirect(url_for(f'{current_user.role}_dashboard'))
    return render_template('customer_dashboard.html')

@app.route('/api/customer/products')
@login_required
def get_products_customer():
    products = Product.query.filter(Product.stock_quantity > 0).all()
    return jsonify([p.to_dict() for p in products])

@app.route('/api/customer/recommendations')
@login_required
def get_recommendations():
    # Get customer's order history
    orders = Order.query.filter_by(customer_id=current_user.id).all()
    order_items = []
    for order in orders:
        for item in order.order_items:
            order_items.append({
                'category': item.product.category,
                'fabric_type': item.product.fabric_type,
                'price': item.unit_price
            })
    
    # Get all products
    all_products = Product.query.filter(Product.stock_quantity > 0).all()
    products_dict = [p.to_dict() for p in all_products]
    
    # Get AI recommendations
    recommendations = ai_assistant.get_product_recommendations(order_items, products_dict)
    
    return jsonify(recommendations)

@app.route('/api/customer/orders', methods=['GET', 'POST'])
@login_required
def customer_orders():
    if request.method == 'POST':
        data = request.get_json()
        
        # Create order
        order = Order(
            order_number=generate_order_number(),
            customer_id=current_user.id,
            shipping_address=data.get('shipping_address'),
            notes=data.get('notes')
        )
        
        total = 0
        for item_data in data.get('items', []):
            product = Product.query.get(item_data['product_id'])
            if not product or product.stock_quantity < item_data['quantity']:
                return jsonify({'error': 'Product not available'}), 400
            
            subtotal = product.price * item_data['quantity']
            order_item = OrderItem(
                product_id=product.id,
                quantity=item_data['quantity'],
                unit_price=product.price,
                subtotal=subtotal
            )
            order.order_items.append(order_item)
            total += subtotal
            
            # Update stock
            product.stock_quantity -= item_data['quantity']
        
        order.total_amount = total
        db.session.add(order)
        db.session.commit()
        
        return jsonify({'success': True, 'order_number': order.order_number})
    
    # GET - return customer's orders
    orders = Order.query.filter_by(customer_id=current_user.id).order_by(Order.order_date.desc()).all()
    return jsonify([o.to_dict() for o in orders])

# ==================== Salesman Routes ====================

@app.route('/salesman/dashboard')
@login_required
def salesman_dashboard():
    if current_user.role != 'salesman':
        return redirect(url_for(f'{current_user.role}_dashboard'))
    return render_template('salesman_dashboard.html')

@app.route('/api/salesman/products', methods=['GET', 'POST'])
@login_required
def salesman_products():
    if current_user.role != 'salesman':
        return jsonify({'error': 'Unauthorized'}), 403
    
    if request.method == 'POST':
        data = request.get_json()
        product = Product(
            name=data.get('name'),
            category=data.get('category'),
            description=data.get('description'),
            price=data.get('price'),
            stock_quantity=data.get('stock_quantity', 0),
            unit=data.get('unit', 'meters'),
            color=data.get('color'),
            fabric_type=data.get('fabric_type'),
            gsm=data.get('gsm'),
            width=data.get('width'),
            supplier=data.get('supplier'),
            reorder_level=data.get('reorder_level', 10)
        )
        db.session.add(product)
        db.session.commit()
        
        return jsonify({'success': True, 'product': product.to_dict()})
    
    # GET all products
    products = Product.query.all()
    return jsonify([p.to_dict() for p in products])

@app.route('/api/salesman/orders', methods=['GET', 'POST'])
@login_required
def salesman_orders():
    if current_user.role != 'salesman':
        return jsonify({'error': 'Unauthorized'}), 403
    
    if request.method == 'POST':
        data = request.get_json()
        
        # Create order for customer
        customer = User.query.get(data.get('customer_id'))
        if not customer or customer.role != 'customer':
            return jsonify({'error': 'Invalid customer'}), 400
        
        order = Order(
            order_number=generate_order_number(),
            customer_id=customer.id,
            salesman_id=current_user.id,
            shipping_address=data.get('shipping_address'),
            notes=data.get('notes'),
            payment_method=data.get('payment_method')
        )
        
        total = 0
        for item_data in data.get('items', []):
            product = Product.query.get(item_data['product_id'])
            if not product:
                return jsonify({'error': f'Product {item_data["product_id"]} not found'}), 400
            
            quantity = item_data['quantity']
            discount = item_data.get('discount', 0)
            subtotal = (product.price * quantity) - discount
            
            order_item = OrderItem(
                product_id=product.id,
                quantity=quantity,
                unit_price=product.price,
                subtotal=subtotal,
                discount=discount
            )
            order.order_items.append(order_item)
            total += subtotal
            
            # Update stock
            if product.stock_quantity >= quantity:
                product.stock_quantity -= quantity
        
        order.total_amount = total
        db.session.add(order)
        db.session.commit()
        
        return jsonify({'success': True, 'order': order.to_dict()})
    
    # GET all orders
    orders = Order.query.order_by(Order.order_date.desc()).all()
    return jsonify([o.to_dict() for o in orders])

@app.route('/api/salesman/orders/<int:order_id>', methods=['PUT'])
@login_required
def update_order_status(order_id):
    if current_user.role != 'salesman':
        return jsonify({'error': 'Unauthorized'}), 403
    
    order = Order.query.get_or_404(order_id)
    data = request.get_json()
    
    if 'status' in data:
        order.status = data['status']
    if 'payment_status' in data:
        order.payment_status = data['payment_status']
    if 'delivery_date' in data:
        order.delivery_date = datetime.fromisoformat(data['delivery_date'])
    
    db.session.commit()
    return jsonify({'success': True, 'order': order.to_dict()})

@app.route('/api/salesman/customers')
@login_required
def get_customers():
    if current_user.role != 'salesman':
        return jsonify({'error': 'Unauthorized'}), 403
    
    customers = User.query.filter_by(role='customer').all()
    return jsonify([c.to_dict() for c in customers])

# ==================== Manager Routes ====================

@app.route('/manager/dashboard')
@login_required
def manager_dashboard():
    if current_user.role != 'manager':
        return redirect(url_for(f'{current_user.role}_dashboard'))
    return render_template('manager_dashboard.html')

@app.route('/api/manager/analytics')
@login_required
def get_analytics():
    if current_user.role != 'manager':
        return jsonify({'error': 'Unauthorized'}), 403
    
    # Get orders from last 30 days
    thirty_days_ago = datetime.now() - timedelta(days=30)
    recent_orders = Order.query.filter(Order.order_date >= thirty_days_ago).all()
    
    # Prepare data for AI analysis
    orders_data = []
    for order in recent_orders:
        for item in order.order_items:
            orders_data.append({
                'order_date': order.order_date,
                'product_name': item.product.name,
                'category': item.product.category,
                'fabric_type': item.product.fabric_type,
                'quantity': item.quantity,
                'total_amount': item.subtotal,
                'price': item.unit_price
            })
    
    # Get insights from AI
    insights = ai_assistant.get_sales_insights(orders_data)
    
    # Add basic stats
    all_orders = Order.query.all()
    all_products = Product.query.all()
    
    analytics = {
        **insights,
        'total_products': len(all_products),
        'low_stock_items': len([p for p in all_products if p.stock_quantity <= p.reorder_level]),
        'pending_orders': len([o for o in all_orders if o.status == 'pending']),
        'total_customers': User.query.filter_by(role='customer').count(),
        'total_salesmen': User.query.filter_by(role='salesman').count()
    }
    
    return jsonify(analytics)

@app.route('/api/manager/inventory-analysis')
@login_required
def inventory_analysis():
    if current_user.role != 'manager':
        return jsonify({'error': 'Unauthorized'}), 403
    
    products = Product.query.all()
    products_dict = [p.to_dict() for p in products]
    
    # Get recent orders
    thirty_days_ago = datetime.now() - timedelta(days=30)
    recent_orders = Order.query.filter(Order.order_date >= thirty_days_ago).all()
    
    orders_data = []
    for order in recent_orders:
        for item in order.order_items:
            orders_data.append({
                'product_id': item.product_id,
                'quantity': item.quantity
            })
    
    suggestions = ai_assistant.analyze_inventory(products_dict, orders_data)
    
    return jsonify(suggestions)

@app.route('/api/manager/sales-prediction/<int:product_id>')
@login_required
def predict_sales(product_id):
    if current_user.role != 'manager':
        return jsonify({'error': 'Unauthorized'}), 403
    
    product = Product.query.get_or_404(product_id)
    
    # Train model if needed
    orders = Order.query.filter(Order.order_date >= datetime.now() - timedelta(days=90)).all()
    if orders:
        orders_data = []
        for order in orders:
            for item in order.order_items:
                orders_data.append({
                    'order_date': order.order_date,
                    'category': item.product.category,
                    'fabric_type': item.product.fabric_type,
                    'quantity': item.quantity,
                    'price': item.unit_price
                })
        ai_assistant.train_sales_predictor(orders_data)
    
    # Get predictions
    predictions = ai_assistant.predict_sales(product.to_dict(), future_days=30)
    
    return jsonify(predictions)

@app.route('/api/manager/users', methods=['GET', 'POST'])
@login_required
def manage_users():
    if current_user.role != 'manager':
        return jsonify({'error': 'Unauthorized'}), 403
    
    if request.method == 'POST':
        data = request.get_json()
        
        user = User(
            username=data.get('username'),
            email=data.get('email'),
            role=data.get('role'),
            full_name=data.get('full_name'),
            phone=data.get('phone')
        )
        user.set_password(data.get('password', 'password123'))
        
        db.session.add(user)
        db.session.commit()
        
        return jsonify({'success': True, 'user': user.to_dict()})
    
    users = User.query.all()
    return jsonify([u.to_dict() for u in users])

@app.route('/api/manager/products/<int:product_id>', methods=['PUT', 'DELETE'])
@login_required
def manage_product(product_id):
    if current_user.role != 'manager':
        return jsonify({'error': 'Unauthorized'}), 403
    
    product = Product.query.get_or_404(product_id)
    
    if request.method == 'PUT':
        data = request.get_json()
        
        for key, value in data.items():
            if hasattr(product, key):
                setattr(product, key, value)
        
        product.updated_at = datetime.utcnow()
        db.session.commit()
        
        return jsonify({'success': True, 'product': product.to_dict()})
    
    elif request.method == 'DELETE':
        db.session.delete(product)
        db.session.commit()
        return jsonify({'success': True})

# ==================== Common API Routes ====================

@app.route('/api/profile')
@login_required
def get_profile():
    return jsonify(current_user.to_dict())

@app.route('/api/products/<int:product_id>')
@login_required
def get_product(product_id):
    product = Product.query.get_or_404(product_id)
    return jsonify(product.to_dict())

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True, host='0.0.0.0', port=5001)

