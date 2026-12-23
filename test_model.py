import joblib
import sklearn

print("Scikit-learn:", sklearn.__version__)

model = joblib.load("flight_price_model.pkl")

print("Model loaded successfully!")