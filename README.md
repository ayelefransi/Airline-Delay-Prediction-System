# Airline Delay Prediction System
<img width="1912" height="847" alt="image" src="https://github.com/user-attachments/assets/5344c17a-0a27-4514-8cbc-31aafb4a5420" />

A full-stack machine learning application built to predict the arrival delay of commercial flights (in minutes) based on routing, timing, and departure conditions.

## Project Architecture

This project consists of:
1.  **FastAPI Backend (`main.py`)**: A high-performance Python ASGI server handling inference.
2.  **React/Vite Frontend (`frontend/`)**: An interactive user interface allowing users to select origin, destination, string airline codes, standard dates, and input departure delays.
3.  **Advanced Ensemble ML Pipeline (`model/ultimate_delay_pipeline.joblib`)**: A `StackingRegressor` modeling approach stacking `LightGBM`, `XGBoost`, and `CatBoost` on top of heavily engineered time and route features.

---

## The Machine Learning Model

### Feature Engineering
The base models inside the Stacking Regressor interpret data using specific domain knowledge transformations built directly into the FastAPI endpoint (`main.py`):
1.  **Cyclical Date Encodings:** The `MONTH` and `DAY_OF_WEEK` inputs are heavily transformed dynamically in the backend using sine and cosine frequencies (e.g., `DAY_sin`, `MONTH_cos`) to capture the repeating cyclical nature of time across seasons.
2.  **Boolean Structuring:** Added boolean tracking like `IS_WEEKEND`.
3.  **Optimized Target Encoding:** `ORIGIN_AIRPORT`, `DESTINATION_AIRPORT`, and `AIRLINE` string inputs are converted into an engineered categorical feature by averaging raw `ARRIVAL_DELAY` targets known to historically occur over these routes. 

### Why do some predictions appear static?
During internal testing, it was proven that changing **Origin**, **Destination**, and **Airline** dropdown inputs often yields the exact same model output if a large departure delay is inputted (e.g. `15.0` minutes). This is not a bug in the code. Because the model uses tree-based structures, any scenario with significant departure delays is routed down a branch that ignores route encodings. If you wish to see how the model varies purely based on airlines and routes, set the **Departure Delay to 0**.

---

## Local Setup Instructions

### 1. Prerequisites
Ensure you have Python 3.9+ and Node.js installed on your system.

### 2. Python Backend Setup
Navigate into the root directory and install dependencies:
```bash
pip install -r requirements.txt
```

*Required packages include FastAPI, Uvicorn, Pandas, Numpy, Scikit-learn, XGBoost, LightGBM, and CatBoost.*

### 3. Generate Target Encodings
The model expects target encodings based on a historical Kaggle flight dataset mapping. We must generate these mappings first. Run the encoding script:
```bash
python generate_encoders.py
```
*Note: This script will download a small Kaggle dataset (`usdot/flight-delays`), process standard US IATA codes, and output a mapping dictionary `target_encoders.pkl` into your `model/` folder.*

### 4. Run the API Server
Start the backend using Uvicorn:
```bash
uvicorn main:app --reload
```
The API will be available at: `http://localhost:8000/predict`

### 5. Start the React Frontend
Open a new terminal window, navigate to the frontend folder, and launch Vite:
```bash
cd frontend
npm install
npm run dev
```

Your web app should now be running locally at `http://localhost:5173/`!

## API Usage Reference

If you want to hit the specific `/predict` endpoint directly without the GUI, post a JSON payload matching the `FlightInput` Pydantic schema:

**POST `http://localhost:8000/predict`**
```json
{
  "AIRLINE": "DL",
  "ORIGIN_AIRPORT": "ATL",
  "DESTINATION_AIRPORT": "JFK",
  "DAY_OF_WEEK": 1,
  "DISTANCE": 500.0,
  "DEPARTURE_DELAY": 0.0,
  "MONTH": 6
}
```
*Note: The `MONTH` field is optional. If excluded, the backend automatically defaults to the current real-world month.*
