from flask import Flask, render_template, request, jsonify
import pickle
import numpy as np
import pandas as pd
import os

app = Flask(__name__)

# Load models
models_dir = 'models'
with open(f'{models_dir}/gpa_model.pkl', 'rb') as f:
    gpa_model = pickle.load(f)

with open(f'{models_dir}/grade_classifier.pkl', 'rb') as f:
    grade_classifier = pickle.load(f)

with open(f'{models_dir}/feature_info.pkl', 'rb') as f:
    feature_info = pickle.load(f)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Get form data
        data = request.json
        
        # Extract numerical features
        numerical_data = {
            'Age': int(data['age']),
            'StudyTimeWeekly': float(data['study_time']),
            'Absences': int(data['absences'])
        }
        
        # Extract categorical features
        categorical_data = {
            'Gender': data['gender'],
            'Ethnicity': data['ethnicity'],
            'ParentalEducation': data['parental_education'],
            'Tutoring': data['tutoring'],
            'ParentalSupport': data['parental_support'],
            'Extracurricular': data['extracurricular'],
            'Sports': data['sports'],
            'Music': data['music'],
            'Volunteering': data['volunteering']
        }
        
        # Create dataframe
        df_input = pd.DataFrame([{**numerical_data, **categorical_data}])
        
        # One-hot encode categorical features (same as training)
        df_encoded = pd.get_dummies(df_input[list(categorical_data.keys())], drop_first=True)
        
        # Combine features in correct order
        X_input = pd.concat([df_input[list(numerical_data.keys())], df_encoded], axis=1)
        
        # Ensure all training features are present
        for col in feature_info['all_features']:
            if col not in X_input.columns:
                X_input[col] = 0
        
        # Reorder columns to match training data
        X_input = X_input[feature_info['all_features']]
        
        # Make predictions
        predicted_gpa = float(gpa_model.predict(X_input)[0])
        predicted_grade_prob = float(grade_classifier.predict_proba(X_input)[0][1])
        predicted_grade_class = "High Performer (A/B)" if grade_classifier.predict(X_input)[0] == 1 else "Average/Low Performer (C/D/F)"
        
        # Determine grade letter based on GPA
        if predicted_gpa >= 3.5:
            grade_letter = "A"
        elif predicted_gpa >= 3.0:
            grade_letter = "B"
        elif predicted_gpa >= 2.5:
            grade_letter = "C"
        elif predicted_gpa >= 2.0:
            grade_letter = "D"
        else:
            grade_letter = "F"
        
        return jsonify({
            'success': True,
            'predicted_gpa': round(predicted_gpa, 2),
            'grade_letter': grade_letter,
            'predicted_class': predicted_grade_class,
            'high_performer_probability': round(predicted_grade_prob * 100, 1)
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        })

if __name__ == '__main__':
    # Get port from environment variable (for deployment) or default to 5000
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
