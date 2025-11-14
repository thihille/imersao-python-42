
#! /bin/bash
# Start a simple HTTP server serving files from the 'rotas' directory on port 8000
# Usage: ./http_server.sh
# The server can be accessed at http://localhost:8000
# curl localhost:8000/user.json o comando deve abrir o arquivo user.json
# Caso a porta fique ocupada, execute lsof -i :8000 para ver o PID do processo que está usando a porta
# e mate o processo com kill -9 <PID>


python3 -m http.server 8000 --directory ./rotas


