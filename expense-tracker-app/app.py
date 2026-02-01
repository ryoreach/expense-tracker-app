"""
Expense Tracker API - Flask Backend
Supports CRUD operations, filtering, and export functionality
"""

from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
from datetime import datetime, timedelta
import sqlite3
import json
import csv
import io
import os

app = Flask(__name__)
CORS(app)  # Enable CORS for frontend

# Database Configuration
DATABASE = 'expenses.db'

def get_db():
    """Get database connection"""
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Initialize the database"""
    conn = get_db()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            amount REAL NOT NULL,
            category TEXT NOT NULL,
            description TEXT NOT NULL,
            date TEXT NOT NULL,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.execute('''
        CREATE TABLE IF NOT EXISTS budgets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            category TEXT UNIQUE NOT NULL,
            amount REAL NOT NULL,
            period TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({'status': 'healthy', 'timestamp': datetime.now().isoformat()})

@app.route('/api/expenses', methods=['GET'])
def get_expenses():
    """Get all expenses with optional filtering"""
    conn = get_db()
    
    # Get query parameters
    period = request.args.get('period', 'all')
    category = request.args.get('category')
    start_date = request.args.get('start_date')
    end_date = request.args.get('end_date')
    
    query = "SELECT * FROM expenses WHERE 1=1"
    params = []
    
    # Apply date filters
    if period == 'today':
        query += " AND date(date) = date('now')"
    elif period == 'week':
        query += " AND date(date) >= date('now', '-7 days')"
    elif period == 'month':
        query += " AND date(date) >= date('now', '-1 month')"
    elif start_date and end_date:
        query += " AND date(date) BETWEEN ? AND ?"
        params.extend([start_date, end_date])
    
    # Apply category filter
    if category and category != 'all':
        query += " AND category = ?"
        params.append(category)
    
    query += " ORDER BY date DESC, created_at DESC"
    
    cursor = conn.execute(query, params)
    expenses = [dict(row) for row in cursor.fetchall()]
    conn.close()
    
    return jsonify(expenses)

@app.route('/api/expenses', methods=['POST'])
def create_expense():
    """Create a new expense"""
    data = request.get_json()
    
    # Validate required fields
    required_fields = ['amount', 'category', 'description', 'date']
    if not all(field in data for field in required_fields):
        return jsonify({'error': 'Missing required fields'}), 400
    
    if data['amount'] <= 0:
        return jsonify({'error': 'Amount must be greater than 0'}), 400
    
    conn = get_db()
    cursor = conn.execute(
        'INSERT INTO expenses (amount, category, description, date) VALUES (?, ?, ?, ?)',
        (data['amount'], data['category'], data['description'], data['date'])
    )
    conn.commit()
    
    expense_id = cursor.lastrowid
    cursor = conn.execute('SELECT * FROM expenses WHERE id = ?', (expense_id,))
    expense = dict(cursor.fetchone())
    conn.close()
    
    return jsonify(expense), 201

@app.route('/api/expenses/<int:expense_id>', methods=['PUT'])
def update_expense(expense_id):
    """Update an existing expense"""
    data = request.get_json()
    conn = get_db()
    
    # Check if expense exists
    cursor = conn.execute('SELECT * FROM expenses WHERE id = ?', (expense_id,))
    if not cursor.fetchone():
        conn.close()
        return jsonify({'error': 'Expense not found'}), 404
    
    # Update expense
    conn.execute(
        'UPDATE expenses SET amount = ?, category = ?, description = ?, date = ? WHERE id = ?',
        (data['amount'], data['category'], data['description'], data['date'], expense_id)
    )
    conn.commit()
    
    cursor = conn.execute('SELECT * FROM expenses WHERE id = ?', (expense_id,))
    expense = dict(cursor.fetchone())
    conn.close()
    
    return jsonify(expense)

@app.route('/api/expenses/<int:expense_id>', methods=['DELETE'])
def delete_expense(expense_id):
    """Delete an expense"""
    conn = get_db()
    
    # Check if expense exists
    cursor = conn.execute('SELECT * FROM expenses WHERE id = ?', (expense_id,))
    expense = cursor.fetchone()
    
    if not expense:
        conn.close()
        return jsonify({'error': 'Expense not found'}), 404
    
    conn.execute('DELETE FROM expenses WHERE id = ?', (expense_id,))
    conn.commit()
    conn.close()
    
    return jsonify({'message': 'Expense deleted successfully', 'id': expense_id})

@app.route('/api/statistics', methods=['GET'])
def get_statistics():
    """Get expense statistics"""
    conn = get_db()
    period = request.args.get('period', 'all')
    
    query = "SELECT * FROM expenses WHERE 1=1"
    
    if period == 'today':
        query += " AND date(date) = date('now')"
    elif period == 'week':
        query += " AND date(date) >= date('now', '-7 days')"
    elif period == 'month':
        query += " AND date(date) >= date('now', '-1 month')"
    
    cursor = conn.execute(query)
    expenses = cursor.fetchall()
    
    # Calculate statistics
    total = sum(exp['amount'] for exp in expenses)
    count = len(expenses)
    
    # Category breakdown
    category_totals = {}
    for exp in expenses:
        cat = exp['category']
        category_totals[cat] = category_totals.get(cat, 0) + exp['amount']
    
    # Top category
    top_category = max(category_totals.items(), key=lambda x: x[1])[0] if category_totals else None
    
    # Average per day
    if period == 'today':
        avg_per_day = total
    elif period == 'week':
        avg_per_day = total / 7
    elif period == 'month':
        avg_per_day = total / 30
    else:
        # Calculate days since first expense
        if expenses:
            first_date = min(datetime.fromisoformat(exp['date']) for exp in expenses)
            days = max(1, (datetime.now() - first_date).days)
            avg_per_day = total / days
        else:
            avg_per_day = 0
    
    conn.close()
    
    return jsonify({
        'total': total,
        'count': count,
        'top_category': top_category,
        'avg_per_day': avg_per_day,
        'category_breakdown': category_totals
    })

@app.route('/api/export/csv', methods=['GET'])
def export_csv():
    """Export expenses to CSV"""
    conn = get_db()
    period = request.args.get('period', 'all')
    
    query = "SELECT * FROM expenses WHERE 1=1"
    
    if period == 'today':
        query += " AND date(date) = date('now')"
    elif period == 'week':
        query += " AND date(date) >= date('now', '-7 days')"
    elif period == 'month':
        query += " AND date(date) >= date('now', '-1 month')"
    
    query += " ORDER BY date DESC"
    
    cursor = conn.execute(query)
    expenses = cursor.fetchall()
    conn.close()
    
    # Create CSV
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(['ID', 'Date', 'Category', 'Description', 'Amount'])
    
    for exp in expenses:
        writer.writerow([exp['id'], exp['date'], exp['category'], exp['description'], exp['amount']])
    
    # Convert to bytes
    output.seek(0)
    return send_file(
        io.BytesIO(output.getvalue().encode()),
        mimetype='text/csv',
        as_attachment=True,
        download_name=f'expenses_{period}_{datetime.now().strftime("%Y%m%d")}.csv'
    )

@app.route('/api/export/json', methods=['GET'])
def export_json():
    """Export expenses to JSON"""
    conn = get_db()
    period = request.args.get('period', 'all')
    
    query = "SELECT * FROM expenses WHERE 1=1"
    
    if period == 'today':
        query += " AND date(date) = date('now')"
    elif period == 'week':
        query += " AND date(date) >= date('now', '-7 days')"
    elif period == 'month':
        query += " AND date(date) >= date('now', '-1 month')"
    
    query += " ORDER BY date DESC"
    
    cursor = conn.execute(query)
    expenses = [dict(row) for row in cursor.fetchall()]
    conn.close()
    
    return send_file(
        io.BytesIO(json.dumps(expenses, indent=2).encode()),
        mimetype='application/json',
        as_attachment=True,
        download_name=f'expenses_{period}_{datetime.now().strftime("%Y%m%d")}.json'
    )

@app.route('/api/budgets', methods=['GET'])
def get_budgets():
    """Get all budgets"""
    conn = get_db()
    cursor = conn.execute('SELECT * FROM budgets')
    budgets = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return jsonify(budgets)

@app.route('/api/budgets', methods=['POST'])
def create_budget():
    """Create or update a budget"""
    data = request.get_json()
    conn = get_db()
    
    # Check if budget exists for category
    cursor = conn.execute('SELECT * FROM budgets WHERE category = ?', (data['category'],))
    existing = cursor.fetchone()
    
    if existing:
        # Update existing budget
        conn.execute(
            'UPDATE budgets SET amount = ?, period = ? WHERE category = ?',
            (data['amount'], data['period'], data['category'])
        )
    else:
        # Create new budget
        conn.execute(
            'INSERT INTO budgets (category, amount, period) VALUES (?, ?, ?)',
            (data['category'], data['amount'], data['period'])
        )
    
    conn.commit()
    conn.close()
    
    return jsonify({'message': 'Budget saved successfully'}), 201

@app.route('/api/budgets/<int:budget_id>', methods=['DELETE'])
def delete_budget(budget_id):
    """Delete a budget"""
    conn = get_db()
    conn.execute('DELETE FROM budgets WHERE id = ?', (budget_id,))
    conn.commit()
    conn.close()
    
    return jsonify({'message': 'Budget deleted successfully'})

if __name__ == '__main__':
    # Initialize database
    init_db()
    
    # Run the app
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)
