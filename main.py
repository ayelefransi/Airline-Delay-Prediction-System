from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional
import joblib
import pandas as pd
import numpy as np
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime

app = FastAPI(title="Flight Arrival Delay Predictor")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"], # Vite dev server
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Try to load models on startup to memory
model = None
target_encoders = None

try:
    with open("model/ultimate_delay_pipeline.joblib", "rb") as f:
        model = joblib.load(f)
    print("Model loaded successfully.")
except FileNotFoundError:
    print("Warning: model/ultimate_delay_pipeline.joblib not found. Make sure the model exists.")

try:
    with open("model/target_encoders.pkl", "rb") as f:
        target_encoders = joblib.load(f)
    print("Target encoders loaded successfully.")
except FileNotFoundError:
    print("Warning: model/target_encoders.pkl not found.")


class FlightInput(BaseModel):
    AIRLINE: str
    ORIGIN_AIRPORT: str
    DESTINATION_AIRPORT: str
    DAY_OF_WEEK: int
    DISTANCE: float
    DEPARTURE_DELAY: float
    MONTH: Optional[int] = None


@app.get("/")
def read_root():
    return {"message": "Flight Arrival Delay Predictor API is running. Point your frontend to /predict."}


@app.post("/predict")
def predict(flight: FlightInput):
    if model is None:
        return {"error": "Machine learning model is not loaded."}
    
    if target_encoders is None:
        return {"error": "Target encoders not loaded. Please run generate_encoders.py first."}
    
    # Convert the pydantic object to a dictionary
    input_data = flight.model_dump()
    
    month = input_data.get('MONTH')
    if month is None:
        month = datetime.now().month
        
    df = pd.DataFrame([input_data])
    
    # Feature Engineering
    df['IS_WEEKEND'] = df['DAY_OF_WEEK'].apply(lambda x: 1 if x >= 5 else 0)
    df['MONTH_sin'] = np.sin(2 * np.pi * month / 12.0)
    df['MONTH_cos'] = np.cos(2 * np.pi * month / 12.0)
    df['DAY_sin'] = np.sin(2 * np.pi * df['DAY_OF_WEEK'] / 7.0)
    df['DAY_cos'] = np.cos(2 * np.pi * df['DAY_OF_WEEK'] / 7.0)
    
    df['ROUTE'] = df['ORIGIN_AIRPORT'].astype(str) + "_" + df['DESTINATION_AIRPORT'].astype(str)
    
    global_mean = target_encoders.get('global_mean', 0.0)
    route_means = target_encoders.get('route_means', {})
    airline_means = target_encoders.get('airline_means', {})
    
    df['ROUTE_ENCODED'] = df['ROUTE'].map(route_means).fillna(global_mean)
    df['AIRLINE_ENCODED'] = df['AIRLINE'].map(airline_means).fillna(global_mean)
    
    df = df.rename(columns={
        "DEPARTURE_DELAY": "DEP_DELAY",
    })
    
    # Order exactly as required by the model
    df = df[['DEP_DELAY', 'DISTANCE', 'IS_WEEKEND', 'MONTH_sin', 'MONTH_cos', 'DAY_sin', 'DAY_cos', 'ROUTE_ENCODED', 'AIRLINE_ENCODED']]
    
    # Predict the arrival delay
    try:
        prediction = model.predict(df)[0]
    except Exception as e:
        return {"error": f"Prediction failed: {str(e)}"}
    
    return {"prediction": float(prediction)}
