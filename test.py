import boto3, json, os
s3 = boto3.client(
    "s3",
    aws_access_key_id=os.getenv("MINIO_ACCESS_KEY", "minioadmin"),
    aws_secret_access_key=os.getenv("MINIO_SECRET_KEY", "minioadmin"),
    endpoint_url="http://localhost:9000",
)
s3.put_object(Bucket="brasileirao", Key="hello.txt", Body=b"it works!")
resp = s3.list_objects_v2(Bucket="brasileirao")
print(json.dumps([o["Key"] for o in resp.get("Contents", [])], indent=2))