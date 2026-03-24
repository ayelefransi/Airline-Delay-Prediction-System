import joblib
encoders = joblib.load("model/target_encoders.pkl")
print(f"Global Mean: {encoders['global_mean']}")
print(f"Airline Sample Keys: {list(encoders['airline_means'].keys())[:10]}")
print(f"Route Sample Keys: {list(encoders['route_means'].keys())[:10]}")
