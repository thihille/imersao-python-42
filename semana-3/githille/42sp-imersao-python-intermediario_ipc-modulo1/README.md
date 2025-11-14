# 42sp-imersao-python-intermediario_ipc-modulo1

#### Projeto executado em linux ubuntu
### Startar o Docker com localstack + S3 + DynamoDB

rode no terminal
# > docker run -d -p 4566:4566 -p 4571:4571 -e SERVICES=s3,dynamodb --name localstack localstack/localstack

Se tiver container do localstack parado, pode remover todos e recriar novamente:
> docker rm localstack

Se for reutilizar, não precisa recriar:
> docker start localstack

Se precisar criar um container com outro nome, na primeira linha docker run... altere --name localstack, ex:
> --name localstack2

> Você pode pedir para a IA criar um script start_localstack.sh (exemplo na pasta do exercicio) já com S3 
e DynamoDB sem precisar ficar digitando os comandos longos todas as vezes.

*Obs: rode o comando na pasta do exercicio para habilitar o arquivo para execução: 
> chmod +x start_localstack.sh  

falta colocar aqui como cadastrar as variaveis da AWS no terminal.

Após subir o Docker, teste se está rodando:
> aws --endpoint-url=http://localhost:4566 s3 ls
> aws --endpoint-url=http://localhost:4566 dynamodb list-tables

Verifique se existe a tabela criada pelo terminal:
> aws --endpoint-url=http://localhost:4566 dynamodb list-tables

Para confirmar que a tabela foi removida:
> aws --endpoint-url=http://localhost:4566 dynamodb describe-table --table-name Usuarios


EX06:
> aws --endpoint-url=$END_POINT_URL dynamodb list-tables

----------------------------------------------------------------------------

Comandos executados:

Bucket:
s3://42sp-thille-d-bucket/

Nome do Bucket:
42sp-thille-d-bucket

Sempre executar na pasta do exercicio:

---- Verificar as permissões dos arquivos
ls -l *.sh

--- Dar permissão de leitura e escrita para os arquivos.sh
chmod +x *.sh

---- Rodar arquivos shell (.sh)
Primeiro dar a permissão acima, todos os arquivos com 
extensão .sh no diretório atual recebem permissão de execução.
Você poderá executar os .sh diretamente pelo terminal, ex: ./list_objects.sh

----------------------------------------------------------------------------


---- Listar os buckets
aws --endpoint-url=http://localhost:4566 s3 ls

---- Criar um bucket
aws --endpoint-url=http://localhost:4566 s3 mb s3://nome-do-bucket

---- Listar arquivos do bucket
aws --endpoint-url=http://localhost:4566 s3 ls s3://nome-do-bucket

---- 




ex05:

executar o comando antes de chamar o arquivo para criar a tabela:

(virtual_env) > 
aws dynamodb create-table \
    --table-name Usuarios \
    --attribute-definitions AttributeName=id,AttributeType=S \
    --key-schema AttributeName=id,KeyType=HASH \
    --provisioned-throughput ReadCapacityUnits=5,WriteCapacityUnits=5 \
    --endpoint-url http://localhost:4566

após criar a tabela, execute o comando abaixo:



para listar tabelas:
(virtual_env) > aws dynamodb list-tables --endpoint-url http://localhost:4566







# Criar o virtual environment
python3 -m venv virtual_env

# Ativar o venv
source virtual_env/bin/activate

# Instalar pacotes do requirements.txt (se existir)
pip install -r requirements.txt





Subir o Localstack no Docker
docker run -d -p 4566:4566 -p 4571:4571 localstack/localstack
Depois, verifique o status do Localstack:
localstack status

Passo 3 – Testar S3 no Localstack
aws --endpoint-url=http://localhost:4566 s3 ls

Passo 4 – Criar e listar buckets

Assumindo que você já tem os scripts create_buckets.sh e list_buckets.sh:

# Dar permissão de execução
chmod +x create_buckets.sh list_buckets.sh

# Criar bucket
./create_buckets.sh

# Listar buckets
./list_buckets.sh


2:
docker run -d -p 4566:4566 -p 4571:4571 localstack/localstack
localstack status



aws --endpoint-url=http://localhost:4566 s3 ls



chmod +x create_buckets.sh list_buckets.sh
./create_buckets.sh






Antes de rodar seus scripts, execute:

bash
source dev.env
Isso vai exportar as variáveis para sua sessão atual. Você pode confirmar com:

bash
echo $ENV
Se aparecer dev, está correto.








limpar: 

docker ps -a  
docker stop nomedocker
docker rm nomedocker

docker rmi modulo-3-dev localstack/localstack:latest
rm -rf localstack-data
docker network prune -f


✅ Como carregar o ambiente
Sempre que abrir um terminal novo, rode:

bash
cd /nfs/homes/thille-d/semana-3/modulo-3
source dev.env
Depois disso, qualquer script em ex01, ex02, ex03 vai funcionar porque as variáveis de ambiente estarão disponíveis.

🚀 Teste rápido
Vá para a raiz e carregue:

bash
source dev.env
Confirme:

bash
echo $ENV
Deve mostrar dev.

Agora vá para ex01 ou ex02 e rode seus scripts normalmente:

bash
cd ex01
./list_buckets.sh


Exercício 1 — Buckets S3
📂 Preparação
Certifique-se de estar na pasta ex01 e que os scripts tenham permissão de execução:

bash
cd ex01
chmod +x *.sh
🚀 Comandos principais
Criar bucket
bash
./create_buckets.sh
Listar buckets

Exercício 2 — Objetos S3
📂 Preparação
Certifique-se de estar na pasta ex02 e que os scripts tenham permissão de execução:

bash
cd ex02
chmod +x *.sh
Crie o arquivo de teste:

bash
echo "Conteúdo de teste" > meuarquivo.txt
🚀 Comandos principais
Upload de objeto
bash
./upload_object.sh
Listar objetos
bash
./list_objects.sh
Download de objeto
bash
./download_object.sh
Remover objeto
bash
./remove_object.sh
Exercício 3 — Upload de arquivos na nuvem (boto3)
📂 Preparação
Certifique-se de estar na pasta ex03 e que o pacote boto3 esteja instalado no virtualenv:

bash
cd ex03
pip install boto3
Executar o decode.py
bash
python3 decode.py "42sp-thille-d-bucket" "sample_images/image.txt"
Saída esperada:

Code
'image.jpg' saved on bucket '42sp-thille-d-bucket'!
Listar objetos para confirmar
bash
aws --endpoint-url=$END_POINT_URL s3 ls s3://42sp-thille-d-bucket


Exercício 4 — DynamoDB Table
📂 Preparação
Certifique-se de estar na pasta ex04 e que o arquivo create_table.sh já está com permissão de execução:

bash
cd ex04
chmod +x create_table.sh
🚀 Comandos principais
Criar a tabela
bash
./create_table.sh
Listar tabelas existentes
bash
aws --endpoint-url=$END_POINT_URL dynamodb list-tables
Descrever a tabela Usuarios
bash
aws --endpoint-url=$END_POINT_URL dynamodb describe-table --table-name Usuarios
Excluir a tabela Usuarios
bash
aws --endpoint-url=$END_POINT_URL dynamodb delete-table --table-name Usuarios


Exercício 5 — DynamoDB CRUD
📂 Preparação
Certifique-se de estar na pasta ex05 e que o pacote boto3 esteja instalado no seu virtualenv:

bash
cd ex05
pip install boto3
A tabela Usuarios já deve existir (criada no exercício 4). Confirme com:

bash
aws --endpoint-url=$END_POINT_URL dynamodb list-tables
Saída esperada:

json
{
    "TableNames": ["Usuarios"]
}
📂 Arquivo users.csv
Crie o arquivo users.csv dentro da pasta ex05 com o seguinte conteúdo:

csv
id,name
u304,Gag Halfrunt
u101,Arthur Dent
u102,Ford Prefect
u202,Ingrid Guimaraes
🚀 Comandos principais
Carregar dados do CSV na tabela
bash
python3 dynamo_crud.py load users.csv
Saída esperada:

Code
Carregando dados de users.csv
Inserindo usuário: {'id': 'u304', 'name': 'Gag Halfrunt'}
...
Dados carregados com sucesso.
Recuperar usuário pelo ID
bash
python3 dynamo_crud.py retrieve u304
Saída esperada:

Code
Usuário encontrado: {'id': 'u304', 'name': 'Gag Halfrunt'}
Atualizar nome de usuário
bash
python3 dynamo_crud.py update u304 "Novo Nome"
Saída esperada:

Code
Usuário u304 atualizado para nome = 'Novo Nome'
Excluir usuário
bash
python3 dynamo_crud.py delete u304
Saída esperada:

Code
Usuário u304 removido.


Exercício 6 — DynamoDB + S3
📂 Preparação
Certifique-se de estar na pasta ex06 e que os pacotes boto3 e uuid estejam disponíveis no seu virtualenv:

bash
cd ex06
pip install boto3
A tabela Usuarios já deve existir (criada no exercício 4). Confirme com:

bash
aws --endpoint-url=$END_POINT_URL dynamodb list-tables
Saída esperada:

json
{
    "TableNames": ["Usuarios"]
}
O bucket S3 também deve existir (criado no exercício 1). Confirme com:

bash
aws --endpoint-url=$END_POINT_URL s3 ls


🚀 Comandos principais
Carregar dados do CSV na tabela e salvar imagens no bucket
bash
python3 dynamo_crud.py load users_with_documents.csv
Saída esperada:

Code
Carregando dados de users_with_documents.csv
Inserido usuário u882 com chave <uuid>.jpg
Inserido usuário u903 com chave <uuid>.jpg
Dados carregados com sucesso.
Recuperar usuário pelo ID
bash
python3 dynamo_crud.py retrieve u882
Saída esperada:

Code
Usuário encontrado: {'id': 'u882', 'name': 'Zaphod Beeblebrox', 'document_key': 'dddc0d36-87f8-464f-b58f-1b5cdbd1e618.jpg'}
Atualizar nome de usuário
bash
python3 dynamo_crud.py update u882 "Novo Nome"
Saída esperada:

Code
Usuário u882 atualizado para nome = 'Novo Nome'
Excluir usuário
bash
python3 dynamo_crud.py delete u882
Saída esperada:

Code
Usuário u882 removido.
📂 Verificação no bucket
Liste os objetos para confirmar que as imagens foram salvas:

bash
aws --endpoint-url=$END_POINT_URL s3 ls s3://42sp-thille-d-bucket
👉 Com esses comandos você cobre todo o ciclo CRUD integrado com S3:

Load → insere usuários e salva imagens no bucket.

Retrieve → consulta usuário e mostra a chave da imagem.

Update → altera o nome.

Delete → remove o usuário.




📂 Passo 0 — Ambiente
Criar e ativar virtualenv
bash
python3 -m venv virtual_env
source virtual_env/bin/activate
Instalar dependências
bash
pip install -r requirements.txt
📂 Passo 1 — Subir Localstack
bash
docker run -d -p 4566:4566 -p 4571:4571 localstack/localstack
localstack status
Verifique se está rodando:

bash
aws --endpoint-url=http://localhost:4566 s3 ls
📂 Passo 2 — Carregar variáveis de ambiente
Na raiz do projeto:

bash
source dev.env
echo $ENV   # deve mostrar "dev"
📂 Passo 3 — Exercícios
Exercício 1 — Buckets S3
bash
cd ex01
chmod +x *.sh
./create_buckets.sh
./list_buckets.sh
aws --endpoint-url=$END_POINT_URL s3 rb s3://42sp-SEU_LOGIN-bucket --force
Exercício 2 — Objetos S3
bash
cd ex02
chmod +x *.sh
echo "Conteúdo de teste" > meuarquivo.txt
./upload_object.sh
./list_objects.sh
./download_object.sh
./remove_object.sh
Exercício 3 — Upload com boto3
bash
cd ex03
pip install boto3
mkdir -p sample_images
base64 sample.jpg > sample_images/image.txt
python3 decode.py "42sp-SEU_LOGIN-bucket" "sample_images/image.txt"
aws --endpoint-url=$END_POINT_URL s3 ls s3://42sp-SEU_LOGIN-bucket
Exercício 4 — DynamoDB Table
bash
cd ex04
chmod +x create_table.sh
./create_table.sh
aws --endpoint-url=$END_POINT_URL dynamodb list-tables
aws --endpoint-url=$END_POINT_URL dynamodb describe-table --table-name Usuarios
aws --endpoint-url=$END_POINT_URL dynamodb delete-table --table-name Usuarios
Exercício 5 — DynamoDB CRUD
bash
cd ex05
pip install boto3
aws --endpoint-url=$END_POINT_URL dynamodb list-tables
cat > users.csv <<EOF
id,name
u304,Gag Halfrunt
u101,Arthur Dent
u102,Ford Prefect
u202,Ingrid Guimaraes
EOF

python3 dynamo_crud.py load users.csv
python3 dynamo_crud.py retrieve u304
python3 dynamo_crud.py update u304 "Novo Nome"
python3 dynamo_crud.py delete u304
Exercício 6 — DynamoDB + S3
bash
cd ex06
pip install boto3
aws --endpoint-url=$END_POINT_URL dynamodb list-tables
aws --endpoint-url=$END_POINT_URL s3 ls

cat > users_with_documents.csv <<EOF
id,name,document
u882,Zaphod Beeblebrox,<base64_da_imagem>
u903,Trillian,<base64_da_imagem>
EOF

python3 dynamo_crud.py load users_with_documents.csv
python3 dynamo_crud.py retrieve u882
python3 dynamo_crud.py update u882 "Novo Nome"
python3 dynamo_crud.py delete u882
aws --endpoint-url=$END_POINT_URL s3 ls s3://42sp-thille-d-bucket 
📂 Passo 4 — Limpeza
bash
docker ps -a
docker stop <container_id>
docker rm <container_id>
docker rmi localstack/localstack:latest
rm -rf localstack-data
docker network prune -f
🔑 O que estava faltando
Ordem clara: subir Localstack → carregar dev.env → criar bucket → criar tabela → rodar scripts.

Validação: sempre listar buckets/tabelas antes de rodar scripts para evitar NoSuchBucket ou ResourceNotFoundException.

Exemplos prontos de CSV: já com cabeçalho e conteúdo.

Limpeza: comandos para resetar containers e dados.