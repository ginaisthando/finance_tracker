#!/usr/bin/env python3
"""
Finance Tracker App - Startup Script
Run this script to start the application
"""

import os
import sys
import subprocess

def check_python_version():
    """Check if Python version is 3.7 or higher"""
    if sys.version_info < (3, 7):
        print("Error: Python 3.7 or higher is required")
        print(f"Current version: {sys.version}")
        sys.exit(1)

def install_dependencies():
    """Install required dependencies"""
    print("Installing dependencies...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("Dependencies installed successfully!")
    except subprocess.CalledProcessError:
        print("Error: Failed to install dependencies")
        print("Please run manually: pip install -r requirements.txt")
        sys.exit(1)

def main():
    """Main startup function"""
    print("=" * 50)
    print("Finance Tracker App")
    print("=" * 50)
    
    # Check Python version
    check_python_version()
    
    # Check if requirements.txt exists
    if not os.path.exists("requirements.txt"):
        print("Error: requirements.txt not found")
        sys.exit(1)
    
    # Check if app.py exists
    if not os.path.exists("app.py"):
        print("Error: app.py not found")
        sys.exit(1)
    
    # Install dependencies
    install_dependencies()
    
    print("\nStarting the application...")
    print("The app will be available at: http://localhost:5000")
    print("Press Ctrl+C to stop the server")
    print("-" * 50)
    
    # Import and run the Flask app
    try:
        from app import app
        app.run(debug=True, host='0.0.0.0', port=5000)
    except KeyboardInterrupt:
        print("\nApplication stopped.")
    except ImportError as e:
        print(f"Error importing app: {e}")
        print("Please ensure all dependencies are installed correctly")
        sys.exit(1)
    except Exception as e:
        print(f"Error starting application: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
