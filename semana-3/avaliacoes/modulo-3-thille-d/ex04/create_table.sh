#!/bin/bash
# Script para criar a tabela DynamoDB "Usuarios" no LocalStack

echo "Criando a tabela DynamoDB..."

# Cria a tabela usando o arquivo JSON
aws --endpoint-url=http://localhost:4566 dynamodb create-table \
    --cli-input-json file://table_config.json

echo "Aguardando a tabela estar ativa..."
aws --endpoint-url=http://localhost:4566 dynamodb wait table-exists \
    --table-name Usuarios

echo "Tabela criada com sucesso."
