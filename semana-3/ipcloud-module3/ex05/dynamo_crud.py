import boto3
import csv
import sys

# ------------------ Configuração DynamoDB ------------------
dynamodb = boto3.resource(
    "dynamodb",
    endpoint_url="http://localhost:4566",
    aws_access_key_id="test",
    aws_secret_access_key="test",
    region_name="us-east-1"
)

table = dynamodb.Table("Usuarios")

# ------------------ Funções CRUD ------------------

def load_users(csv_file):
    """Carrega usuários de um arquivo CSV para a tabela DynamoDB."""
    print(f"Carregando dados de {csv_file}")
    with open(csv_file, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            table.put_item(Item={
                "id": row["id"],
                "name": row["name"]
            })
    print("Dados carregados com sucesso.")

def retrieve_user(user_id):
    """Recupera um usuário pelo ID."""
    response = table.get_item(Key={"id": user_id})
    if "Item" in response:
        print(f"Usuário encontrado: {response['Item']}")
    else:
        print(f"Usuário {user_id} não encontrado.")

def delete_user(user_id):
    """Remove um usuário pelo ID."""
    table.delete_item(Key={"id": user_id})
    print(f"Usuário {user_id} removido.")

def update_user(user_id, new_name):
    """Atualiza o nome de um usuário existente."""
    table.update_item(
        Key={"id": user_id},
        UpdateExpression="SET #nm = :val",
        ExpressionAttributeNames={"#nm": "name"},
        ExpressionAttributeValues={":val": new_name}
    )
    print(f"Usuário {user_id} atualizado para nome = '{new_name}'")

# ------------------ Dispatcher ------------------

def main():
    if len(sys.argv) < 2:
        print("Uso: python3 dynamo_crud.py [load|retrieve|delete|update] ...")
        sys.exit(1)

    command = sys.argv[1]

    if command == "load" and len(sys.argv) == 3:
        load_users(sys.argv[2])
    elif command == "retrieve" and len(sys.argv) == 3:
        retrieve_user(sys.argv[2])
    elif command == "delete" and len(sys.argv) == 3:
        delete_user(sys.argv[2])
    elif command == "update" and len(sys.argv) == 4:
        update_user(sys.argv[2], sys.argv[3])
    else:
        print("Comando inválido ou parâmetros incorretos.")

if __name__ == "__main__":
    main()
