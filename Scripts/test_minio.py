import os
import boto3
from botocore.client import Config
from dotenv import load_dotenv

load_dotenv()
s3 = boto3.client(
    "s3",
    endpoint_url=os.getenv("MINIO_ENDPOINT", "http://localhost:9000"),
    aws_access_key_id=os.getenv("MINIO_ACCESS_KEY"),
    aws_secret_access_key=os.getenv("MINIO_SECRET_KEY"),
    config=Config(signature_version="s3v4"),
    region_name="us-east-1",
)
buckets = [b["Name"] for b in s3.list_buckets()["Buckets"]]
print("Buckets trouvés :", buckets)
for expected in ["upl-bronze", "upl-silver", "upl-gold"]:
    print(expected, "OK" if expected in buckets else "MANQUANT")
