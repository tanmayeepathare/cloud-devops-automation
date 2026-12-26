
import boto3
from botocore.exceptions import ClientError

AWS_REGION = "ap-south-1"
BUCKET_NAME = "cloudops-project-tanmayeepathare-2026"

# Create an S3 client using the configured AWS credentials
s3_client = boto3.client(
    "s3",
    region_name=AWS_REGION
)


def upload_file(file_path, object_name=None):
    """Upload a local file to the CloudOps S3 bucket."""

    if object_name is None:
        object_name = file_path.split("/")[-1].split("\\")[-1]

    try:
        s3_client.upload_file(
            file_path,
            BUCKET_NAME,
            object_name
        )

        return True

    except ClientError as error:
        print("S3 upload failed:", error)
        return False
