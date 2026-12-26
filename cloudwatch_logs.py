import boto3
from datetime import datetime, timezone
from botocore.exceptions import ClientError

AWS_REGION = "ap-south-1"
LOG_GROUP = "/cloudops/application"
LOG_STREAM = "cloudops-app-server"

cloudwatch = boto3.client("logs", region_name=AWS_REGION)


def send_log(message):
    try:
        cloudwatch.create_log_stream(
            logGroupName=LOG_GROUP,
            logStreamName=LOG_STREAM
        )
    except ClientError as error:
        if error.response["Error"]["Code"] != "ResourceAlreadyExistsException":
            raise

    cloudwatch.put_log_events(
        logGroupName=LOG_GROUP,
        logStreamName=LOG_STREAM,
        logEvents=[{
            "timestamp": int(datetime.now(timezone.utc).timestamp() * 1000),
            "message": message
        }]
    )


if __name__ == "__main__":
    send_log("CloudOps application: CloudWatch integration test successful")
    print("CloudWatch log uploaded successfully!")