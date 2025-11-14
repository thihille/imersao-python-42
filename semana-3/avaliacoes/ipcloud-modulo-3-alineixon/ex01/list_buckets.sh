#!/bin/bash
# Script para listar buckets no LocalStack usando AWS CLI

# AWS_ENDPOINT=${AWS_ENDPOINT_URL:-http://localhost:4566}

# aws s3api list-buckets \
#     --region us-east-1 \
#     --endpoint-url "$AWS_ENDPOINT" \
#     | jq '.Buckets[].Name'


AWS_ENDPOINT=http://localhost:4566

echo "Listando buckets disponiveis"
aws s3api list-buckets --endpoint-url "$AWS_ENDPOINT"