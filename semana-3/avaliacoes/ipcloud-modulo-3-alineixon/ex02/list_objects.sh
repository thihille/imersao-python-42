#!/bin/bash
# Script para listar objetos de um bucket no LocalStack

BUCKET_NAME="42sp-amonteir-bucket"

AWS_ENDPOINT=${AWS_ENDPOINT_URL:-http://localhost:4566}

echo "Listando objetos do bucket '$BUCKET_NAME':"
aws s3 ls "s3://$BUCKET_NAME/" --endpoint-url "$AWS_ENDPOINT"
