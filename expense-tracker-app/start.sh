#!/bin/bash

# Expense Tracker Pro - Quick Start Script
# This script helps you quickly set up and run the application

echo "╔════════════════════════════════════════╗"
echo "║   Expense Tracker Pro - Quick Start    ║"
echo "╚════════════════════════════════════════╝"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null
then
    echo "❌ Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

echo "✓ Python 3 found: $(python3 --version)"
echo ""

# Check if pip is installed
if ! command -v pip3 &> /dev/null
then
    echo "❌ pip is not installed. Please install pip."
    exit 1
fi

echo "✓ pip found"
echo ""

# Install dependencies
echo "📦 Installing dependencies..."
pip3 install -r requirements.txt

if [ $? -ne 0 ]; then
    echo "❌ Failed to install dependencies"
    exit 1
fi

echo "✓ Dependencies installed"
echo ""

# Initialize database
echo "🗄️  Initializing database..."
python3 -c "from app import init_db; init_db()"
echo "✓ Database initialized"
echo ""

# Start the server
echo "🚀 Starting Expense Tracker Pro..."
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "   Backend API: http://localhost:5000"
echo "   Frontend:    Open expense-tracker-app.html"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

# Start Flask app
python3 app.py
