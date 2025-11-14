#!/bin/bash

# Substitua SEU_LOGIN pelo seu login, ex: 42sp-jose-bucket
BUCKET_NAME="42sp-thille-d-bucket"
ENDPOINT_URL="http://localhost:4566"

echo "Criando bucket: $BUCKET_NAME ..."

aws s3api create-bucket \
  --bucket "$BUCKET_NAME" \
  --endpoint-url "$ENDPOINT_URL"

if [ $? -eq 0 ]; then
  echo "Aguardando a criação do bucket..."
  aws s3api wait bucket-exists \
    --bucket "$BUCKET_NAME" \
    --endpoint-url "$ENDPOINT_URL"
  echo "✅ Bucket '$BUCKET_NAME' criado com sucesso!"
else
  echo "❌ Falha ao criar bucket."
fi
