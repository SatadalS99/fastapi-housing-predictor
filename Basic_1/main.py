import joblib
import numpy as np
from fastapi import FastAPI
from pydantic import BaseModel

# Initialize FastAPI app
app = FastAPI(title="Housing Price Prediction API")

# Load the trained model
model = joblib.load("housing_model.pkl")

# Define the expected JSON payload using Pydantic (Data validation)
class HousingFeatures(BaseModel):
    MedInc: float
    HouseAge: float
    AveRooms: float
    AveBedrms: float
    Population: float
    AveOccup: float
    Latitude: float
    Longitude: float

# Define a POST REST endpoint
@app.post("/predict")
def predict_price(features: HousingFeatures):
    # Convert incoming JSON data into the shape the model expects
    input_data = np.array([[
        features.MedInc,
        features.HouseAge,
        features.AveRooms,
        features.AveBedrms,
        features.Population,
        features.AveOccup,
        features.Latitude,
        features.Longitude,
    ]])

    # Make prediction
    prediction = model.predict(input_data)

    # Return a JSON response
    return {
        "predicted_house_value_in_100k": round(float(prediction[0]), 2),
        "status": "success",
    }