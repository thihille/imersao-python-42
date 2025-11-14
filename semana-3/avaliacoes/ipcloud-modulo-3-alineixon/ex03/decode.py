import sys
import base64
import boto3
import os

def main():
    if len(sys.argv) != 3:
        print("Uso: python3 decode.py <bucket_name> <base64_file_path>")
        sys.exit(1)

    bucket_name = sys.argv[1]
    base64_file_path = sys.argv[2]

    # Nome fixo para a imagem decodificada
    output_filename = "image.jpg"

    # Ler conteúdo base64
    try:
        with open(base64_file_path, "r") as f:
            encoded_data = f.read()
    except FileNotFoundError:
        print(f"Arquivo {base64_file_path} não encontrado.")
        sys.exit(1)

    # Decodificar base64
    try:
        image_data = base64.b64decode(encoded_data)
    except Exception as e:
        print(f"Erro ao decodificar base64: {e}")
        sys.exit(1)

    # Inicializar cliente S3 (usa variáveis do dev.env)
    s3 = boto3.client(
        "s3",
        endpoint_url=os.getenv("AWS_ENDPOINT_URL"),
        region_name=os.getenv("AWS_DEFAULT_REGION"),
        aws_access_key_id=os.getenv("AWS_ACCESS_KEY_ID"),
        aws_secret_access_key=os.getenv("AWS_SECRET_ACCESS_KEY"),
        aws_session_token=os.getenv("AWS_SESSION_TOKEN"),
    )

    # Upload direto para o bucket
    try:
        s3.put_object(Bucket=bucket_name, Key=output_filename, Body=image_data)
        print(f"'{output_filename}' saved on bucket '{bucket_name}'!")
    except Exception as e:
        print(f"Erro ao salvar no bucket: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
