#!/bin/bash
# Script para remover um objeto de um bucket S3 no LocalStack

BUCKET_NAME="42sp-thille-d-bucket"
OBJECT_NAME="upload_arquivo.txt"  # nome do objeto que você quer remover

echo "Verificando se o objeto $OBJECT_NAME existe em s3://$BUCKET_NAME ..."

# Verifica se o objeto existe
aws --endpoint-url=http://localhost:4566 s3 ls "s3://$BUCKET_NAME/$OBJECT_NAME" > /dev/null 2>&1

if [ $? -eq 0 ]; then
    echo "Objeto encontrado. Removendo..."
    aws --endpoint-url=http://localhost:4566 s3 rm "s3://$BUCKET_NAME/$OBJECT_NAME"
    if [ $? -eq 0 ]; then
        echo "Objeto removido com sucesso!"
    else
        echo "Falha ao remover objeto!"
    fi
else
    echo "O bucket não possui o objeto '$OBJECT_NAME' para ser deletado."
fi
