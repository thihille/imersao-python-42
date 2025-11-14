#!/bin/bash
# Script para enviar um arquivo para um bucket S3 no LocalStack

BUCKET_NAME="42sp-thille-d-bucket"
FILE_PATH="./upload_arquivo.txt"
OBJECT_NAME=$(basename "$FILE_PATH")

echo "Enviando $FILE_PATH para s3://$BUCKET_NAME/$OBJECT_NAME ..."
aws --endpoint-url=http://localhost:4566 s3 cp "$FILE_PATH" "s3://$BUCKET_NAME/$OBJECT_NAME"

if [ $? -eq 0 ]; then
    echo "Upload concluído com sucesso!"
else
    echo "Falha no upload!"
fi
