#!/bin/bash
# Script para remover um objeto do bucket no LocalStack

BUCKET_NAME="42sp-amonteir-bucket"
FILE="meuarquivo.txt"

AWS_ENDPOINT=${AWS_ENDPOINT_URL:-http://localhost:4566}

# Remove o objeto
aws s3 rm "s3://$BUCKET_NAME/$FILE" --endpoint-url "$AWS_ENDPOINT"

echo "Arquivo '$FILE' removido do bucket '$BUCKET_NAME'."
