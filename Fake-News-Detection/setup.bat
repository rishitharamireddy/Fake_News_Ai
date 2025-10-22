@echo off
REM 🚀 Fake News Detection - Quick Setup Script for Windows
REM Double-click this file to automatically set up and start the project!

echo 🔍 Fake News Detection - Quick Setup
echo =====================================

REM Check if Python is installed
echo 📋 Checking Python installation...
python --version >nul 2>&1
if %errorlevel% equ 0 (
    echo ✅ Python found!
    python --version
) else (
    echo ❌ Python not found! Please install Python 3.7+ first.
    echo    Download from: https://www.python.org/downloads/
    pause
    exit /b 1
)

REM Install required packages
echo.
echo 📦 Installing required packages...
echo    This may take a few minutes...
python -m pip install streamlit pandas numpy scikit-learn joblib

if %errorlevel% equ 0 (
    echo ✅ All packages installed successfully!
) else (
    echo ❌ Package installation failed. Please run manually:
    echo    pip install streamlit pandas numpy scikit-learn joblib
    pause
    exit /b 1
)

REM Check if model files exist
echo.
echo 🔍 Checking model files...
if exist "lr_model.jb" (
    if exist "vectorizer.jb" (
        echo ✅ Model files found!
    ) else (
        echo ❌ vectorizer.jb missing!
        pause
        exit /b 1
    )
) else (
    echo ❌ lr_model.jb missing!
    pause
    exit /b 1
)

REM Start the application
echo.
echo 🚀 Starting Fake News Detection App...
echo    The app will open automatically in your browser!
echo    URL: http://localhost:8501
echo.
echo 🎯 To stop the app, close this window or press Ctrl+C
echo.

python -m streamlit run app.py

pause