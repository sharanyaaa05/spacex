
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
    features = {}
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
    if 'Random Forest' in ['SVM', 'KNN', 'Logistic Regression']:
        feature_array = scaler.transform(feature_array)

    probability = model.predict_proba(feature_array)[0][1]  # Probability of success
    prediction = model.predict(feature_array)[0]

    return {
        'success_probability': probability,
        'predicted_success': bool(prediction),
        'confidence': 'High' if abs(probability - 0.5) > 0.3 else 'Medium'
    }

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
    print(f"Success Probability: {result['success_probability']:.2%}")
    print(f"Predicted Success: {result['predicted_success']}")
    print(f"Confidence: {result['confidence']}")
