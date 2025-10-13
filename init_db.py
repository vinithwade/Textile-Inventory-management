"""
Database initialization script
Creates tables and populates with sample data
"""
from app import app
from models import db, User, Product, Order, OrderItem, Inventory
from datetime import datetime, timedelta
import random

def init_database():
    """Initialize database with sample data"""
    with app.app_context():
        # Drop all tables and recreate
        print("Creating database tables...")
        db.drop_all()
        db.create_all()
        
        # Create users
        print("Creating users...")
        
        # Manager
        manager = User(
            username='manager',
            email='manager@textile.com',
            role='manager',
            full_name='John Manager',
            phone='+1-555-0101'
        )
        manager.set_password('manager123')
        db.session.add(manager)
        
        # Salesmen
        salesman1 = User(
            username='salesman',
            email='salesman@textile.com',
            role='salesman',
            full_name='Alice Sales',
            phone='+1-555-0102'
        )
        salesman1.set_password('sales123')
        db.session.add(salesman1)
        
        salesman2 = User(
            username='salesman2',
            email='salesman2@textile.com',
            role='salesman',
            full_name='Bob Seller',
            phone='+1-555-0103'
        )
        salesman2.set_password('sales123')
        db.session.add(salesman2)
        
        # Customers
        customer1 = User(
            username='customer',
            email='customer@example.com',
            role='customer',
            full_name='Jane Customer',
            phone='+1-555-0201'
        )
        customer1.set_password('customer123')
        db.session.add(customer1)
        
        customer2 = User(
            username='customer2',
            email='customer2@example.com',
            role='customer',
            full_name='Mike Buyer',
            phone='+1-555-0202'
        )
        customer2.set_password('customer123')
        db.session.add(customer2)
        
        customer3 = User(
            username='customer3',
            email='customer3@example.com',
            role='customer',
            full_name='Sarah Shopper',
            phone='+1-555-0203'
        )
        customer3.set_password('customer123')
        db.session.add(customer3)
        
        db.session.commit()
        print(f"Created {User.query.count()} users")
        
        # Create products
        print("Creating products...")
        
        products_data = [
            # Cotton fabrics
            {
                'name': 'Premium Cotton Fabric',
                'category': 'cotton',
                'description': 'High-quality 100% cotton fabric, perfect for clothing',
                'price': 12.99,
                'stock_quantity': 500,
                'unit': 'meters',
                'color': 'White',
                'fabric_type': 'Plain Cotton',
                'gsm': 150,
                'width': 150,
                'supplier': 'Cotton Co.',
                'reorder_level': 100
            },
            {
                'name': 'Organic Cotton Canvas',
                'category': 'cotton',
                'description': 'Durable organic cotton canvas',
                'price': 18.50,
                'stock_quantity': 300,
                'unit': 'meters',
                'color': 'Natural',
                'fabric_type': 'Canvas',
                'gsm': 300,
                'width': 140,
                'supplier': 'EcoFabrics Ltd',
                'reorder_level': 50
            },
            {
                'name': 'Printed Cotton Lawn',
                'category': 'cotton',
                'description': 'Lightweight printed cotton, ideal for summer wear',
                'price': 15.75,
                'stock_quantity': 250,
                'unit': 'meters',
                'color': 'Floral Print',
                'fabric_type': 'Lawn',
                'gsm': 100,
                'width': 112,
                'supplier': 'PrintPro Textiles',
                'reorder_level': 75
            },
            # Silk fabrics
            {
                'name': 'Pure Silk Satin',
                'category': 'silk',
                'description': 'Luxurious pure silk satin fabric',
                'price': 45.00,
                'stock_quantity': 150,
                'unit': 'meters',
                'color': 'Ivory',
                'fabric_type': 'Satin',
                'gsm': 120,
                'width': 140,
                'supplier': 'Silk Masters Inc',
                'reorder_level': 30
            },
            {
                'name': 'Silk Chiffon',
                'category': 'silk',
                'description': 'Elegant and lightweight silk chiffon',
                'price': 38.99,
                'stock_quantity': 120,
                'unit': 'meters',
                'color': 'Rose',
                'fabric_type': 'Chiffon',
                'gsm': 70,
                'width': 135,
                'supplier': 'Silk Masters Inc',
                'reorder_level': 25
            },
            # Wool fabrics
            {
                'name': 'Merino Wool',
                'category': 'wool',
                'description': 'Soft merino wool, perfect for winter garments',
                'price': 32.50,
                'stock_quantity': 200,
                'unit': 'meters',
                'color': 'Charcoal',
                'fabric_type': 'Merino',
                'gsm': 250,
                'width': 150,
                'supplier': 'Wool World',
                'reorder_level': 40
            },
            {
                'name': 'Wool Blend Tweed',
                'category': 'wool',
                'description': 'Classic wool blend tweed fabric',
                'price': 28.75,
                'stock_quantity': 180,
                'unit': 'meters',
                'color': 'Brown Mix',
                'fabric_type': 'Tweed',
                'gsm': 350,
                'width': 145,
                'supplier': 'Wool World',
                'reorder_level': 35
            },
            # Synthetic fabrics
            {
                'name': 'Polyester Crepe',
                'category': 'synthetic',
                'description': 'Wrinkle-resistant polyester crepe',
                'price': 8.99,
                'stock_quantity': 600,
                'unit': 'meters',
                'color': 'Black',
                'fabric_type': 'Crepe',
                'gsm': 110,
                'width': 150,
                'supplier': 'SyntheticPro',
                'reorder_level': 150
            },
            {
                'name': 'Spandex Blend Jersey',
                'category': 'synthetic',
                'description': 'Stretchy jersey fabric with spandex',
                'price': 11.50,
                'stock_quantity': 400,
                'unit': 'meters',
                'color': 'Navy',
                'fabric_type': 'Jersey',
                'gsm': 180,
                'width': 160,
                'supplier': 'Flex Fabrics',
                'reorder_level': 100
            },
            {
                'name': 'Nylon Taffeta',
                'category': 'synthetic',
                'description': 'Lightweight nylon taffeta, water-resistant',
                'price': 9.99,
                'stock_quantity': 350,
                'unit': 'meters',
                'color': 'Red',
                'fabric_type': 'Taffeta',
                'gsm': 70,
                'width': 145,
                'supplier': 'TechTextile Inc',
                'reorder_level': 80
            },
            # Linen fabrics
            {
                'name': 'Pure Linen',
                'category': 'linen',
                'description': 'Natural linen fabric, breathable and cool',
                'price': 22.00,
                'stock_quantity': 220,
                'unit': 'meters',
                'color': 'Beige',
                'fabric_type': 'Plain Linen',
                'gsm': 190,
                'width': 140,
                'supplier': 'Linen Luxe',
                'reorder_level': 50
            },
            {
                'name': 'Linen-Cotton Blend',
                'category': 'linen',
                'description': 'Blended linen-cotton for added softness',
                'price': 16.50,
                'stock_quantity': 280,
                'unit': 'meters',
                'color': 'White',
                'fabric_type': 'Blend',
                'gsm': 160,
                'width': 150,
                'supplier': 'Linen Luxe',
                'reorder_level': 60
            },
            # Polyester
            {
                'name': 'Satin Polyester',
                'category': 'polyester',
                'description': 'Smooth satin finish polyester',
                'price': 7.50,
                'stock_quantity': 450,
                'unit': 'meters',
                'color': 'Gold',
                'fabric_type': 'Satin',
                'gsm': 95,
                'width': 150,
                'supplier': 'PolyPro Industries',
                'reorder_level': 100
            },
            {
                'name': 'Polyester Georgette',
                'category': 'polyester',
                'description': 'Flowing georgette fabric',
                'price': 6.99,
                'stock_quantity': 500,
                'unit': 'meters',
                'color': 'Purple',
                'fabric_type': 'Georgette',
                'gsm': 80,
                'width': 140,
                'supplier': 'PolyPro Industries',
                'reorder_level': 120
            },
            {
                'name': 'Textured Polyester',
                'category': 'polyester',
                'description': 'Textured polyester for formal wear',
                'price': 10.25,
                'stock_quantity': 320,
                'unit': 'meters',
                'color': 'Silver',
                'fabric_type': 'Textured',
                'gsm': 130,
                'width': 145,
                'supplier': 'PolyPro Industries',
                'reorder_level': 70
            }
        ]
        
        products = []
        for product_data in products_data:
            product = Product(**product_data)
            db.session.add(product)
            products.append(product)
        
        db.session.commit()
        print(f"Created {Product.query.count()} products")
        
        # Create sample orders
        print("Creating sample orders...")
        
        customers = [customer1, customer2, customer3]
        salesmen = [salesman1, salesman2]
        statuses = ['pending', 'processing', 'shipped', 'delivered']
        payment_statuses = ['unpaid', 'partial', 'paid']
        
        order_count = 0
        # Create orders for the last 90 days
        for days_ago in range(90, 0, -3):
            # 1-3 orders every 3 days
            for _ in range(random.randint(1, 3)):
                customer = random.choice(customers)
                salesman = random.choice(salesmen)
                order_date = datetime.now() - timedelta(days=days_ago)
                
                order = Order(
                    order_number=f"ORD-{order_date.strftime('%Y%m%d')}-{random.randint(1000, 9999)}",
                    customer_id=customer.id,
                    salesman_id=salesman.id,
                    order_date=order_date,
                    status=random.choice(statuses),
                    payment_status=random.choice(payment_statuses),
                    payment_method=random.choice(['cash', 'card', 'bank_transfer', 'credit']),
                    shipping_address=f"{random.randint(100, 999)} Main St, City, State {random.randint(10000, 99999)}"
                )
                
                # Add 1-5 items to order
                total_amount = 0
                num_items = random.randint(1, 5)
                selected_products = random.sample(products, min(num_items, len(products)))
                
                for product in selected_products:
                    quantity = random.randint(5, 50)
                    discount = random.choice([0, 0, 0, 5, 10, 15])  # Most orders no discount
                    subtotal = (product.price * quantity) - discount
                    
                    order_item = OrderItem(
                        product_id=product.id,
                        quantity=quantity,
                        unit_price=product.price,
                        subtotal=subtotal,
                        discount=discount
                    )
                    order.order_items.append(order_item)
                    total_amount += subtotal
                
                order.total_amount = total_amount
                db.session.add(order)
                order_count += 1
        
        db.session.commit()
        print(f"Created {order_count} orders")
        
        # Create some inventory transactions
        print("Creating inventory transactions...")
        
        for product in products[:10]:
            # Incoming stock
            inventory_in = Inventory(
                product_id=product.id,
                transaction_type='in',
                quantity=100,
                reference=f"PO-{random.randint(1000, 9999)}",
                notes="Initial stock",
                created_by=manager.id,
                created_at=datetime.now() - timedelta(days=random.randint(30, 90))
            )
            db.session.add(inventory_in)
        
        db.session.commit()
        print(f"Created {Inventory.query.count()} inventory transactions")
        
        print("\n" + "="*60)
        print("Database initialization complete!")
        print("="*60)
        print("\nLogin credentials:")
        print("\nManager:")
        print("  Username: manager")
        print("  Password: manager123")
        print("\nSalesman:")
        print("  Username: salesman")
        print("  Password: sales123")
        print("\nCustomer:")
        print("  Username: customer")
        print("  Password: customer123")
        print("\n" + "="*60)
        
        # Print statistics
        print("\nDatabase Statistics:")
        print(f"  Users: {User.query.count()}")
        print(f"  Products: {Product.query.count()}")
        print(f"  Orders: {Order.query.count()}")
        print(f"  Order Items: {OrderItem.query.count()}")
        print(f"  Inventory Transactions: {Inventory.query.count()}")
        print("="*60)

if __name__ == '__main__':
    init_database()

