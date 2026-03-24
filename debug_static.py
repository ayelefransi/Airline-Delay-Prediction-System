import joblib
import pandas as pd
import numpy as np
from main import predict, FlightInput

# Check model directly
import warnings
warnings.simplefilter('always')

model = joblib.load("model/ultimate_delay_pipeline.joblib")
encoders = joblib.load("model/target_encoders.pkl")
print(f"Model expected features: {model.feature_names_in_}")

test_pairs = [
    ('ATL', 'JFK'),
    ('LAX', 'ORD'),
    ('SFO', 'SEA'),
    ('DFW', 'DEN'),
    ('MIA', 'CLT')
]

print(f"{'Origin':<10} {'Dest':<10} {'RouteMean':<15} {'Prediction':<15}")
print("-" * 55)

for origin, dest in test_pairs:
    route = f"{origin}_{dest}"
    route_encoded = encoders['route_means'].get(route, encoders['global_mean'])
    
    # Construct input matching main.py logic
    # ('DEP_DELAY', 'DISTANCE', 'IS_WEEKEND', 'MONTH_sin', 'MONTH_cos', 'DAY_sin', 'DAY_cos', 'ROUTE_ENCODED', 'AIRLINE_ENCODED')
    input_row = {
        'DEP_DELAY': 0.0,
        'DISTANCE': 500.0,
        'IS_WEEKEND': 0,
        'MONTH_sin': 0.5,
        'MONTH_cos': 0.86,
        'DAY_sin': 0.78,
        'DAY_cos': 0.62,
        'ROUTE_ENCODED': route_encoded,
        'AIRLINE_ENCODED': encoders['airline_means'].get('DL', encoders['global_mean'])
    }
    
    df = pd.DataFrame([input_row])
    # Order features
    df = df[['DEP_DELAY', 'DISTANCE', 'IS_WEEKEND', 'MONTH_sin', 'MONTH_cos', 'DAY_sin', 'DAY_cos', 'ROUTE_ENCODED', 'AIRLINE_ENCODED']]
    
    pred = model.predict(df)[0]
    preds_base = [est.predict(df)[0] for est in model.estimators_]
    print(f"{origin:<10} {dest:<10} {route_encoded:<10.4f} CB:{preds_base[2]:<8.4f} XGB:{preds_base[1]:<8.4f} LGB:{preds_base[0]:<8.4f}  Pred:{pred:<10.4f}")

print(f"Prediction: {model.predict(df)[0]:.4f}")

# Airline test
print("\nAirline Test (AA vs DL):")
input_row['DEP_DELAY'] = 15.0
input_row['ROUTE_ENCODED'] = encoders['route_means'].get('ATL_JFK', encoders['global_mean'])
input_row['AIRLINE_ENCODED'] = encoders['airline_means'].get('AA', encoders['global_mean'])
df_aa = pd.DataFrame([input_row])[df.columns]
input_row['AIRLINE_ENCODED'] = encoders['airline_means'].get('DL', encoders['global_mean'])
df_dl = pd.DataFrame([input_row])[df.columns]
print(f"AA Prediction: {model.predict(df_aa)[0]:.4f}")
print(f"DL Prediction: {model.predict(df_dl)[0]:.4f}")
