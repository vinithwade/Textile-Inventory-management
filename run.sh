#!/bin/bash

echo "=========================================="
echo "Textile Management System"
echo "=========================================="
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "Installing dependencies..."
pip install -q -r requirements.txt

# Check if database exists
if [ ! -f "textile_management.db" ]; then
    echo ""
    echo "Database not found. Initializing..."
    python init_db.py
fi

echo ""
echo "=========================================="
echo "Starting Textile Management System..."
echo "=========================================="
echo ""
echo "Access the application at: http://localhost:5000"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

# Run the application
python app.py

