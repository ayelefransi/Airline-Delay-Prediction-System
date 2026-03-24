import joblib
encoders = joblib.load("model/target_encoders.pkl")
routes = ['ATL_JFK', 'LAX_ORD', 'SFO_SEA', 'DFW_DEN', 'MIA_CLT']
for r in routes:
    mean = encoders['route_means'].get(r, encoders['global_mean'])
    print(f"Route: {r}, Mean: {mean}")
