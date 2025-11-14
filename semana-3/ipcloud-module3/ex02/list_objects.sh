#!/bin/bash
# Script para listar objetos de um bucket S3 no LocalStack

BUCKET_NAME="42sp-thille-d-bucket"

echo "Listando objetos em s3://$BUCKET_NAME ..."

# Captura a saída do comando
OUTPUT=$(aws --endpoint-url=http://localhost:4566 s3 ls "s3://$BUCKET_NAME/")

# Verifica se o comando foi bem-sucedido
if [ $? -eq 0 ]; then
    if [ -z "$OUTPUT" ]; then
        echo "O bucket '$BUCKET_NAME' não possui arquivos."
    else
        echo "$OUTPUT"
        echo "Listagem concluída com sucesso!"
    fi
else
    echo "Falha ao listar objetos!"
fi
