import base64
import boto3
import os
import uuid

def save_image_to_s3(bucket_name, base64_data):
    # Gera nome único para o arquivo
    unique_filename = f"{uuid.uuid4()}.jpg"

    # Decodifica base64
    image_data = base64.b64decode(base64_data)

    # Cliente S3
    s3 = boto3.client(
        "s3",
        endpoint_url=os.getenv("AWS_ENDPOINT_URL"),
        region_name=os.getenv("AWS_DEFAULT_REGION"),
        aws_access_key_id=os.getenv("AWS_ACCESS_KEY_ID"),
        aws_secret_access_key=os.getenv("AWS_SECRET_ACCESS_KEY"),
        aws_session_token=os.getenv("AWS_SESSION_TOKEN"),
    )

    # Upload para o bucket
    s3.put_object(Bucket=bucket_name, Key=unique_filename, Body=image_data)

    return unique_filename
