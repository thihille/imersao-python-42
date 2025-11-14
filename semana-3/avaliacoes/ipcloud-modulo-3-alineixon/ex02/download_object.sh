#!/bin/bash
# Script para baixar um objeto do bucket no LocalStack

BUCKET_NAME="42sp-amonteir-bucket"
FILE="meuarquivo.txt"

AWS_ENDPOINT=${AWS_ENDPOINT_URL:-http://localhost:4566}

# Faz o download do objeto
aws s3 cp "s3://$BUCKET_NAME/$FILE" "./$FILE" --endpoint-url "$AWS_ENDPOINT"

echo "Arquivo '$FILE' baixado do bucket '$BUCKET_NAME'."
