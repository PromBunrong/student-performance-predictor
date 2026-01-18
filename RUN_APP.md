# 🚀 How to Run the App

## ✅ Virtual Environment Setup Complete!

Your project now has a proper virtual environment with all dependencies installed.

---

## Quick Start (Easiest Way)

```bash
./start_demo.sh
```

This script will:
- Activate the virtual environment automatically
- Install any missing dependencies
- Start the Flask server

Then open: **http://localhost:5000**

---

## Manual Way (Step by Step)

### 1. Activate Virtual Environment
```bash
cd "/Users/rong/Desktop/I5/EDA/Project with nan"
source venv/bin/activate
```

You'll see `(venv)` appear in your terminal prompt.

### 2. Run the App
```bash
python app.py
```

### 3. Open Browser
Go to: **http://localhost:5000**

### 4. Stop the Server
Press `Ctrl+C` in the terminal

### 5. Deactivate Virtual Environment (when done)
```bash
deactivate
```

---

## First Time Setup (Already Done!)

✅ Virtual environment created
✅ Dependencies installed:
- Flask 3.0.0
- pandas 2.3.1
- numpy 1.26.4
- scikit-learn 1.7.1

---

## Troubleshooting

### If you see "models not found"
Run the last cell in your notebook to save the models:
```python
# In notebook: Run the "Save Models for Deployment" section
```

### If port 5000 is busy
```bash
lsof -ti:5000 | xargs kill
./start_demo.sh
```

### To reinstall dependencies
```bash
source venv/bin/activate
pip install -r requirements.txt
```

---

## Project Structure

```
📁 Project with nan/
├── 🔧 venv/                    # Virtual environment (isolated Python)
├── 📊 EDA_Project.ipynb        # Your analysis
├── 🌐 app.py                   # Flask backend
├── 🎨 templates/index.html     # Frontend
├── 🤖 models/                  # Saved ML models
├── 📋 requirements.txt         # Dependencies
├── 🚀 start_demo.sh            # Easy startup script
└── 📖 DEMO_GUIDE.md            # Presentation tips
```

---

**You're all set! Run `./start_demo.sh` to start! 🎉**
