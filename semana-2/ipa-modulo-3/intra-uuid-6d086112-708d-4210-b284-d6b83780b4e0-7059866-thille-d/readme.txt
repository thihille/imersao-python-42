Rodando o projeto passo-a-passo:

- Inicie o ambiente virtual: (no terminal digite)
    - python3 -m venv virtual_env (criou ambiente virtual)
    - source virtual_env/bin/activate (inicia o ambiente virtual)
    - precisa aparecer no terminal: (virtual_env) _ 

- Com o Ambiente virtual habilitado, instale as dependências na raiz do projeto:
    - pip install -r requirements.txt
        - Ou você pode executar as dependências dentro de cada exercício via requirements.txt
        - Ou instale manualmente cada 1 dependência (veja requirements.txt)
    - Você pode verificar se foram instalados as dependências (pip list ou pip show fastapi)
    - Siga para o próximo passo

- Entre na pasta do exercício desejado e execute:
- Iniciando com o Container Docker:
docker run -d --name postgres_db \
  -e POSTGRES_USER=postgres \
  -e POSTGRES_PASSWORD=0411T \
  -e POSTGRES_DB=ningipoints \
  -p 5432:5432 postgres:15

- Se existir, basta startar o container: docker start postgres_db
- Senão estiver com o ambiente virtual habilitado, habilite-o
- Entre em cada exercício ex:
    - cd ex01
    - python3 models.py
    - execute para startar o servidor: uvicorn api:app --reload


Exercício 01
- Após a instalação das deps, execute os comandos abaixo:
- 
