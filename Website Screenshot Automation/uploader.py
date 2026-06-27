import os
import boto3
from botocore.client import Config

from config import (
    R2_ACCESS_KEY,
    R2_SECRET_KEY,
    BUCKET_NAME,
    ENDPOINT_URL,
    PUBLIC_URL
)

class R2Uploader:

    def __init__(self):

        self.client = boto3.client(
            "s3",
            endpoint_url=ENDPOINT_URL,
            aws_access_key_id=R2_ACCESS_KEY,
            aws_secret_access_key=R2_SECRET_KEY,
            region_name="auto",
            config=Config(signature_version="s3v4")
        )

    def upload(self, filepath):

        filename = os.path.basename(filepath)

        self.client.upload_file(
            Filename=filepath,
            Bucket=BUCKET_NAME,
            Key=filename,
            ExtraArgs={
                "ContentType": "image/png"
            }
        )

        return PUBLIC_URL.rstrip("/") + "/" + filename