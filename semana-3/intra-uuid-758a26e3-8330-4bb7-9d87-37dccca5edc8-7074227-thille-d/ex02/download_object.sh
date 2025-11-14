#!/bin/bash
# Script para baixar um objeto de um bucket S3 no LocalStack

# Opção 1
BUCKET_NAME="42sp-thille-d-bucket"

OBJECT_NAME="upload_arquivo.txt"   # nome do objeto que você quer baixar
DOWNLOAD_PATH="./download_arquivo.txt"  # caminho local onde o arquivo será salvo

# Opção 2
# Gera o nome do arquivo com timestamp curto AAAAMMDDHHMM_upload_arquivo.txt para nunca sobrescrever o arquivo baixado.
# TIMESTAMP=$(date +"%Y%m%d%H%M")
# DOWNLOAD_PATH="./${TIMESTAMP}_${OBJECT_NAME}"

echo "Baixando arquivo s3://$BUCKET_NAME/$OBJECT_NAME ..."

# Verifica se o objeto existe antes de tentar baixar
aws --endpoint-url=http://localhost:4566 s3 ls "s3://$BUCKET_NAME/$OBJECT_NAME" > /dev/null 2>&1

if [ $? -eq 0 ]; then
    aws --endpoint-url=http://localhost:4566 s3 cp "s3://$BUCKET_NAME/$OBJECT_NAME" "$DOWNLOAD_PATH"
    if [ $? -eq 0 ]; then
        echo "Download concluído com sucesso!"
    else
        echo "Falha ao realizar o download!"
    fi
else
    echo "O objeto '$OBJECT_NAME' não existe no bucket $BUCKET_NAME."
fi
