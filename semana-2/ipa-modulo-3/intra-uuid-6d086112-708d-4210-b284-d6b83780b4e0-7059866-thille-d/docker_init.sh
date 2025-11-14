#!/bin/bash

# ============================
#  Docker Init Script - Postgres 15
# ============================

# --- Configurações ---
CONTAINER_NAME="postgres_db"
POSTGRES_USER="postgres"
POSTGRES_PASSWORD="0411T"
POSTGRES_DB="ningipoints"
POSTGRES_VERSION="15"
DATA_DIR="./data/postgres"
HOST_PORT=5432

# --- Cores ---
GREEN="\033[1;92m"
YELLOW="\033[38;5;226m"
RED="\033[1;31m"
BLUE="\033[38;5;45m"
NC="\033[0m" # Sem cor

# --- Funções auxiliares ---
function info() { echo -e "${BLUE}ℹ️  $1${NC}"; }
function success() { echo -e "${GREEN}✅ $1${NC}"; }
function warning() { echo -e "${YELLOW}⚠️  $1${NC}"; }
function error() { echo -e "${RED}❌ $1${NC}"; }

# --- Verificações iniciais ---
info "Verificando se o Docker está instalado..."
if ! command -v docker &> /dev/null; then
  error "Docker não encontrado. Instale o Docker antes de continuar."
  exit 1
fi
success "Docker encontrado."

info "Verificando se o Docker está em execução..."
if ! docker info &> /dev/null; then
  error "O Docker não está rodando. Inicie o serviço e tente novamente."
  exit 1
fi
success "Docker está ativo."

# --- Preparação do diretório de dados ---
info "Preparando diretório de dados..."
mkdir -p "$DATA_DIR"
success "Diretório de dados pronto em: $DATA_DIR"

# --- Verificar container existente ---
if [ "$(docker ps -aq -f name=^${CONTAINER_NAME}$)" ]; then
  warning "O container '${CONTAINER_NAME}' já existe. Removendo..."
  docker stop "$CONTAINER_NAME"
  docker rm "$CONTAINER_NAME"
  success "Container antigo removido."
fi

# --- Rodar o container ---
info "Iniciando o container '${CONTAINER_NAME}' com Postgres v.${POSTGRES_VERSION}..."
docker run -d --name ${CONTAINER_NAME} \
  -e POSTGRES_USER=${POSTGRES_USER} \
  -e POSTGRES_PASSWORD=${POSTGRES_PASSWORD} \
  -e POSTGRES_DB=${POSTGRES_DB} \
  -p ${HOST_PORT}:${HOST_PORT} postgres:${POSTGRES_VERSION}

# --- Verificar se subiu corretamente ---
if [ $? -eq 0 ]; then
  success "PostgreSQL iniciado com sucesso! 🚀"
  echo -e "${BLUE}📦 Container:${NC} ${CONTAINER_NAME}"
  echo -e "${BLUE}🔌 Porta:${NC} ${HOST_PORT}"
  echo -e "${BLUE}🗄️ Banco:${NC} ${POSTGRES_DB}"
  echo -e "${BLUE}👤 Usuário:${NC} ${POSTGRES_USER}"
else
  error "Falha ao iniciar o container. Verifique os logs do Docker."
  exit 1
fi
