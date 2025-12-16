import sqlite3
import numpy as np

def predict_disease(age, bmi, blood_pressure, sugar_level, cholesterol):
    """
    Predicts disease risk based on patient parameters using a rule-based ML approach.
    In production, this would use a trained scikit-learn model.
    """
    
    risk_score = 0
    
    # Age factor (20 points max)
    if age > 60:
        risk_score += 20
    elif age > 50:
        risk_score += 15
    elif age > 40:
        risk_score += 10
    elif age > 30:
        risk_score += 5
    
    # BMI factor (25 points max)
    if bmi > 30:
        risk_score += 25
    elif bmi > 27:
        risk_score += 20
    elif bmi > 25:
        risk_score += 15
    elif bmi > 23:
        risk_score += 10
    
    # Blood Pressure factor (20 points max)
    if blood_pressure > 140:
        risk_score += 20
    elif blood_pressure > 130:
        risk_score += 15
    elif blood_pressure > 120:
        risk_score += 10
    
    # Sugar Level factor (25 points max)
    if sugar_level > 140:
        risk_score += 25
    elif sugar_level > 126:
        risk_score += 20
    elif sugar_level > 110:
        risk_score += 15
    elif sugar_level > 100:
        risk_score += 10
    
    # Cholesterol factor (10 points max)
    if cholesterol > 240:
        risk_score += 10
    elif cholesterol > 200:
        risk_score += 7
    elif cholesterol > 180:
        risk_score += 5
    
    # Determine disease status
    has_disease = 1 if risk_score > 50 else 0
    
    # Calculate confidence (55-95%)
    confidence = min(95, 55 + risk_score * 0.4)
    
    # Prediction label
    prediction = 'High Risk' if has_disease else 'Low Risk'
    
    # Personalized Recommendations based on specific parameters
    recommendations = []
    specific_tests = []
    lifestyle_changes = []
    
    # Sugar Level Analysis
    if sugar_level > 140:
        specific_tests.append('🔬 Diabetes Checkup - HbA1c test recommended')
        recommendations.append('Consult an endocrinologist for diabetes management')
        lifestyle_changes.append('Reduce sugar and carbohydrate intake')
    elif sugar_level > 126:
        specific_tests.append('🔬 Pre-diabetes Screening - Fasting glucose test')
        lifestyle_changes.append('Monitor sugar intake and increase physical activity')
    elif sugar_level > 100:
        recommendations.append('Monitor blood sugar levels monthly')
        lifestyle_changes.append('Maintain balanced diet with controlled sugar')
    
    # Blood Pressure Analysis
    if blood_pressure > 140:
        specific_tests.append('🩺 Hypertension Checkup - 24-hour BP monitoring')
        recommendations.append('Consult a cardiologist for blood pressure management')
        lifestyle_changes.append('Reduce sodium intake and manage stress')
    elif blood_pressure > 130:
        specific_tests.append('🩺 Blood Pressure Monitoring - Weekly BP checks')
        lifestyle_changes.append('Limit salt intake and exercise regularly')
    elif blood_pressure > 120:
        recommendations.append('Monitor blood pressure bi-weekly')
        lifestyle_changes.append('Maintain healthy sodium levels in diet')
    
    # Cholesterol Analysis
    if cholesterol > 240:
        specific_tests.append('💉 Lipid Profile - Complete cholesterol panel')
        recommendations.append('Consult a cardiologist for cholesterol management')
        lifestyle_changes.append('Adopt heart-healthy diet, reduce saturated fats')
    elif cholesterol > 200:
        specific_tests.append('💉 Cholesterol Test - Lipid screening')
        lifestyle_changes.append('Reduce cholesterol-rich foods and increase fiber')
    
    # BMI Analysis
    if bmi > 30:
        specific_tests.append('⚖️ Obesity Assessment - Body composition analysis')
        recommendations.append('Consult a nutritionist for weight management')
        lifestyle_changes.append('Create a structured weight loss plan with diet and exercise')
    elif bmi > 27:
        specific_tests.append('⚖️ Weight Management - Nutritional assessment')
        lifestyle_changes.append('Increase physical activity and portion control')
    elif bmi > 25:
        lifestyle_changes.append('Maintain regular exercise routine')
    
    # Age-based recommendations
    if age > 60:
        recommendations.append('Schedule comprehensive senior health screening')
        specific_tests.append('🏥 Geriatric Assessment - Full body checkup')
    elif age > 45:
        recommendations.append('Annual comprehensive health screening recommended')
    
    # General recommendations
    if has_disease:
        recommendations.insert(0, '⚠️ URGENT: Consult with a healthcare professional immediately')
        recommendations.append('Schedule follow-up appointments every 2-3 months')
        recommendations.append('Keep a daily health log (BP, sugar, weight)')
        color = 'danger'
    else:
        recommendations.insert(0, '✅ Continue maintaining healthy lifestyle habits')
        recommendations.append('Annual routine health checkup recommended')
        color = 'success'
    
    # Add lifestyle changes
    if lifestyle_changes:
        recommendations.append('--- Lifestyle Modifications ---')
        recommendations.extend(lifestyle_changes)
    
    # Combine all recommendations
    all_recommendations = recommendations
    if specific_tests:
        all_recommendations.insert(1, '--- Recommended Tests & Checkups ---')
        all_recommendations[2:2] = specific_tests
    
    return {
        'prediction': prediction,
        'has_disease': has_disease,
        'risk_score': risk_score,
        'confidence': round(confidence, 1),
        'recommendations': all_recommendations,
        'color': color,
        'parameters': {
            'age': age,
            'bmi': bmi,
            'blood_pressure': blood_pressure,
            'sugar_level': sugar_level,
            'cholesterol': cholesterol
        }
    }


def get_analytics_data():
    """
    Retrieves analytics data from the database for visualization.
    """
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    
    # Total patients
    c.execute('SELECT COUNT(*) FROM patients')
    total_patients = c.fetchone()[0]
    
    # Disease distribution
    c.execute('SELECT has_disease, COUNT(*) FROM patients GROUP BY has_disease')
    disease_dist = c.fetchall()
    
    healthy_count = 0
    diseased_count = 0
    for row in disease_dist:
        if row[0] == 0:
            healthy_count = row[1]
        else:
            diseased_count = row[1]
    
    # Age distribution
    c.execute('''SELECT 
                    CASE 
                        WHEN age BETWEEN 20 AND 29 THEN '20-29'
                        WHEN age BETWEEN 30 AND 39 THEN '30-39'
                        WHEN age BETWEEN 40 AND 49 THEN '40-49'
                        WHEN age BETWEEN 50 AND 59 THEN '50-59'
                        WHEN age >= 60 THEN '60+'
                        ELSE 'Under 20'
                    END as age_group,
                    COUNT(*) as count
                 FROM patients
                 GROUP BY age_group
                 ORDER BY age_group''')
    age_distribution = c.fetchall()
    
    # Average parameters by disease status
    c.execute('''SELECT 
                    has_disease,
                    AVG(age) as avg_age,
                    AVG(bmi) as avg_bmi,
                    AVG(blood_pressure) as avg_bp,
                    AVG(sugar_level) as avg_sugar,
                    AVG(cholesterol) as avg_cholesterol
                 FROM patients
                 GROUP BY has_disease''')
    avg_params = c.fetchall()
    
    # Recent predictions
    c.execute('''SELECT age, bmi, blood_pressure, sugar_level, cholesterol, 
                        has_disease, created_at
                 FROM patients
                 ORDER BY created_at DESC
                 LIMIT 10''')
    recent_predictions = c.fetchall()
    
    conn.close()
    
    return {
        'total_patients': total_patients,
        'healthy_count': healthy_count,
        'diseased_count': diseased_count,
        'disease_distribution': disease_dist,
        'age_distribution': age_distribution,
        'avg_params': avg_params,
        'recent_predictions': recent_predictions
    }


def train_ml_model():
    """
    Placeholder for training a real ML model using scikit-learn.
    This would be implemented in production with real training data.
    """
    # Example using scikit-learn:
    # from sklearn.ensemble import RandomForestClassifier
    # from sklearn.model_selection import train_test_split
    # import joblib
    #
    # # Load data from database
    # conn = sqlite3.connect('database.db')
    # df = pd.read_sql_query('SELECT * FROM patients', conn)
    # conn.close()
    #
    # # Prepare features and target
    # X = df[['age', 'bmi', 'blood_pressure', 'sugar_level', 'cholesterol']]
    # y = df['has_disease']
    #
    # # Split and train
    # X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)
    # model = RandomForestClassifier(n_estimators=100, random_state=42)
    # model.fit(X_train, y_train)
    #
    # # Save model
    # joblib.dump(model, 'models/disease_predictor.pkl')
    
    pass