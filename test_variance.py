import joblib
import pandas as pd
import numpy as np
model = joblib.load("model/ultimate_delay_pipeline.joblib")

changed = 0
total = 100

np.random.seed(42)

for i in range(total):
    base_row = {
        'DEP_DELAY': np.random.uniform(0, 50),
        'DISTANCE': np.random.uniform(100, 2000),
        'IS_WEEKEND': np.random.randint(0, 2),
        'MONTH_sin': np.random.uniform(-1, 1),
        'MONTH_cos': np.random.uniform(-1, 1),
        'DAY_sin': np.random.uniform(-1, 1),
        'DAY_cos': np.random.uniform(-1, 1),
        'AIRLINE_ENCODED': 5.0
    }
    
    df1 = pd.DataFrame([{**base_row, 'ROUTE_ENCODED': 9.5}])
    df2 = pd.DataFrame([{**base_row, 'ROUTE_ENCODED': -1.0}])
    
    # Must order exactly
    cols = ['DEP_DELAY', 'DISTANCE', 'IS_WEEKEND', 'MONTH_sin', 'MONTH_cos', 'DAY_sin', 'DAY_cos', 'ROUTE_ENCODED', 'AIRLINE_ENCODED']
    df1 = df1[cols]
    df2 = df2[cols]
    
    p1 = model.predict(df1)[0]
    p2 = model.predict(df2)[0]
    
    if abs(p1 - p2) > 0.001:
        changed += 1

print(f"Prediction changed due to route in {changed}/{total} cases")
