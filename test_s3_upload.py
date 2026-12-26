from aws_s3 import BUCKET_NAME, upload_file


def test_upload_file(tmp_path, monkeypatch):
    test_file = tmp_path / "cloudops-test.log"
    test_file.write_text("CloudOps S3 test")

    uploaded = []

    def mock_upload(file_path, bucket, object_name):
        uploaded.append((file_path, bucket, object_name))

    monkeypatch.setattr(
        "aws_s3.s3_client.upload_file",
        mock_upload
    )

    result = upload_file(
        str(test_file),
        "logs/cloudops-test.log"
    )

    assert result is True
    assert uploaded == [
        (str(test_file), BUCKET_NAME, "logs/cloudops-test.log")
    ]