import sqlite3
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error
from sklearn.metrics import r2_score

conn = sqlite3.connect('taxisdb.db')

query = ("""SELECT 
        tpep_pickup_datetime,
        tpep_dropoff_datetime,
        pulocationid,
        dolocationid
        FROM taxi_data;""")

df = pd.read_sql_query(query, conn)
conn.close()

df['tpep_pickup_datetime'] = pd.to_datetime(df['tpep_pickup_datetime'], errors='coerce')
df['tpep_dropoff_datetime'] = pd.to_datetime(df['tpep_dropoff_datetime'], errors='coerce')
df['pickup_hour'] = df['tpep_pickup_datetime'].dt.hour
df['pickup_dayofweek'] = df['tpep_pickup_datetime'].dt.dayofweek
df['is_weekend'] = df['pickup_dayofweek'].isin([5, 6]).astype(int)
df['is_rush_hour'] = df['pickup_hour'].isin([7, 8, 9, 16, 17, 18]).astype(int)
df['trip_duration'] = (df['tpep_dropoff_datetime'] - df['tpep_pickup_datetime']).dt.total_seconds() / 60
df['pulocationid'] = df['pulocationid'].astype('category')
df['dolocationid'] = df['dolocationid'].astype('category')
df = df.drop(columns=['tpep_dropoff_datetime'])
df = df.drop(columns=['tpep_pickup_datetime'])
df = df[(df['trip_duration'] >= 1) & (df['trip_duration'] <= 120)]
print(df.dtypes)

y = df['trip_duration']
X = df.drop(columns=['trip_duration'])
X = pd.get_dummies(X, columns=['pulocationid', 'dolocationid'], drop_first=True)


#print(df['trip_duration'].describe())

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)
y_pred = model.predict(X_test)
mae = mean_absolute_error(y_test, y_pred)



print(f"Mean Absolute Error: {mae:.2f} minutes")
print(f"R² Score: {r2_score(y_test, y_pred):.3f}")

