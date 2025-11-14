#!/bin/bash
# Script para criar um bucket no LocalStack usando AWS CLI

# Troque SEU_LOGIN pelo seu login ou identificador
BUCKET_NAME="42sp-amonteir-bucket"

# Endpoint do LocalStack
AWS_ENDPOINT=${AWS_ENDPOINT_URL:-http://localhost:4566}

# Cria o bucket
aws s3api create-bucket \
    --bucket "$BUCKET_NAME" \
    --region us-east-1 \
    --endpoint-url "$AWS_ENDPOINT"

# Aguarda um pouco para garantir que o bucket foi criado
sleep 2

echo "Bucket '$BUCKET_NAME' criado com sucesso!"
