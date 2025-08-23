# Finance Tracker App

![Python](https://img.shields.io/badge/Python-3.7+-blue?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-Backend-lightgrey?logo=flask)
![SQLite](https://img.shields.io/badge/Database-SQLite-blue?logo=sqlite&logoColor=white)
![Chart.js](https://img.shields.io/badge/Charts-Chart.js-orange?logo=chartdotjs&logoColor=white)
![Status](https://img.shields.io/badge/Status-Active-success)
![License](https://img.shields.io/badge/License-MIT-green)

![Repo Size](https://img.shields.io/github/repo-size/ginaisthando/finance-tracker)
![Last Commit](https://img.shields.io/github/last-commit/ginaisthando/finance-tracker)
![Open Issues](https://img.shields.io/github/issues/ginaisthando/finance-tracker)
![Stars](https://img.shields.io/github/stars/ginaisthando/finance-tracker?style=social)

A modern, responsive **web application** for tracking personal income and expenses with **interactive charts** and **secure authentication**.  

---

## Features

- 🔐 **Secure Authentication**: User registration and login system
- 💰 **Transaction Management**: Add, edit, and delete income/expense records
- 🏷️ **Categorization**: Organize expenses by categories (food, transport, bills, etc.)
- 📊 **Interactive Charts**: Visualize spending trends with monthly overview and category breakdown
- 📱 **Responsive Design**: Works seamlessly on desktop and mobile devices
- 🎨 **Modern UI**: Clean, intuitive interface with smooth animations

### Dashboard Overview
- Summary cards showing total income, expenses, and net balance
- Interactive charts for monthly trends and category breakdown
- Recent transactions list with filtering options

### Transaction Management
- Modal forms for adding and editing transactions
- Category selection with color coding
- Date picker and amount validation

## Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### Setup Instructions

1. **Clone or download the project files**
   ```bash
   # If using git:
   git clone <repository-url>
   cd finance-tracker
   
   # Or extract the downloaded files to a folder
   ```

2. **Install Python dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   python app.py
   ```

4. **Open your browser**
   Navigate to: `http://localhost:5000`

## Usage

### Getting Started

1. **Create an Account**
   - Click "Get Started" on the landing page
   - Fill in your username, email, and password
   - Click "Create Account"

2. **Add Your First Transaction**
   - Click the "Add Transaction" button
   - Select transaction type (Income or Expense)
   - Enter the amount and select a category
   - Add an optional description
   - Choose the date and save

3. **View Your Analytics**
   - The dashboard automatically updates with your data
   - View monthly trends in the bar chart
   - See expense breakdown by category in the pie chart
   - Monitor your summary cards for quick insights

### Features Guide

#### Transaction Management
- **Add**: Click "Add Transaction" to create new records
- **Edit**: Click the edit icon (pencil) on any transaction
- **Delete**: Click the delete icon (trash) and confirm removal
- **Filter**: Use the dropdown filters to view specific types or categories

#### Categories
The app comes with pre-configured categories:
- **Expenses**: Food & Dining, Transportation, Bills & Utilities, Entertainment, Shopping, Healthcare, Education, Other
- **Income**: Salary, Freelance, Investment

#### Charts and Analytics
- **Monthly Overview**: Bar chart showing income vs expenses over the last 6 months
- **Category Breakdown**: Doughnut chart showing expense distribution by category
- **Summary Cards**: Real-time totals for income, expenses, and net balance

## Project Structure

```
finance-tracker/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── templates/            # HTML templates
│   ├── base.html         # Base template
│   ├── index.html        # Landing page
│   ├── auth.html         # Login/Register page
│   └── dashboard.html    # Main dashboard
└── static/               # Static files
    ├── css/
    │   └── style.css     # Main stylesheet
    └── js/
        ├── main.js       # Utility functions
        └── dashboard.js  # Dashboard functionality
```

## Configuration

### Database
The app uses SQLite by default. To use a different database:

1. Update the `SQLALCHEMY_DATABASE_URI` in `app.py`
2. Install the appropriate database driver
3. The app will automatically create tables on first run

### Security
For production deployment:

1. Change the `SECRET_KEY` in `app.py` to a secure random string
2. Set `debug=False` in the `app.run()` call
3. Use environment variables for sensitive configuration

## API Endpoints

The app provides a RESTful API for transaction management:

- `GET /api/transactions` - Get user's transactions
- `POST /api/transactions` - Create new transaction
- `PUT /api/transactions/<id>` - Update transaction
- `DELETE /api/transactions/<id>` - Delete transaction
- `GET /api/categories` - Get all categories
- `GET /api/analytics` - Get analytics data

## Browser Compatibility

- Chrome 60+
- Firefox 55+
- Safari 12+
- Edge 79+

## Troubleshooting

### Common Issues

1. **Port already in use**
   - Change the port in `app.py`: `app.run(debug=True, port=5001)`

2. **Module not found errors**
   - Ensure all dependencies are installed: `pip install -r requirements.txt`

3. **Database errors**
   - Delete `finance_tracker.db` to reset the database
   - Restart the application to recreate tables

4. **JavaScript errors**
   - Check browser console for details
   - Ensure you have a stable internet connection (for Chart.js CDN)

## Support

If you encounter any issues or have questions:
1. Check the troubleshooting section above
2. Review the browser console for error messages
3. Ensure all dependencies are properly installed

---
