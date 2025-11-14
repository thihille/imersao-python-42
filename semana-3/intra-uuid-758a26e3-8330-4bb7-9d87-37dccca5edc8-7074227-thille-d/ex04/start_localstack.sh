#!/bin/bash
# Script para iniciar o LocalStack com S3 e DynamoDB

CONTAINER_NAME="localstack"

echo "🔄 Iniciando LocalStack com S3 e DynamoDB..."

# Verifica se já existe um container com esse nome
if [ "$(docker ps -aq -f name=$CONTAINER_NAME)" ]; then
    echo "⚠️ Já existe um container chamado '$CONTAINER_NAME'."
    echo "👉 Parando e removendo o container antigo..."
    docker stop $CONTAINER_NAME > /dev/null 2>&1
    docker rm $CONTAINER_NAME > /dev/null 2>&1
fi

# Sobe o LocalStack em background (-d)
docker run -d -p 4566:4566 -p 4571:4571 \
  -e SERVICES=s3,dynamodb \
  --name $CONTAINER_NAME \
  localstack/localstack

if [ $? -eq 0 ]; then
    echo "✅ LocalStack iniciado com sucesso!"
    echo "👉 Acesse os serviços via: --endpoint-url=http://localhost:4566"
else
    echo "❌ Falha ao iniciar o LocalStack."
fi
