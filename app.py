from flask import Flask, render_template, request, jsonify, redirect, url_for, session
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime, timedelta
import os
from collections import defaultdict
import json

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-change-in-production'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///finance_tracker.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

# Database Models
class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(120), nullable=False)
    transactions = db.relationship('Transaction', backref='user', lazy=True, cascade='all, delete-orphan')

class Category(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    color = db.Column(db.String(7), default='#3498db')  # Hex color
    transactions = db.relationship('Transaction', backref='category', lazy=True)

class Transaction(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    category_id = db.Column(db.Integer, db.ForeignKey('category.id'), nullable=False)
    amount = db.Column(db.Float, nullable=False)
    description = db.Column(db.String(200))
    transaction_type = db.Column(db.String(10), nullable=False)  # 'income' or 'expense'
    date = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)

@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))

# Routes
@app.route('/')
def index():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    return render_template('index.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        data = request.get_json()
        username = data.get('username')
        email = data.get('email')
        password = data.get('password')
        
        existing_user = db.session.execute(db.select(User).filter_by(username=username)).scalar_one_or_none()
        if existing_user:
            return jsonify({'error': 'Username already exists'}), 400
        existing_email = db.session.execute(db.select(User).filter_by(email=email)).scalar_one_or_none()
        if existing_email:
            return jsonify({'error': 'Email already exists'}), 400
        
        user = User(
            username=username,
            email=email,
            password_hash=generate_password_hash(password)
        )
        db.session.add(user)
        db.session.commit()
        
        login_user(user)
        return jsonify({'success': True, 'redirect': url_for('dashboard')})
    
    return render_template('auth.html', mode='register')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        data = request.get_json()
        username = data.get('username')
        password = data.get('password')
        
        user = db.session.execute(db.select(User).filter_by(username=username)).scalar_one_or_none()
        
        if user and check_password_hash(user.password_hash, password):
            login_user(user)
            return jsonify({'success': True, 'redirect': url_for('dashboard')})
        else:
            return jsonify({'error': 'Invalid username or password'}), 400
    
    return render_template('auth.html', mode='login')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('index'))

@app.route('/dashboard')
@login_required
def dashboard():
    return render_template('dashboard.html')

@app.route('/api/transactions', methods=['GET', 'POST'])
@login_required
def transactions():
    if request.method == 'GET':
        transactions = db.session.execute(
            db.select(Transaction).filter_by(user_id=current_user.id).order_by(Transaction.date.desc())
        ).scalars().all()
        return jsonify([{
            'id': t.id,
            'amount': t.amount,
            'description': t.description,
            'transaction_type': t.transaction_type,
            'date': t.date.isoformat(),
            'category': {
                'id': t.category.id,
                'name': t.category.name,
                'color': t.category.color
            }
        } for t in transactions])
    
    elif request.method == 'POST':
        data = request.get_json()
        transaction = Transaction(
            user_id=current_user.id,
            category_id=int(data['category_id']),
            amount=float(data['amount']),
            description=data['description'],
            transaction_type=data['transaction_type'],
            date=datetime.fromisoformat(data['date']) if data.get('date') else datetime.utcnow()
        )
        db.session.add(transaction)
        db.session.commit()
        
        return jsonify({
            'id': transaction.id,
            'amount': transaction.amount,
            'description': transaction.description,
            'transaction_type': transaction.transaction_type,
            'date': transaction.date.isoformat(),
            'category': {
                'id': transaction.category.id,
                'name': transaction.category.name,
                'color': transaction.category.color
            }
        })

@app.route('/api/transactions/<int:transaction_id>', methods=['PUT', 'DELETE'])
@login_required
def transaction_detail(transaction_id):
    statement = db.select(Transaction).filter_by(id=transaction_id, user_id=current_user.id)
    transaction = db.first_or_404(statement)
    
    if request.method == 'PUT':
        data = request.get_json()
        transaction.category_id = data['category_id']
        transaction.amount = float(data['amount'])
        transaction.description = data['description']
        transaction.transaction_type = data['transaction_type']
        transaction.date = datetime.fromisoformat(data['date']) if data.get('date') else transaction.date
        
        db.session.commit()
        
        return jsonify({
            'id': transaction.id,
            'amount': transaction.amount,
            'description': transaction.description,
            'transaction_type': transaction.transaction_type,
            'date': transaction.date.isoformat(),
            'category': {
                'id': transaction.category.id,
                'name': transaction.category.name,
                'color': transaction.category.color
            }
        })
    
    elif request.method == 'DELETE':
        db.session.delete(transaction)
        db.session.commit()
        return jsonify({'success': True})

@app.route('/api/categories')
@login_required
def categories():
    categories = db.session.execute(db.select(Category)).scalars().all()
    return jsonify([{
        'id': c.id,
        'name': c.name,
        'color': c.color
    } for c in categories])

@app.route('/api/analytics')
@login_required
def analytics():
    # Get transactions from the last 12 months
    twelve_months_ago = datetime.utcnow() - timedelta(days=365)
    transactions = db.session.execute(
        db.select(Transaction)
        .filter_by(user_id=current_user.id)
        .filter(Transaction.date >= twelve_months_ago)
    ).scalars().all()
    
    # Monthly spending data
    monthly_data = defaultdict(lambda: {'income': 0, 'expenses': 0})
    for t in transactions:
        month_key = t.date.strftime('%Y-%m')
        if t.transaction_type == 'income':
            monthly_data[month_key]['income'] += t.amount
        else:
            monthly_data[month_key]['expenses'] += t.amount
    
    # Category breakdown
    category_data = defaultdict(float)
    for t in transactions:
        if t.transaction_type == 'expense':
            category_data[t.category.name] += t.amount
    
    # Recent transactions summary
    total_income = sum(t.amount for t in transactions if t.transaction_type == 'income')
    total_expenses = sum(t.amount for t in transactions if t.transaction_type == 'expense')
    
    return jsonify({
        'monthly_data': dict(monthly_data),
        'category_data': dict(category_data),
        'total_income': total_income,
        'total_expenses': total_expenses,
        'net_income': total_income - total_expenses
    })

def init_default_categories():
    """Initialize default categories if none exist"""
    if db.session.scalar(db.select(db.func.count()).select_from(Category)) == 0:
        default_categories = [
            {'name': 'Food & Dining', 'color': '#e74c3c'},
            {'name': 'Transportation', 'color': '#3498db'},
            {'name': 'Bills & Utilities', 'color': '#f39c12'},
            {'name': 'Entertainment', 'color': '#9b59b6'},
            {'name': 'Shopping', 'color': '#1abc9c'},
            {'name': 'Healthcare', 'color': '#e67e22'},
            {'name': 'Education', 'color': '#34495e'},
            {'name': 'Salary', 'color': '#27ae60'},
            {'name': 'Freelance', 'color': '#2ecc71'},
            {'name': 'Investment', 'color': '#16a085'},
            {'name': 'Other', 'color': '#95a5a6'}
        ]
        
        for cat in default_categories:
            category = Category(name=cat['name'], color=cat['color'])
            db.session.add(category)
        
        db.session.commit()

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        init_default_categories()
    app.run(debug=True)
