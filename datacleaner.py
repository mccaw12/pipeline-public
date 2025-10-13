import io
import os

import pandas as pd
from dotenv import load_dotenv
from minio import Minio
from sqlalchemy import create_engine

bucket_name = "raw-nyc-taxis"
object_name = "NYCtaxis.csv"
load_dotenv()
client = Minio(os.getenv("MINIO_ENDPOINT"),
               access_key=os.getenv("MINIO_ACCESS_KEY"),
               secret_key=os.getenv("MINIO_SECRET_KEY"),
               secure=False)

response = client.get_object(bucket_name, object_name)
df = pd.read_csv(io.BytesIO(response.read()))
response.close()
response.release_conn()

# Typing
integer_values = ['vendorid', 'passenger_count', 'ratecodeid', 'pulocationid', 'dolocationid', 'payment_type']
for col in integer_values:
    df[col] = pd.to_numeric(df[col], errors='coerce', downcast='integer')
float_values = ['trip_distance', 'fare_amount', 'extra', 'mta_tax', 'tip_amount', 'tolls_amount']
for col in float_values:
    df[col] = pd.to_numeric(df[col], errors='coerce', downcast='float')
df['tpep_pickup_datetime'] = pd.to_datetime(df['tpep_pickup_datetime'], errors='coerce')
df['tpep_dropoff_datetime'] = pd.to_datetime(df['tpep_dropoff_datetime'], errors='coerce')
df['store_and_fwd_flag'] = df['store_and_fwd_flag'].astype('category')

# Cleaning
df = df[df['trip_distance'] > 0]
df = df[df['ratecodeid'].isin([0, 1, 2, 3, 4, 5, 6])]
df = df[df['passenger_count'].between(1, 6)]
df = df[df['payment_type'].isin([0, 1, 2, 3, 4, 5, 6])]
df = df[df['total_amount'] > 0]
print(df.columns)
print("making engine")
engine = create_engine('sqlite:///taxisdb.db')
df.to_sql('taxi_data', con=engine, if_exists='replace', index=False)
