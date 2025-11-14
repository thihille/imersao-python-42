#!/bin/bash

# Exibir informações da versão do Localstack
echo "LocalStack version: $(docker run --rm localstack/localstack version)"
echo "LocalStack build date: $(docker run --rm localstack/localstack date)"
echo "LocalStack build git hash: $(docker run --rm localstack/localstack git rev-parse HEAD)"

# Executar o Localstack em modo foreground (logs no terminal)
docker run \
  -p 4566:4566 \
  -p 4571:4571 \
  -v /run/user/$(id -u)/docker.sock:/var/run/docker.sock \
  localstack/localstack



# Dê permissão de execução:

# bash
# chmod +x run_localstack.sh
# Rode:

# bash
# ./run_localstack.sh
# Você verá algo como:

# Code
# LocalStack version: 3.0.0
# LocalStack build date: 2025-11-12
# LocalStack build git hash: abc1234
# Ready.
# 📝 Observações
# Esse script deixa o Localstack conectado ao terminal, mostrando logs em tempo real.

# Se quiser rodar em background (sem anexar ao terminal), basta adicionar -d:

# bash
# docker run -d \
#   -p 4566:4566 \
#   -p 4571:4571 \
#   -v /run/user/$(id -u)/docker.sock:/var/run/docker.sock \
#   localstack/localstack
# 👉 Assim você terá o ciclo completo:

# run_localstack.sh para subir o serviço

# dev.env para configurar credenciais falsas

# create_buckets.sh, list_buckets.sh, delete_buckets.sh para testar o S3