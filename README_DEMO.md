# Student Performance Predictor - Web Demo

This is a web application demo for the Student Performance EDA project.

## Features
- 🎯 Predict student GPA based on demographic and academic factors
- 📊 Classify students as High Performers (A/B) or Average/Low Performers (C/D/F)
- 🎨 Beautiful, responsive user interface
- ⚡ Real-time predictions using trained ML models

## Setup Instructions

### 1. Run the model saving cell in the notebook
Execute the last cell in `EDA_Project.ipynb` to save the trained models to the `models/` directory.

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the Flask application
```bash
python app.py
```

### 4. Open your browser
Navigate to: `http://localhost:5000`

## How It Works

1. **Input**: User enters student information through the web form
2. **Processing**: Data is sent to the Flask backend
3. **Prediction**: Models predict GPA and performance classification
4. **Display**: Results are shown in a beautiful, animated interface

## Models Used

- **Linear Regression**: Predicts exact GPA (R² = 0.95)
- **Random Forest Classifier**: Classifies performance level (Accuracy = 90%+)

## Project Structure
```
├── app.py                  # Flask backend
├── templates/
│   └── index.html         # Frontend interface
├── models/                # Saved ML models
│   ├── gpa_model.pkl
│   ├── grade_classifier.pkl
│   ├── scaler.pkl
│   └── feature_info.pkl
├── requirements.txt       # Python dependencies
└── README_DEMO.md        # This file
```

## Demo Tips for Presentation

1. **High Performer Example**:
   - Study Time: 20 hours
   - Absences: 2
   - Parental Support: Very High
   - All activities: Yes

2. **Low Performer Example**:
   - Study Time: 3 hours
   - Absences: 25
   - Parental Support: None
   - All activities: No

3. **Average Performer Example**:
   - Study Time: 10 hours
   - Absences: 10
   - Parental Support: Moderate
   - Mix of activities

## Key Findings (from EDA)

✅ **Attendance is critical**: Strong negative correlation with absences
✅ **Study time matters**: Positive correlation with GPA
✅ **Parental support helps**: Significant association with grades
✅ **Activities help**: Well-rounded students perform better

---

**Note**: This is a demonstration project for educational purposes. The models are trained on the Kaggle Student Performance Dataset.
