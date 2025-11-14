


Abrindo o terminal e carregando ambiente virtual:
> source virtual_env/bin/activate

Torne os arquivos executáveis como um programa (ex05):
> (virtual_env): chmod +x users.csv
> (virtual_env): chmod +x users_with_documents.csv

Configure as variáveis de ambiente da AWS (Localstack), dentro da pasta raiz do ipcloud-module3, rode:
> (virtual_env): source dev.env

-----------------------------------------------------------------

Buscando usuario pelo ID:
> (virtual_env): python3 dynamo_crud.py retrieve u304

Deletando um usuario:
> (virtual_env): python3 dynamo_crud.py delete u304

Cadastrando/Atualizando nome do usuário:
> (virtual_env): python3 dynamo_crud.py update u304 "Novo Nome"


-----------------------------------------------------------------


Extras:
Executando arquivos .sh