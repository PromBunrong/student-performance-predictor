# 🌐 Deploy Your Student Performance Predictor

## 🎯 Best Options for Students (FREE)

### **Option 1: Render** ⭐ RECOMMENDED (Easiest)
**Time:** ~5 minutes | **Cost:** Free forever

### **Option 2: PythonAnywhere**
**Time:** ~10 minutes | **Cost:** Free (with limitations)

### **Option 3: Heroku**
**Time:** ~10 minutes | **Cost:** $5/month (no free tier anymore)

---

# 🚀 Option 1: Deploy to Render (EASIEST)

## Step 1: Prepare Your Code

✅ **Already done!** I've created:
- `Procfile` - tells Render how to run your app
- `runtime.txt` - specifies Python version
- Updated `requirements.txt` - added gunicorn (production server)
- Modified `app.py` - configured for deployment

## Step 2: Push to GitHub

### 2.1 Create GitHub Repository

1. Go to https://github.com/new
2. Name: `student-performance-predictor`
3. Keep it **Public** (required for free tier)
4. Click "Create repository"

### 2.2 Upload Your Code

```bash
cd "/Users/rong/Desktop/I5/EDA/Project with nan"

# Initialize git (if not already)
git init

# Add files (excluding venv and large files)
echo "venv/" >> .gitignore
echo "__pycache__/" >> .gitignore
echo "*.pyc" >> .gitignore
echo ".DS_Store" >> .gitignore
echo "*.ipynb_checkpoints" >> .gitignore

git add .
git commit -m "Initial commit - Student Performance Predictor"

# Connect to GitHub (replace YOUR-USERNAME)
git remote add origin https://github.com/YOUR-USERNAME/student-performance-predictor.git
git branch -M main
git push -u origin main
```

## Step 3: Deploy on Render

### 3.1 Sign Up for Render
1. Go to https://render.com
2. Click "Get Started for Free"
3. Sign up with GitHub

### 3.2 Create Web Service
1. Click "New +" → "Web Service"
2. Connect your GitHub repository: `student-performance-predictor`
3. Configure:
   - **Name:** `student-performance-predictor`
   - **Region:** Choose closest to you
   - **Branch:** `main`
   - **Runtime:** `Python 3`
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn app:app`
   - **Instance Type:** `Free`

4. Click "Create Web Service"

### 3.3 Wait for Deployment
- Takes 2-5 minutes
- Watch the logs for progress
- When you see "Your service is live", it's ready!

### 3.4 Get Your URL
Your app will be at: `https://student-performance-predictor.onrender.com`

✅ **Done! Share this URL with anyone!**

---

# 🐍 Option 2: Deploy to PythonAnywhere

## Step 1: Sign Up
1. Go to https://www.pythonanywhere.com
2. Click "Start running Python online for free"
3. Create a **Beginner** account (free)

## Step 2: Upload Files

### 2.1 Open Files Tab
1. In PythonAnywhere dashboard, click "Files"
2. Create directory: `student_predictor`

### 2.2 Upload These Files:
- `app.py`
- `requirements.txt`
- `templates/index.html` (upload to `templates/` folder)
- All files from `models/` folder (upload to `models/` folder)

## Step 3: Setup Virtual Environment

Open "Bash console" and run:
```bash
cd student_predictor
python3.11 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Step 4: Configure Web App

1. Go to "Web" tab
2. Click "Add a new web app"
3. Choose "Manual configuration"
4. Select "Python 3.11"
5. Set source code: `/home/YOUR-USERNAME/student_predictor`
6. Set working directory: `/home/YOUR-USERNAME/student_predictor`

### Edit WSGI Configuration:
Click "WSGI configuration file" and replace everything with:

```python
import sys
path = '/home/YOUR-USERNAME/student_predictor'
if path not in sys.path:
    sys.path.append(path)

from app import app as application
```

7. Click "Reload" button

Your app will be at: `https://YOUR-USERNAME.pythonanywhere.com`

---

# 🎯 Quick Comparison

| Feature | Render | PythonAnywhere | Heroku |
|---------|--------|----------------|--------|
| **Price** | Free forever | Free (limited) | $5/month |
| **Setup Time** | 5 min | 10 min | 10 min |
| **Ease** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐ |
| **Custom Domain** | ✅ | ❌ (paid only) | ✅ |
| **Auto Deploy** | ✅ | ❌ | ✅ |
| **Best For** | Students, demos | Python projects | Professional |

---

# 🔧 Troubleshooting

## If deployment fails:

### Check models directory exists:
```bash
ls -la models/
```
Should show: `gpa_model.pkl`, `grade_classifier.pkl`, `scaler.pkl`, `feature_info.pkl`

### If models missing:
Run the last cell in your notebook to save models again.

### Check requirements.txt:
Make sure all packages are listed with versions.

### Check logs:
On Render: Click "Logs" to see errors
On PythonAnywhere: Check error log in Web tab

---

# 📱 Testing Your Deployed App

Once deployed, test with these values:

**High Performer:**
- Age: 17, Study: 20hrs, Absences: 2
- Expected: GPA ~3.8, Grade A

**Low Performer:**  
- Age: 16, Study: 3hrs, Absences: 25
- Expected: GPA ~1.2, Grade F

---

# 🎓 For Your Teacher Presentation

**Live Demo URL Examples:**
- Render: `https://student-performance-predictor.onrender.com`
- PythonAnywhere: `https://yourusername.pythonanywhere.com`

**What to say:**
> "I've deployed my machine learning model to the cloud. Anyone with the link can use it. This demonstrates how data science can create real-world applications that schools could actually use to identify at-risk students."

**Impressive points:**
✅ Deployed to production (not just local)
✅ Accessible from any device
✅ Uses industry-standard tools (Flask, gunicorn)
✅ Could scale to handle real school traffic

---

# 📊 Next Steps

1. **Choose deployment option** (Render recommended)
2. **Follow steps above**
3. **Test your deployed app**
4. **Share URL with teacher**

**Estimated total time: 5-15 minutes**

Good luck! 🚀
