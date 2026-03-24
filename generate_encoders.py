import os
import pandas as pd
import kagglehub
import joblib

path = kagglehub.dataset_download("usdot/flight-delays")
file_path = os.path.join(path, "flights.csv")

print(f"Reading {file_path}...")
# Read a large chunk to get good coverage of IATA codes
df = pd.read_csv(file_path, low_memory=False)

# Filter for rows where IATA codes are strings (not numeric IDs)
# IATA codes for airlines are 2 characters, airports are 3 characters
def is_iata_airport(val):
    val_str = str(val)
    return len(val_str) == 3 and val_str.isalpha()

def is_iata_airline(val):
    val_str = str(val)
    return len(val_str) == 2 and val_str.isalpha()

print("Filtering for IATA codes...")
mask = df['ORIGIN_AIRPORT'].apply(is_iata_airport) & \
       df['DESTINATION_AIRPORT'].apply(is_iata_airport) & \
       df['AIRLINE'].apply(is_iata_airline)

df_filtered = df[mask].dropna(subset=['ARRIVAL_DELAY'])

df_filtered['ROUTE'] = df_filtered['ORIGIN_AIRPORT'].astype(str) + "_" + df_filtered['DESTINATION_AIRPORT'].astype(str)
y = df_filtered['ARRIVAL_DELAY']

print(f"IATA-friendly rows: {len(df_filtered)}")
print("Computing means...")
global_mean = y.mean()
route_means = y.groupby(df_filtered['ROUTE']).mean()
airline_means = y.groupby(df_filtered['AIRLINE']).mean()

encoders = {
    'global_mean': global_mean,
    'route_means': route_means.to_dict(),
    'airline_means': airline_means.to_dict()
}

joblib.dump(encoders, "model/target_encoders.pkl")
print("Saved target_encoders.pkl with IATA keys successfully!")
