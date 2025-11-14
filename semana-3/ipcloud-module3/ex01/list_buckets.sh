#!/bin/bash

ENDPOINT_URL="http://localhost:4566"

echo "Listando buckets disponíveis..."
aws s3api list-buckets --endpoint-url "$ENDPOINT_URL"
