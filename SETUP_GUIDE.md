# Finance Tracker App - Complete Setup Guide

## 🚀 Quick Start (5 minutes)

### Step 1: Install Python
**Windows Users:**
1. Go to https://www.python.org/downloads/
2. Download Python 3.7 or newer
3. **IMPORTANT**: During installation, check "Add Python to PATH"
4. Verify installation by opening Command Prompt and typing: `python --version`

**Mac Users:**
```bash
# Using Homebrew (recommended)
brew install python3

# Or download from python.org
```

**Linux Users:**
```bash
# Ubuntu/Debian
sudo apt update && sudo apt install python3 python3-pip

# CentOS/RHEL
sudo yum install python3 python3-pip
```

### Step 2: Run the Application
1. Open Command Prompt/Terminal in the project folder
2. Run the startup script:
   ```bash
   python run.py
   ```
   *This will automatically install dependencies and start the app*

3. Open your browser to: **http://localhost:5000**

### Step 3: Create Your Account
1. Click "Get Started" 
2. Fill in your details and create an account
3. Start tracking your finances!

---

## 📋 Manual Installation (Alternative)

If the quick start doesn't work, follow these detailed steps:

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Start the Application
```bash
python app.py
```

### 3. Access the App
Open your browser to: http://localhost:5000

---

## 🎯 Features Overview

### 🔐 **Secure Authentication**
- User registration and login
- Password encryption with bcrypt
- Session management

### 💰 **Transaction Management**
- Add income and expense records
- Edit existing transactions
- Delete unwanted entries
- Real-time updates

### 🏷️ **Smart Categorization**
**Pre-configured Categories:**
- **Expenses**: Food & Dining, Transportation, Bills & Utilities, Entertainment, Shopping, Healthcare, Education, Other
- **Income**: Salary, Freelance, Investment

### 📊 **Interactive Analytics**
- **Monthly Overview**: Bar chart showing income vs expenses trends
- **Category Breakdown**: Pie chart of spending by category  
- **Summary Cards**: Real-time totals and net balance
- **Filtering**: View transactions by type or category

### 📱 **Responsive Design**
- Works on desktop, tablet, and mobile
- Modern, intuitive interface
- Smooth animations and transitions

---

## 🛠️ Troubleshooting

### Python Not Found
**Error**: `Python was not found` or `command not found`

**Solution**:
1. Reinstall Python from https://python.org
2. **Check "Add Python to PATH" during installation**
3. Restart your command prompt/terminal
4. Verify with: `python --version`

### Port Already in Use
**Error**: `Address already in use`

**Solution**:
1. Stop any running Flask apps (Ctrl+C)
2. Or change the port in `app.py`: 
   ```python
   app.run(debug=True, port=5001)  # Use port 5001 instead
   ```

### Module Not Found
**Error**: `ModuleNotFoundError: No module named 'flask'`

**Solution**:
```bash
pip install -r requirements.txt
```

### Database Issues
**Error**: Database-related errors

**Solution**:
1. Delete `finance_tracker.db` file (if it exists)
2. Restart the application (it will recreate the database)

### Browser Issues
**Error**: Charts not loading or JavaScript errors

**Solution**:
1. Check internet connection (Chart.js loads from CDN)
2. Try a different browser (Chrome, Firefox, Safari, Edge)
3. Clear browser cache

---

## 📁 Project Structure

```
finance-tracker/
├── 📄 app.py              # Main Flask application
├── 📄 run.py              # Easy startup script  
├── 📄 test_app.py         # Test suite
├── 📄 requirements.txt    # Dependencies
├── 📄 README.md          # Documentation
├── 📄 SETUP_GUIDE.md     # This file
├── 📁 templates/         # HTML templates
│   ├── base.html         # Base layout
│   ├── index.html        # Landing page
│   ├── auth.html         # Login/Register
│   └── dashboard.html    # Main dashboard
└── 📁 static/           # CSS & JavaScript
    ├── css/style.css    # All styles
    ├── js/main.js       # Utilities
    └── js/dashboard.js  # Dashboard logic
```

---

## 🔧 Advanced Configuration

### Database Configuration
Default: SQLite (no setup required)

For PostgreSQL or MySQL:
1. Update `SQLALCHEMY_DATABASE_URI` in `app.py`
2. Install database drivers: `pip install psycopg2` or `pip install pymysql`

### Security Settings
For production deployment:
1. Change `SECRET_KEY` in `app.py` to a random string
2. Set environment variables for sensitive data
3. Use HTTPS
4. Set `debug=False`

### Customization
- **Categories**: Modify the `init_default_categories()` function in `app.py`
- **Colors**: Update category colors in the database or code
- **Styling**: Edit `static/css/style.css`

---

## 🎉 You're Ready!

Once everything is set up:

1. **Add your first transaction** - Click "Add Transaction"
2. **Explore the dashboard** - View your spending patterns
3. **Use filters** - Find specific transactions quickly
4. **Check analytics** - See where your money goes

### Sample Data Ideas
Try adding these sample transactions to see the app in action:
- Income: Salary ($3000), Freelance ($500)
- Expenses: Groceries ($200), Gas ($80), Netflix ($15), Coffee ($25)

---

## 💡 Tips for Best Results

1. **Regular Updates**: Add transactions daily for accurate tracking
2. **Proper Categories**: Choose the most specific category available
3. **Descriptions**: Add brief descriptions for better record keeping
4. **Review Monthly**: Check your analytics regularly to spot trends

---

## 🆘 Still Need Help?

1. **Check the main README.md** for additional information
2. **Run the test script**: `python test_app.py` to verify setup
3. **Check browser console** for JavaScript errors (F12 → Console)

---

**Happy tracking! 🎯💰**
