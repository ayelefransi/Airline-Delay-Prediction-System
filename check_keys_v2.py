import joblib
encoders = joblib.load("model/target_encoders.pkl")
airline_keys = list(encoders['airline_means'].keys())
route_keys = list(encoders['route_means'].keys())

print(f"Num Airline Keys: {len(airline_keys)}")
print(f"IATA-like Airline Keys: {[k for k in airline_keys if not k.isdigit()][:10]}")
print(f"Num Route Keys: {len(route_keys)}")
print(f"IATA-like Route Keys: {[k for k in route_keys if '_' in k and not k.replace('_','').isdigit()][:10]}")
