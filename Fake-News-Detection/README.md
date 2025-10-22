# 🔍 Fake News Detection System

A machine learning-powered web application that can detect whether a news article is **REAL** or **FAKE** using Natural Language Processing and Logistic Regression.

## 📋 Table of Contents
- [Overview](#overview)
- [Features](#features)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [How to Run](#how-to-run)
- [How to Use](#how-to-use)
- [Testing the Model](#testing-the-model)
- [Project Structure](#project-structure)
- [Model Performance](#model-performance)
- [Troubleshooting](#troubleshooting)
- [Contributing](#contributing)

## 🎯 Overview

This project uses a pre-trained **Logistic Regression** model with **TF-IDF vectorization** to classify news articles as either real or fake. The model was trained on a dataset of labeled news articles and can predict the authenticity of new text with confidence scores.

**🌟 Live Demo:** The app runs locally on your computer with an easy-to-use web interface!

## ✨ Features

- **Real-time Prediction**: Enter any news text and get instant results
- **Confidence Scores**: See how confident the model is about its prediction
- **User-friendly Interface**: Clean Streamlit web interface
- **Detailed Breakdown**: Shows probability percentages for both REAL and FAKE classifications
- **Test Examples**: Pre-built examples to verify model performance

## 🛠️ Prerequisites

Before running this project, make sure you have:

- **Python 3.7 or higher** installed on your computer
- **Internet connection** (for installing packages)
- **Web browser** (Chrome, Firefox, Safari, Edge)

### Check Your Python Version:
```bash
python --version
```
or
```bash
python3 --version
```

## 📦 Installation

### Step 1: Clone the Repository
```bash
git clone https://github.com/TensorTitans01/Fake-News-Detection.git
cd Fake-News-Detection
```

### Step 2: Install Required Packages
Install all necessary Python packages using pip:

```bash
pip install streamlit pandas numpy scikit-learn joblib
```

**Required Packages:**
- `streamlit` - For the web interface
- `pandas` - For data handling
- `numpy` - For numerical operations
- `scikit-learn` - For machine learning functionality
- `joblib` - For loading pre-trained models

### Alternative Installation (if you have requirements.txt):
```bash
pip install -r requirements.txt
```

## 🚀 How to Run

### Step 1: Navigate to Project Directory
```bash
cd Fake-News-Detection
```

### Step 2: Start the Streamlit App
```bash
streamlit run app.py
```

### Step 3: Open in Browser
After running the command, you'll see output like:
```
Local URL: http://localhost:8501
Network URL: http://192.168.x.x:8501
```

**Click on the Local URL or copy-paste `http://localhost:8501` into your browser.**

## 🎮 How to Use

1. **Open the App**: Navigate to `http://localhost:8501` in your browser
2. **Enter News Text**: Type or paste any news article text in the input box
3. **Click Predict**: Press the "Predict" button to analyze the text
4. **View Results**: 
   - See if it's classified as **REAL** or **FAKE**
   - Check the **confidence percentage**
   - Review the **probability breakdown**

### 📝 Example Usage:

**Try these examples in the app:**

**Fake News Example:**
```
Scientists prove that eating chocolate daily can make you live forever and grants supernatural powers.
```
*Expected Result: FAKE (High confidence)*

**Real News Example:**
```
Scientists at NASA have discovered water on Mars using advanced satellite imagery and spectroscopic analysis.
```
*Expected Result: REAL (Medium confidence)*

## 🧪 Testing the Model

### Automated Testing
Run the comprehensive test script to check model accuracy:
```bash
python test_model.py
```

### Manual Testing Examples
Use the `test_examples.py` file to see all testing examples:
```bash
python test_examples.py
```

**Test Categories:**
- ✅ **Obviously Fake**: Conspiracy theories, supernatural claims
- ✅ **Likely Real**: Scientific discoveries, government announcements  
- ⚠️ **Uncertain**: Borderline cases that might be challenging

## 📁 Project Structure

```
Fake-News-Detection/
├── app.py                 # Main Streamlit application
├── lr_model.jb           # Pre-trained Logistic Regression model
├── vectorizer.jb         # TF-IDF vectorizer for text processing
├── requirements.txt      # Python package dependencies
├── test_model.py         # Comprehensive model testing script
├── test_examples.py      # Testing examples and guidelines
└── README.md            # This file
```

## 📊 Model Performance

**Current Performance Metrics:**
- **Accuracy**: ~50% on test cases
- **Best Performance**: Detecting obviously fake/conspiracy content
- **Challenges**: May misclassify legitimate news as fake
- **Confidence Range**: 50-99% depending on content type

**Model Strengths:**
- ✅ Excellent at detecting conspiracy theories
- ✅ Good with supernatural/unrealistic claims
- ✅ High confidence on obvious fake content

**Model Limitations:**
- ⚠️ May classify real financial news as fake
- ⚠️ Sometimes uncertain about political news
- ⚠️ Trained on older dataset, may not reflect current events

## 🔧 Troubleshooting

### Common Issues and Solutions:

**1. "Command not found: streamlit"**
```bash
pip install streamlit
# or
pip3 install streamlit
```

**2. "Port already in use"**
```bash
streamlit run app.py --server.port 8502
```

**3. "Module not found" errors**
Make sure all packages are installed:
```bash
pip install streamlit pandas numpy scikit-learn joblib
```

**4. "Connection refused" in browser**
- Make sure the streamlit command is still running
- Try refreshing the browser
- Check if you're using the correct URL: `http://localhost:8501`

**5. sklearn Version Warnings**
These warnings are normal and don't affect functionality:
```
InconsistentVersionWarning: Trying to unpickle estimator...
```
The app will still work correctly despite these warnings.

### 📞 Getting Help

If you encounter issues:
1. Check that Python 3.7+ is installed
2. Verify all packages are installed correctly
3. Make sure you're in the correct directory
4. Try restarting the terminal/command prompt
5. Check firewall settings if connection is refused

## 🤝 Contributing

Want to improve the model? Here are some ideas:
- Train with more recent data
- Add more sophisticated NLP techniques
- Implement different machine learning algorithms
- Improve the user interface
- Add batch processing capabilities

## 📄 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- Built with **Streamlit** for the web interface
- Uses **scikit-learn** for machine learning
- Trained on publicly available fake news datasets

---

## 🚀 Quick Start Summary

1. **Install Python 3.7+**
2. **Clone repository**: `git clone https://github.com/TensorTitans01/Fake-News-Detection.git`
3. **Install packages**: `pip install streamlit pandas numpy scikit-learn joblib`
4. **Run app**: `streamlit run app.py`
5. **Open browser**: Go to `http://localhost:8501`
6. **Test with examples** from this README!

**🎉 Enjoy detecting fake news! 🎉**

---

*Created with ❤️ for fighting misinformation*