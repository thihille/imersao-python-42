#!/bin/bash

# Para todos os containers em execução
docker stop $(docker ps -q)

# Remove todos os containers (parados ou recém-parados)
docker rm $(docker ps -aq)

echo "Todos os containers foram removidos com sucesso!"
