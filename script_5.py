# Create machine learning models for predictive analysis
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.preprocessing import LabelEncoder, StandardScaler
import joblib

print("=" * 60)
print("PREDICTIVE ANALYSIS - LAUNCH SUCCESS PREDICTION")
print("=" * 60)

# Prepare data for machine learning
ml_data = historical_launches.copy()

# Feature engineering for ML
# Create numerical features
feature_columns = []

# Rocket type encoding
le_rocket = LabelEncoder()
ml_data['rocket_encoded'] = le_rocket.fit_transform(ml_data['rocket_name'])
feature_columns.append('rocket_encoded')

# Launch site encoding
le_site = LabelEncoder()
ml_data['site_encoded'] = le_site.fit_transform(ml_data['launchpad_name'])
feature_columns.append('site_encoded')

# Temporal features
ml_data['month'] = ml_data['date_utc'].dt.month
ml_data['day_of_year'] = ml_data['date_utc'].dt.dayofyear
ml_data['year_since_2006'] = ml_data['year'] - 2006
feature_columns.extend(['month', 'day_of_year', 'year_since_2006'])

# Flight experience (cumulative launches before this flight)
ml_data = ml_data.sort_values('date_utc')
ml_data['cumulative_flights'] = range(len(ml_data))
feature_columns.append('cumulative_flights')

# Payload count
feature_columns.append('payload_count')

# Flight number
feature_columns.append('flight_number')

# Prepare features and target
X = ml_data[feature_columns]
y = ml_data['success'].astype(int)

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

print(f"Training set size: {len(X_train)}")
print(f"Test set size: {len(X_test)}")
print(f"Feature columns: {feature_columns}")

# Scale features for some algorithms
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Initialize models
models = {
    'Logistic Regression': LogisticRegression(random_state=42),
    'Random Forest': RandomForestClassifier(n_estimators=100, random_state=42),
    'SVM': SVC(kernel='rbf', random_state=42),
    'KNN': KNeighborsClassifier(n_neighbors=5)
}

# Train and evaluate models
model_results = {}

for model_name, model in models.items():
    print(f"\nTraining {model_name}...")
    
    # Use scaled data for SVM and KNN, original for tree-based models
    if model_name in ['SVM', 'KNN', 'Logistic Regression']:
        model.fit(X_train_scaled, y_train)
        y_pred = model.predict(X_test_scaled)
    else:
        model.fit(X_train, y_train)
        y_pred = model.predict(X_test)
    
    accuracy = accuracy_score(y_test, y_pred)
    model_results[model_name] = accuracy
    
    print(f"{model_name} Accuracy: {accuracy:.4f}")

# Display model comparison
print(f"\n" + "=" * 60)
print("MODEL COMPARISON RESULTS")
print("=" * 60)
results_df = pd.DataFrame(list(model_results.items()), columns=['Model', 'Accuracy'])
results_df = results_df.sort_values('Accuracy', ascending=False)
print(results_df)

# Get best model
best_model_name = results_df.iloc[0]['Model']
best_accuracy = results_df.iloc[0]['Accuracy']
print(f"\nBest Model: {best_model_name} (Accuracy: {best_accuracy:.4f})")

# Detailed analysis of best model
best_model = models[best_model_name]
if best_model_name in ['SVM', 'KNN', 'Logistic Regression']:
    y_pred_best = best_model.predict(X_test_scaled)
else:
    y_pred_best = best_model.predict(X_test)

print(f"\nDETAILED CLASSIFICATION REPORT FOR {best_model_name}:")
print(classification_report(y_test, y_pred_best))

# Feature importance for Random Forest
if best_model_name == 'Random Forest':
    feature_importance = pd.DataFrame({
        'Feature': feature_columns,
        'Importance': best_model.feature_importances_
    }).sort_values('Importance', ascending=False)
    print(f"\nFEATURE IMPORTANCE (Random Forest):")
    print(feature_importance)

# Save model and encoders
joblib.dump(best_model, 'best_launch_success_model.pkl')
joblib.dump(scaler, 'feature_scaler.pkl')
joblib.dump(le_rocket, 'rocket_encoder.pkl')
joblib.dump(le_site, 'site_encoder.pkl')

# Create prediction function
prediction_code = f'''
import pandas as pd
import joblib
from datetime import datetime

def predict_launch_success(rocket_name, launch_site, launch_date, payload_count=1):
    """
    Predict SpaceX launch success probability
    
    Parameters:
    - rocket_name: 'Falcon 1', 'Falcon 9', 'Falcon Heavy', 'Starship'
    - launch_site: 'KSC LC 39A', 'CCSFS SLC 40', 'VAFB SLC 4E', 'Kwajalein Atoll'
    - launch_date: datetime object
    - payload_count: number of payloads
    """
    
    # Load trained model and encoders
    model = joblib.load('best_launch_success_model.pkl')
    scaler = joblib.load('feature_scaler.pkl')
    rocket_encoder = joblib.load('rocket_encoder.pkl')
    site_encoder = joblib.load('site_encoder.pkl')
    
    # Prepare features
    features = {{}}
    features['rocket_encoded'] = rocket_encoder.transform([rocket_name])[0]
    features['site_encoded'] = site_encoder.transform([launch_site])[0]
    features['month'] = launch_date.month
    features['day_of_year'] = launch_date.timetuple().tm_yday
    features['year_since_2006'] = launch_date.year - 2006
    features['cumulative_flights'] = 200  # Approximate future flight number
    features['payload_count'] = payload_count
    features['flight_number'] = 200  # Approximate future flight number
    
    # Convert to array and scale if needed
    feature_array = np.array([list(features.values())])
    
    # Make prediction
    if '{best_model_name}' in ['SVM', 'KNN', 'Logistic Regression']:
        feature_array = scaler.transform(feature_array)
    
    probability = model.predict_proba(feature_array)[0][1]  # Probability of success
    prediction = model.predict(feature_array)[0]
    
    return {{
        'success_probability': probability,
        'predicted_success': bool(prediction),
        'confidence': 'High' if abs(probability - 0.5) > 0.3 else 'Medium'
    }}

# Example usage
if __name__ == "__main__":
    import numpy as np
    
    # Predict success for a future Falcon 9 launch
    result = predict_launch_success(
        rocket_name='Falcon 9',
        launch_site='KSC LC 39A', 
        launch_date=datetime(2025, 6, 15),
        payload_count=1
    )
    
    print(f"Prediction Results:")
    print(f"Success Probability: {{result['success_probability']:.2%}}")
    print(f"Predicted Success: {{result['predicted_success']}}")
    print(f"Confidence: {{result['confidence']}}")
'''

with open('launch_success_predictor.py', 'w') as f:
    f.write(prediction_code)

# Save ML results
ml_results = {
    'model_comparison': results_df.to_dict('records'),
    'best_model': best_model_name,
    'best_accuracy': float(best_accuracy),
    'feature_columns': feature_columns
}

with open('ml_model_results.json', 'w') as f:
    json.dump(ml_results, f, indent=2)

print(f"\n✅ Machine learning models trained and saved")
print(f"✅ Best model ({best_model_name}) saved as: best_launch_success_model.pkl")
print(f"✅ Prediction function saved as: launch_success_predictor.py")
print(f"✅ Model results saved as: ml_model_results.json")