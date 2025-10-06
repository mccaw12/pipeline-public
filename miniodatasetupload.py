from minio import Minio
import pandas as pd
import requests
import io
from sodapy import Socrata
from io import StringIO

from dotenv import load_dotenv
import os

load_dotenv()
username = os.getenv("NYCUSERNAME")
password = os.getenv("NYCPASSWORD")
MyAppToken = os.getenv("APPTOKEN")

print(username)
print(password)

data_client = Socrata("data.cityofnewyork.us",
                      MyAppToken,
                      username=username,
                      password=password,
                      timeout=60)

results = data_client.get("4b4i-vvec", limit=5000)
results_df = pd.DataFrame.from_records(results)
results_df['trip_distance'] = pd.to_numeric(results_df['trip_distance'], errors='coerce')
print(results_df[results_df['trip_distance'] < 30])
# print(results_df.head)


# The destination bucket and filename on the MinIO server
bucket_name = "raw-nyc-taxis"
object_name = "NYCtaxis.csv"

client = Minio(os.getenv("MINIO_ENDPOINT"),
               access_key=os.getenv("MINIO_ACCESS_KEY"),
               secret_key=os.getenv("MINIO_SECRET_KEY"),
               secure=False)

# Make the bucket if it doesn't exist.
found = client.bucket_exists(bucket_name)
if not found:
    client.make_bucket(bucket_name)
    print("Created bucket", bucket_name)

buffer = io.BytesIO()
results_df.to_csv(buffer, index=False)
buffer.seek(0)

dump = client.put_object(
    bucket_name,
    object_name,
    buffer,
    length=buffer.getbuffer().nbytes,
    content_type="text/csv"
)

print(f"Upload complete: '{dump.object_name}' ({dump.bucket_name}) — {dump.etag}")
