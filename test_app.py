#!/usr/bin/env python3
"""
Simple test script for Finance Tracker App
"""

import sys
import os
import tempfile
import sqlite3

def test_imports():
    """Test that all required modules can be imported"""
    print("Testing imports...")
    try:
        import flask
        import flask_sqlalchemy
        import flask_login
        import werkzeug
        print("✓ All Flask modules imported successfully")
        return True
    except ImportError as e:
        print(f"✗ Import error: {e}")
        return False

def test_app_creation():
    """Test that the Flask app can be created"""
    print("Testing app creation...")
    try:
        # Temporarily redirect stdout to suppress Flask startup messages
        sys.path.insert(0, os.getcwd())
        from app import app, db
        
        # Test app configuration
        assert app.config['SECRET_KEY'] is not None
        assert 'sqlite' in app.config['SQLALCHEMY_DATABASE_URI'].lower()
        
        print("✓ Flask app created successfully")
        return True
    except Exception as e:
        print(f"✗ App creation error: {e}")
        return False

def test_database_models():
    """Test database models"""
    print("Testing database models...")
    try:
        from app import User, Category, Transaction
        
        # Check that models have required attributes
        user_attrs = ['id', 'username', 'email', 'password_hash']
        category_attrs = ['id', 'name', 'color']
        transaction_attrs = ['id', 'user_id', 'category_id', 'amount', 'transaction_type', 'date']
        
        for attr in user_attrs:
            assert hasattr(User, attr), f"User missing attribute: {attr}"
        
        for attr in category_attrs:
            assert hasattr(Category, attr), f"Category missing attribute: {attr}"
            
        for attr in transaction_attrs:
            assert hasattr(Transaction, attr), f"Transaction missing attribute: {attr}"
        
        print("✓ Database models are properly defined")
        return True
    except Exception as e:
        print(f"✗ Database model error: {e}")
        return False

def test_routes():
    """Test that routes are properly defined"""
    print("Testing routes...")
    try:
        from app import app
        
        # Get all routes
        routes = []
        for rule in app.url_map.iter_rules():
            routes.append(rule.rule)
        
        required_routes = ['/', '/login', '/register', '/dashboard', '/api/transactions', '/api/categories']
        
        for route in required_routes:
            assert route in routes, f"Missing route: {route}"
        
        print("✓ All required routes are defined")
        return True
    except Exception as e:
        print(f"✗ Routes error: {e}")
        return False

def test_static_files():
    """Test that static files exist"""
    print("Testing static files...")
    try:
        required_files = [
            'static/css/style.css',
            'static/js/main.js',
            'static/js/dashboard.js'
        ]
        
        for file_path in required_files:
            assert os.path.exists(file_path), f"Missing file: {file_path}"
        
        print("✓ All static files exist")
        return True
    except Exception as e:
        print(f"✗ Static files error: {e}")
        return False

def test_templates():
    """Test that templates exist"""
    print("Testing templates...")
    try:
        required_templates = [
            'templates/base.html',
            'templates/index.html',
            'templates/auth.html',
            'templates/dashboard.html'
        ]
        
        for template_path in required_templates:
            assert os.path.exists(template_path), f"Missing template: {template_path}"
        
        print("✓ All templates exist")
        return True
    except Exception as e:
        print(f"✗ Templates error: {e}")
        return False

def main():
    """Run all tests"""
    print("=" * 50)
    print("Finance Tracker App - Test Suite")
    print("=" * 50)
    
    tests = [
        test_imports,
        test_app_creation,
        test_database_models,
        test_routes,
        test_static_files,
        test_templates
    ]
    
    passed = 0
    failed = 0
    
    for test in tests:
        try:
            if test():
                passed += 1
            else:
                failed += 1
        except Exception as e:
            print(f"✗ Test failed with exception: {e}")
            failed += 1
        print()
    
    print("=" * 50)
    print(f"Test Results: {passed} passed, {failed} failed")
    print("=" * 50)
    
    if failed == 0:
        print("🎉 All tests passed! The application is ready to run.")
        print("\nTo start the application:")
        print("1. Run: python app.py")
        print("2. Open your browser to: http://localhost:5000")
    else:
        print("❌ Some tests failed. Please check the errors above.")
        return 1
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
