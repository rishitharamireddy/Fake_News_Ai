#!/bin/bash

# 🚀 Fake News Detection - Quick Setup Script
# Run this script to automatically set up and start the project!

echo "🔍 Fake News Detection - Quick Setup"
echo "====================================="

# Check if Python is installed
echo "📋 Checking Python installation..."
if command -v python3 &> /dev/null; then
    PYTHON_CMD="python3"
    echo "✅ Python3 found: $(python3 --version)"
elif command -v python &> /dev/null; then
    PYTHON_CMD="python"
    echo "✅ Python found: $(python --version)"
else
    echo "❌ Python not found! Please install Python 3.7+ first."
    echo "   Download from: https://www.python.org/downloads/"
    exit 1
fi

# Install required packages
echo ""
echo "📦 Installing required packages..."
echo "   This may take a few minutes..."
$PYTHON_CMD -m pip install streamlit pandas numpy scikit-learn joblib

if [ $? -eq 0 ]; then
    echo "✅ All packages installed successfully!"
else
    echo "❌ Package installation failed. Please run manually:"
    echo "   pip install streamlit pandas numpy scikit-learn joblib"
    exit 1
fi

# Check if model files exist
echo ""
echo "🔍 Checking model files..."
if [ -f "lr_model.jb" ] && [ -f "vectorizer.jb" ]; then
    echo "✅ Model files found!"
else
    echo "❌ Model files missing! Make sure lr_model.jb and vectorizer.jb are in the project folder."
    exit 1
fi

# Start the application
echo ""
echo "🚀 Starting Fake News Detection App..."
echo "   The app will open automatically in your browser!"
echo "   URL: http://localhost:8501"
echo ""
echo "🎯 To stop the app, press Ctrl+C in this terminal"
echo ""

$PYTHON_CMD -m streamlit run app.py