import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import time

class IoTPredictor:
    def __init__(self):
        self.model = RandomForestClassifier(n_estimators=100, random_state=42)
        print("Initialized Random Forest Predictor.")

    def train(self, data):
        print("Training model on telemetry data...")
        # Mock feature engineering
        X = data[['vibration', 'temperature', 'pressure']]
        y = data['failure_label']
        
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)
        self.model.fit(X_train, y_train)
        
        preds = self.model.predict(X_test)
        acc = accuracy_score(y_test, preds)
        print(f"Model Training Complete. Accuracy: {acc:.2f}")

    def predict_stream(self, sensor_data):
        # Simulate real-time prediction
        df = pd.DataFrame([sensor_data])
        prediction = self.model.predict(df)[0]
        return "Critical Failure" if prediction == 1 else "Normal Operation"

if __name__ == "__main__":
    # Mock data generation (1000 points)
    data = pd.DataFrame({
        'vibration': np.random.normal(50, 10, 1000),
        'temperature': np.random.normal(80, 5, 1000),
        'pressure': np.random.normal(30, 2, 1000),
        'failure_label': np.random.choice([0, 1], 1000, p=[0.9, 0.1])
    })
    
    predictor = IoTPredictor()
    predictor.train(data)
    
    # Test single prediction
    sample = {'vibration': 65, 'temperature': 90, 'pressure': 28}
    print(f"Prediction for sample: {predictor.predict_stream(sample)}")
