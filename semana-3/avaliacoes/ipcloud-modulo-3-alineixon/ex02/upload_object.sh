#!/bin/bash
# Script para enviar um objeto para o bucket no LocalStack

BUCKET_NAME="42sp-amonteir-bucket"
FILE="meuarquivo.txt"

# Endpoint do LocalStack
AWS_ENDPOINT=${AWS_ENDPOINT_URL:-http://localhost:4566}

# Faz o upload do arquivo
aws s3 cp "$FILE" "s3://$BUCKET_NAME/" --endpoint-url "$AWS_ENDPOINT"

echo "Arquivo '$FILE' enviado para o bucket '$BUCKET_NAME' com sucesso!"
