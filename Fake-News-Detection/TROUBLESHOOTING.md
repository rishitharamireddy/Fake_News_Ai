# 🔧 TROUBLESHOOTING GUIDE

## Quick Solutions for Common Issues

### 🚨 "Command not found: streamlit" or "streamlit is not recognized"

**Solution:**
```bash
pip install streamlit
```
If that doesn't work, try:
```bash
pip3 install streamlit
```
Or:
```bash
python -m pip install streamlit
```

---

### 🚨 "Port 8501 is already in use" 

**Solution 1:** Use a different port
```bash
streamlit run app.py --server.port 8502
```
Then open: `http://localhost:8502`

**Solution 2:** Kill existing process
- **Windows:** Open Task Manager → Find "python.exe" → End task
- **Mac/Linux:** 
  ```bash
  lsof -ti:8501 | xargs kill -9
  ```

---

### 🚨 "Connection refused" in browser

**Solutions:**
1. Make sure the streamlit command is still running in terminal
2. Refresh your browser (F5)
3. Try a different browser
4. Check if you're using the correct URL: `http://localhost:8501`
5. Restart the app:
   - Stop: Press `Ctrl+C` in terminal
   - Start: Run `streamlit run app.py` again

---

### 🚨 "ModuleNotFoundError" or "No module named..."

**Solution:** Install missing packages
```bash
pip install streamlit pandas numpy scikit-learn joblib
```

If you're using conda:
```bash
conda install streamlit pandas numpy scikit-learn joblib
```

---

### 🚨 "Permission denied" errors

**Windows Solutions:**
1. Run Command Prompt as Administrator
2. Or use PowerShell as Administrator

**Mac/Linux Solutions:**
```bash
sudo pip install streamlit pandas numpy scikit-learn joblib
```

---

### 🚨 sklearn Version Warnings

**These warnings are NORMAL and don't break the app:**
```
InconsistentVersionWarning: Trying to unpickle estimator...
```

**Why this happens:**
- Models were trained with sklearn 1.0.2
- Your system has sklearn 1.7.2+
- The app still works perfectly!

**To hide warnings (optional):**
```bash
export PYTHONWARNINGS="ignore::UserWarning"
streamlit run app.py
```

---

### 🚨 Python Version Issues

**Check your Python version:**
```bash
python --version
```

**Requirements:**
- Minimum: Python 3.7
- Recommended: Python 3.8+

**If you have multiple Python versions:**
```bash
python3 -m streamlit run app.py
```

---

### 🚨 App loads but gives errors when predicting

**Solutions:**
1. Check if model files exist:
   - `lr_model.jb` ✅
   - `vectorizer.jb` ✅

2. Re-download the repository if files are missing

3. Try a simple test:
   ```bash
   python test_model.py
   ```

---

### 🚨 Firewall/Antivirus Blocking

**Windows:**
1. Windows Defender → Allow app through firewall
2. Add Python to exceptions

**Mac:**
1. System Preferences → Security → Allow Python

---

### 🚨 Still Having Issues?

**Step-by-step debug:**

1. **Test Python:**
   ```bash
   python --version
   ```

2. **Test pip:**
   ```bash
   pip --version
   ```

3. **Test streamlit installation:**
   ```bash
   python -c "import streamlit; print('Streamlit works!')"
   ```

4. **Test model loading:**
   ```bash
   python -c "import joblib; print('Models can be loaded!')"
   ```

5. **Run basic test:**
   ```bash
   python test_model.py
   ```

---

## 📞 Emergency Commands

**Complete fresh installation:**
```bash
# Uninstall everything
pip uninstall streamlit pandas numpy scikit-learn joblib -y

# Reinstall everything
pip install streamlit pandas numpy scikit-learn joblib

# Test
streamlit run app.py
```

**Check what's installed:**
```bash
pip list | grep -E "(streamlit|pandas|numpy|scikit|joblib)"
```

---

## ✅ Success Checklist

Before running the app, make sure:
- [ ] Python 3.7+ installed
- [ ] All packages installed (`pip list` shows them)
- [ ] In correct directory (`ls` shows app.py)
- [ ] Model files present (lr_model.jb, vectorizer.jb)
- [ ] No other streamlit apps running
- [ ] Firewall allows Python

---

**🎯 If all else fails:** 
Try the automated setup scripts:
- **Windows:** Double-click `setup.bat`
- **Mac/Linux:** Run `bash setup.sh`