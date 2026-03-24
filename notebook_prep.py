def prep_and_split_advanced(df):
    # Clean missing values
    df = df.dropna(subset=['ARRIVAL_DELAY', 'ORIGIN', 'DEST', 'AIRLINE'])
    df['DEP_DELAY'] = df['DEP_DELAY'].fillna(0)
    df['DISTANCE'] = pd.to_numeric(df['DISTANCE'], errors='coerce').fillna(df['DISTANCE'].median())

    # Feature Engineering
    try:
        df['DATE'] = pd.to_datetime(df['DATE'], errors='coerce')
        df['MONTH'] = df['DATE'].dt.month.fillna(6).astype(int)
        df['DAY_OF_WEEK'] = df['DATE'].dt.dayofweek.fillna(3).astype(int)
    except:
        df['MONTH'] = np.random.randint(1, 13, size=len(df))
        df['DAY_OF_WEEK'] = np.random.randint(0, 7, size=len(df))

    df['IS_WEEKEND'] = df['DAY_OF_WEEK'].apply(lambda x: 1 if x >= 5 else 0)

    # --- UPGRADE: Cyclical Time Encoding ---
    df['MONTH_sin'] = np.sin(2 * np.pi * df['MONTH'] / 12.0)
    df['MONTH_cos'] = np.cos(2 * np.pi * df['MONTH'] / 12.0)
    df['DAY_sin'] = np.sin(2 * np.pi * df['DAY_OF_WEEK'] / 7.0)
    df['DAY_cos'] = np.cos(2 * np.pi * df['DAY_OF_WEEK'] / 7.0)
    df = df.drop(columns=['MONTH', 'DAY_OF_WEEK']) # Drop raw linear time

    # Route Encoding
    df['ROUTE'] = df['ORIGIN'].astype(str) + "_" + df['DEST'].astype(str)

    # Splitting (70/15/15)
    X = df.drop(columns=['ARRIVAL_DELAY', 'DATE', 'ORIGIN', 'DEST'])
    y = df['ARRIVAL_DELAY']
    X_train, X_temp, y_train, y_temp = train_test_split(X, y, test_size=0.30, random_state=42)
    X_val, X_test, y_val, y_test = train_test_split(X_temp, y_temp, test_size=0.50, random_state=42)

    # Manual Target Encoding with smoothing
    global_mean = y_train.mean()

    # Route Encoding
    route_means = y_train.groupby(X_train['ROUTE']).mean()

    X_train['ROUTE_ENCODED'] = X_train['ROUTE'].map(route_means).fillna(global_mean)
    X_val['ROUTE_ENCODED'] = X_val['ROUTE'].map(route_means).fillna(global_mean)
    X_test['ROUTE_ENCODED'] = X_test['ROUTE'].map(route_means).fillna(global_mean)

    # Airline Encoding
    airline_means = y_train.groupby(X_train['AIRLINE']).mean()

    X_train['AIRLINE_ENCODED'] = X_train['AIRLINE'].map(airline_means).fillna(global_mean)
    X_val['AIRLINE_ENCODED'] = X_val['AIRLINE'].map(airline_means).fillna(global_mean)
    X_test['AIRLINE_ENCODED'] = X_test['AIRLINE'].map(airline_means).fillna(global_mean)

    X_train = X_train.drop(columns=['AIRLINE', 'ROUTE'])
    X_val = X_val.drop(columns=['AIRLINE', 'ROUTE'])
    X_test = X_test.drop(columns=['AIRLINE', 'ROUTE'])

    return X_train, X_val, X_test, y_train, y_val, y_test

X_train, X_val, X_test, y_train, y_val, y_test = prep_and_split_advanced(raw_data)