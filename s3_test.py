
import boto3

# Connect to Amazon S3
s3 = boto3.client("s3", region_name="ap-south-1")

# List available S3 buckets
response = s3.list_buckets()

print("Connected to Amazon S3 successfully!")

for bucket in response["Buckets"]:
    print("Bucket Name:", bucket["Name"])
