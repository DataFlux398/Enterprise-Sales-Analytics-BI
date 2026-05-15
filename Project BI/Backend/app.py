"""
Enterprise Sales & Analytics BI - Flask Backend
Main Application Entry Point
"""

from flask import Flask, jsonify
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize Flask app
app = Flask(__name__)

# Configuration
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL', 'postgresql://user:password@localhost/sales_db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['JSON_SORT_KEYS'] = False
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')

# Enable CORS
CORS(app, resources={r"/api/*": {"origins": "*"}})

# Initialize database
db = SQLAlchemy(app)

# ============================================================================
# DATABASE MODELS
# ============================================================================

class User(db.Model):
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(50), default='user')
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'username': self.username,
            'email': self.email,
            'role': self.role,
            'is_active': self.is_active,
            'created_at': self.created_at.isoformat()
        }


class Customer(db.Model):
    __tablename__ = 'customers'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(120), unique=True)
    phone = db.Column(db.String(20))
    company = db.Column(db.String(120))
    industry = db.Column(db.String(100))
    region = db.Column(db.String(50))
    city = db.Column(db.String(100))
    country = db.Column(db.String(100))
    status = db.Column(db.String(50), default='active')
    lifetime_value = db.Column(db.Float, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'email': self.email,
            'phone': self.phone,
            'company': self.company,
            'industry': self.industry,
            'region': self.region,
            'city': self.city,
            'country': self.country,
            'status': self.status,
            'lifetime_value': self.lifetime_value,
            'created_at': self.created_at.isoformat()
        }


class Product(db.Model):
    __tablename__ = 'products'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False, unique=True)
    description = db.Column(db.Text)
    category = db.Column(db.String(100))
    price = db.Column(db.Float, nullable=False)
    cost = db.Column(db.Float)
    stock_quantity = db.Column(db.Integer, default=0)
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'category': self.category,
            'price': self.price,
            'cost': self.cost,
            'stock_quantity': self.stock_quantity,
            'is_active': self.is_active,
            'created_at': self.created_at.isoformat()
        }


class Sales(db.Model):
    __tablename__ = 'sales'
    
    id = db.Column(db.Integer, primary_key=True)
    customer_id = db.Column(db.Integer, db.ForeignKey('customers.id'), nullable=False)
    product_id = db.Column(db.Integer, db.ForeignKey('products.id'), nullable=False)
    sales_rep_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    quantity = db.Column(db.Integer, nullable=False)
    unit_price = db.Column(db.Float, nullable=False)
    total_amount = db.Column(db.Float, nullable=False)
    discount = db.Column(db.Float, default=0)
    final_amount = db.Column(db.Float, nullable=False)
    status = db.Column(db.String(50), default='completed')
    sale_date = db.Column(db.DateTime, default=datetime.utcnow)
    region = db.Column(db.String(50))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'customer_id': self.customer_id,
            'product_id': self.product_id,
            'sales_rep_id': self.sales_rep_id,
            'quantity': self.quantity,
            'unit_price': self.unit_price,
            'total_amount': self.total_amount,
            'discount': self.discount,
            'final_amount': self.final_amount,
            'status': self.status,
            'sale_date': self.sale_date.isoformat(),
            'region': self.region,
            'created_at': self.created_at.isoformat()
        }


class Target(db.Model):
    __tablename__ = 'targets'
    
    id = db.Column(db.Integer, primary_key=True)
    sales_rep_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    month = db.Column(db.String(7))  # YYYY-MM
    target_amount = db.Column(db.Float, nullable=False)
    achieved_amount = db.Column(db.Float, default=0)
    status = db.Column(db.String(50), default='in_progress')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        achievement_percentage = (self.achieved_amount / self.target_amount * 100) if self.target_amount > 0 else 0
        return {
            'id': self.id,
            'sales_rep_id': self.sales_rep_id,
            'month': self.month,
            'target_amount': self.target_amount,
            'achieved_amount': self.achieved_amount,
            'achievement_percentage': round(achievement_percentage, 2),
            'status': self.status,
            'created_at': self.created_at.isoformat()
        }


# ============================================================================
# API ROUTES
# ============================================================================

# Health Check
@app.route('/api/v1/health', methods=['GET'])
def health_check():
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.utcnow().isoformat(),
        'service': 'Enterprise Sales & Analytics BI'
    }), 200


# ============================================================================
# SALES ENDPOINTS
# ============================================================================

@app.route('/api/v1/sales/overview', methods=['GET'])
def sales_overview():
    """Get sales overview metrics"""
    try:
        total_sales = db.session.query(db.func.sum(Sales.final_amount)).scalar() or 0
        total_transactions = db.session.query(db.func.count(Sales.id)).scalar() or 0
        avg_transaction = total_sales / total_transactions if total_transactions > 0 else 0
        
        # Sales by region
        sales_by_region = db.session.query(
            Sales.region,
            db.func.sum(Sales.final_amount).label('total')
        ).group_by(Sales.region).all()
        
        return jsonify({
            'total_sales': float(total_sales),
            'total_transactions': total_transactions,
            'average_transaction': float(avg_transaction),
            'sales_by_region': [{'region': r[0], 'total': float(r[1])} for r in sales_by_region]
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/v1/sales', methods=['GET'])
def get_sales():
    """Get all sales records with pagination"""
    try:
        page = int(request.args.get('page', 1))
        per_page = int(request.args.get('per_page', 20))
        
        sales = Sales.query.paginate(page=page, per_page=per_page)
        
        return jsonify({
            'total': sales.total,
            'pages': sales.pages,
            'current_page': page,
            'data': [s.to_dict() for s in sales.items]
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/v1/sales/<int:sale_id>', methods=['GET'])
def get_sale(sale_id):
    """Get specific sale record"""
    try:
        sale = Sales.query.get(sale_id)
        if not sale:
            return jsonify({'error': 'Sale not found'}), 404
        return jsonify(sale.to_dict()), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


# ============================================================================
# CUSTOMER ENDPOINTS
# ============================================================================

@app.route('/api/v1/customers', methods=['GET'])
def get_customers():
    """Get all customers"""
    try:
        page = int(request.args.get('page', 1))
        per_page = int(request.args.get('per_page', 20))
        
        customers = Customer.query.paginate(page=page, per_page=per_page)
        
        return jsonify({
            'total': customers.total,
            'pages': customers.pages,
            'current_page': page,
            'data': [c.to_dict() for c in customers.items]
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/v1/customers/<int:customer_id>', methods=['GET'])
def get_customer(customer_id):
    """Get specific customer"""
    try:
        customer = Customer.query.get(customer_id)
        if not customer:
            return jsonify({'error': 'Customer not found'}), 404
        return jsonify(customer.to_dict()), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


# ============================================================================
# PRODUCT ENDPOINTS
# ============================================================================

@app.route('/api/v1/products', methods=['GET'])
def get_products():
    """Get all products"""
    try:
        page = int(request.args.get('page', 1))
        per_page = int(request.args.get('per_page', 20))
        
        products = Product.query.paginate(page=page, per_page=per_page)
        
        return jsonify({
            'total': products.total,
            'pages': products.pages,
            'current_page': page,
            'data': [p.to_dict() for p in products.items]
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


# ============================================================================
# TARGET ENDPOINTS
# ============================================================================

@app.route('/api/v1/targets', methods=['GET'])
def get_targets():
    """Get all sales targets"""
    try:
        targets = Target.query.all()
        return jsonify({
            'total': len(targets),
            'data': [t.to_dict() for t in targets]
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


# ============================================================================
# ERROR HANDLERS
# ============================================================================

@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Resource not found'}), 404


@app.errorhandler(500)
def server_error(error):
    return jsonify({'error': 'Internal server error'}), 500


# ============================================================================
# MAIN
# ============================================================================

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    
    app.run(
        host='0.0.0.0',
        port=int(os.getenv('FLASK_PORT', 5000)),
        debug=os.getenv('FLASK_DEBUG', False)
    )
