import os

from dotenv import load_dotenv

load_dotenv()

R2_ACCESS_KEY = os.getenv("R2_ACCESS_KEY")
R2_SECRET_KEY = os.getenv("R2_SECRET_KEY")

ACCOUNT_ID = os.getenv("ACCOUNT_ID")

BUCKET_NAME = os.getenv("BUCKET_NAME")

ENDPOINT_URL = os.getenv("ENDPOINT_URL")

PUBLIC_URL = os.getenv("PUBLIC_URL")

REGION = os.getenv("REGION", "auto")