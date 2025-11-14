#!/bin/bash

BUCKET_NAME="42sp-amonteir-bucket"

echo "Excluindo bucket $BUCKET_NAME ..."

# Se o bucket tiver objetos, usamos o comando 'rb' com --force
aws --endpoint-url=http://localhost:4566 s3 rb s3://$BUCKET_NAME --force

echo "Bucket '$BUCKET_NAME' excluído com sucesso!"


# 🚀 Como usar
# Dê permissão de execução:

# bash
# chmod +x delete_buckets.sh
# Crie o bucket:

# bash
# ./create_buckets.sh
# Liste os buckets:

# bash
# ./list_buckets.sh
# Exclua o bucket:

# bash
# ./delete_buckets.sh
# Confirme que foi removido:

# bash
# ./list_buckets.sh