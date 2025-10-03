from minio import Minio
from sodapy import Socrata
import pandas as pd

client = Minio(
    "127.0.0.1:9000",
    access_key="minioadmin",
    secret_key="minioadmin",
    secure=False
)
print("Total Buckets ", len(client.list_buckets()))


bucket_name = "chicago-taxis"
found = client.bucket_exists(bucket_name)
if not found:
    client.make_bucket(bucket_name)
    print("Created bucket", bucket_name)
else:
    print("Bucket", bucket_name, "alrea exists")