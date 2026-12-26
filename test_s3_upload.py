
from aws_s3 import upload_file

result = upload_file(
    "cloudops-test.log",
    "logs/cloudops-test.log"
)

if result:
    print("Log file uploaded to S3 successfully!")
else:
    print("Log file upload failed.")
