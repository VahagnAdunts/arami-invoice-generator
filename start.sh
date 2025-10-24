#!/bin/bash

# ARAMI Invoice Generator Startup Script

echo "🚀 Starting ARAMI Invoice Generator..."

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "❌ Virtual environment not found. Please run setup first."
    exit 1
fi

# Activate virtual environment
source venv/bin/activate

# Check if dependencies are installed
if [ ! -f "venv/pyvenv.cfg" ]; then
    echo "📦 Installing dependencies..."
    pip install -r requirements.txt
fi

# Create static directory if it doesn't exist
mkdir -p static

echo "✅ Environment ready!"
echo "🌐 Starting web server..."
echo "📱 Open your browser and go to: http://localhost:5000"
echo "⏹️  Press Ctrl+C to stop the server"
echo ""

# Start the Flask application
python app.py
