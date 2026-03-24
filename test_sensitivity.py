from main import predict, FlightInput

# Test sweep
airline = "DL" # Delta Air Lines Inc. (IATA code)
dow = 1
dist = 500
dep_delay = 0.0

print(f"{'Origin':<10} {'Dest':<10} {'Prediction (mins)':<20}")
print("-" * 40)

test_pairs = [
    ('ATL', 'JFK'),
    ('LAX', 'ORD'),
    ('SFO', 'SEA'),
    ('DFW', 'DEN'),
    ('MIA', 'CLT')
]

for origin, dest in test_pairs:
    try:
        flight = FlightInput(
            AIRLINE=airline,
            ORIGIN_AIRPORT=origin,
            DESTINATION_AIRPORT=dest,
            DAY_OF_WEEK=dow,
            DISTANCE=dist,
            DEPARTURE_DELAY=dep_delay
        )
        res = predict(flight)
        
        if "error" in res:
            print(f"{origin:<10} {dest:<10} ERROR: {res['error']}")
        else:
            print(f"{origin:<10} {dest:<10} {res['prediction']:<20.2f}")
    except Exception as e:
        print(f"{origin:<10} {dest:<10} ERROR: {e}")
