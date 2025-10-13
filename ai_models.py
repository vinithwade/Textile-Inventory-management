import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import LabelEncoder
from datetime import datetime, timedelta
import joblib
import os

class TextileAIAssistant:
    """AI models for textile management system"""
    
    def __init__(self):
        self.sales_predictor = None
        self.label_encoders = {}
        
    def train_sales_predictor(self, orders_data):
        """Train sales prediction model based on historical data"""
        try:
            if not orders_data or len(orders_data) < 10:
                return False
            
            df = pd.DataFrame(orders_data)
            
            # Feature engineering
            df['order_date'] = pd.to_datetime(df['order_date'])
            df['month'] = df['order_date'].dt.month
            df['day_of_week'] = df['order_date'].dt.dayofweek
            df['week_of_year'] = df['order_date'].dt.isocalendar().week
            
            # Encode categorical variables
            categorical_cols = ['category', 'fabric_type']
            for col in categorical_cols:
                if col in df.columns:
                    le = LabelEncoder()
                    df[col + '_encoded'] = le.fit_transform(df[col].astype(str))
                    self.label_encoders[col] = le
            
            # Features for prediction
            feature_cols = ['month', 'day_of_week', 'week_of_year']
            for col in categorical_cols:
                if col + '_encoded' in df.columns:
                    feature_cols.append(col + '_encoded')
            
            if 'price' in df.columns:
                feature_cols.append('price')
            
            X = df[feature_cols].values
            y = df['quantity'].values if 'quantity' in df.columns else df['total_amount'].values
            
            # Train model
            self.sales_predictor = RandomForestRegressor(n_estimators=100, random_state=42)
            self.sales_predictor.fit(X, y)
            
            return True
        except Exception as e:
            print(f"Error training sales predictor: {e}")
            return False
    
    def predict_sales(self, product_data, future_days=30):
        """Predict future sales for a product"""
        try:
            if self.sales_predictor is None:
                return {"error": "Model not trained yet"}
            
            predictions = []
            base_date = datetime.now()
            
            for i in range(future_days):
                future_date = base_date + timedelta(days=i)
                features = [
                    future_date.month,
                    future_date.weekday(),
                    future_date.isocalendar()[1]
                ]
                
                # Add encoded categorical features
                for col in ['category', 'fabric_type']:
                    if col in product_data and col in self.label_encoders:
                        encoded = self.label_encoders[col].transform([str(product_data[col])])[0]
                        features.append(encoded)
                
                if 'price' in product_data:
                    features.append(product_data['price'])
                
                pred = self.sales_predictor.predict([features])[0]
                predictions.append({
                    'date': future_date.strftime('%Y-%m-%d'),
                    'predicted_sales': round(pred, 2)
                })
            
            return predictions
        except Exception as e:
            print(f"Error predicting sales: {e}")
            return {"error": str(e)}
    
    def get_product_recommendations(self, customer_orders, all_products):
        """Get product recommendations based on customer history"""
        try:
            if not customer_orders:
                # Return popular products for new customers
                return sorted(all_products, key=lambda x: x.get('stock_quantity', 0), reverse=True)[:5]
            
            # Extract customer preferences
            customer_categories = set()
            customer_fabrics = set()
            avg_price = 0
            
            for order in customer_orders:
                if 'category' in order:
                    customer_categories.add(order['category'])
                if 'fabric_type' in order:
                    customer_fabrics.add(order['fabric_type'])
                if 'price' in order:
                    avg_price += order['price']
            
            if customer_orders:
                avg_price /= len(customer_orders)
            
            # Score products
            recommendations = []
            for product in all_products:
                score = 0
                
                # Category match
                if product.get('category') in customer_categories:
                    score += 3
                
                # Fabric type match
                if product.get('fabric_type') in customer_fabrics:
                    score += 2
                
                # Price similarity
                if avg_price > 0 and 'price' in product:
                    price_diff = abs(product['price'] - avg_price) / avg_price
                    if price_diff < 0.2:
                        score += 2
                    elif price_diff < 0.5:
                        score += 1
                
                # Stock availability
                if product.get('stock_quantity', 0) > 0:
                    score += 1
                
                recommendations.append({**product, 'recommendation_score': score})
            
            # Sort by score and return top 5
            recommendations.sort(key=lambda x: x['recommendation_score'], reverse=True)
            return recommendations[:5]
        except Exception as e:
            print(f"Error getting recommendations: {e}")
            return []
    
    def analyze_inventory(self, products, orders_last_30_days):
        """Analyze inventory and provide optimization suggestions"""
        try:
            suggestions = []
            
            # Calculate sales velocity
            sales_by_product = {}
            for order in orders_last_30_days:
                product_id = order.get('product_id')
                quantity = order.get('quantity', 0)
                if product_id:
                    sales_by_product[product_id] = sales_by_product.get(product_id, 0) + quantity
            
            for product in products:
                product_id = product['id']
                stock = product.get('stock_quantity', 0)
                reorder_level = product.get('reorder_level', 10)
                monthly_sales = sales_by_product.get(product_id, 0)
                
                # Low stock warning
                if stock <= reorder_level:
                    suggestions.append({
                        'product_id': product_id,
                        'product_name': product['name'],
                        'type': 'low_stock',
                        'priority': 'high',
                        'message': f"Stock is low ({stock} units). Recommended reorder: {reorder_level * 2} units"
                    })
                
                # Overstock warning
                if monthly_sales > 0:
                    months_of_stock = stock / monthly_sales
                    if months_of_stock > 6:
                        suggestions.append({
                            'product_id': product_id,
                            'product_name': product['name'],
                            'type': 'overstock',
                            'priority': 'medium',
                            'message': f"Overstock detected. Current stock will last {months_of_stock:.1f} months"
                        })
                
                # Fast moving items
                if monthly_sales > 50:
                    suggestions.append({
                        'product_id': product_id,
                        'product_name': product['name'],
                        'type': 'fast_moving',
                        'priority': 'info',
                        'message': f"High demand item: {monthly_sales} units sold in 30 days"
                    })
                
                # Dead stock
                if stock > 0 and monthly_sales == 0:
                    suggestions.append({
                        'product_id': product_id,
                        'product_name': product['name'],
                        'type': 'dead_stock',
                        'priority': 'low',
                        'message': "No sales in past 30 days. Consider promotion or discount."
                    })
            
            return suggestions
        except Exception as e:
            print(f"Error analyzing inventory: {e}")
            return []
    
    def get_sales_insights(self, orders_data):
        """Generate sales insights and trends"""
        try:
            if not orders_data:
                return {"message": "No data available"}
            
            df = pd.DataFrame(orders_data)
            df['order_date'] = pd.to_datetime(df['order_date'])
            
            insights = {
                'total_orders': len(df),
                'total_revenue': df['total_amount'].sum() if 'total_amount' in df.columns else 0,
                'average_order_value': df['total_amount'].mean() if 'total_amount' in df.columns else 0,
                'top_selling_products': [],
                'revenue_by_category': {},
                'monthly_trend': []
            }
            
            # Top selling products
            if 'product_name' in df.columns and 'quantity' in df.columns:
                top_products = df.groupby('product_name')['quantity'].sum().sort_values(ascending=False).head(5)
                insights['top_selling_products'] = [
                    {'product': prod, 'quantity': int(qty)} 
                    for prod, qty in top_products.items()
                ]
            
            # Revenue by category
            if 'category' in df.columns and 'total_amount' in df.columns:
                category_revenue = df.groupby('category')['total_amount'].sum()
                insights['revenue_by_category'] = {
                    cat: float(rev) for cat, rev in category_revenue.items()
                }
            
            # Monthly trend
            df['month'] = df['order_date'].dt.to_period('M')
            monthly_revenue = df.groupby('month')['total_amount'].sum() if 'total_amount' in df.columns else {}
            insights['monthly_trend'] = [
                {'month': str(month), 'revenue': float(revenue)}
                for month, revenue in monthly_revenue.items()
            ]
            
            return insights
        except Exception as e:
            print(f"Error generating insights: {e}")
            return {"error": str(e)}

# Global AI assistant instance
ai_assistant = TextileAIAssistant()

