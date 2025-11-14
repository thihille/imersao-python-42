import sys
import base64
import boto3
import os

def main():
    # Verifica se os argumentos foram passados corretamente
    if len(sys.argv) != 3:
        print("Uso: python3 decode.py <bucket_name> <base64_file_path>")
        sys.exit(1)

    bucket_name = sys.argv[1]
    base64_file_path = sys.argv[2]

    # Nome fixo para a imagem decodificada
    image_name = "image.jpg"

    # Lê o arquivo codificado em base64
    try:
        with open(base64_file_path, "r") as f:
            base64_data = f.read()
    except FileNotFoundError:
        print(f"❌ Arquivo {base64_file_path} não encontrado.")
        sys.exit(1)

    # Decodifica o conteúdo base64
    try:
        image_bytes = base64.b64decode(base64_data)
    except Exception as e:
        print(f"❌ Erro ao decodificar base64: {e}")
        sys.exit(1)

    # Salva temporariamente a imagem local
    with open(image_name, "wb") as img_file:
        img_file.write(image_bytes)

    # Inicializa cliente S3 (usa credenciais configuradas no ambiente)
    s3 = boto3.client(
        "s3",
        endpoint_url="http://localhost:4566"  # importante para LocalStack
    )

    # Faz upload da imagem para o bucket
    try:
        s3.upload_file(image_name, bucket_name, image_name)
        print(f"'{image_name}' saved on bucket '{bucket_name}'!")
    except Exception as e:
        print(f"❌ Erro ao enviar para o bucket: {e}")
        sys.exit(1)

    # Remove o arquivo temporário local
    os.remove(image_name)

if __name__ == "__main__":
    main()
