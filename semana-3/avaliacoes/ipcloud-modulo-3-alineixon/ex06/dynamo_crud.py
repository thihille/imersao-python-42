import sys
import csv
import boto3
import os
import sys as system
import decode  # importa a função save_image_to_s3

# Ajusta limite de leitura do CSV para suportar imagens grandes
csv.field_size_limit(system.maxsize)

# DynamoDB
dynamodb = boto3.resource(
    "dynamodb",
    endpoint_url=os.getenv("AWS_ENDPOINT_URL"),
    region_name=os.getenv("AWS_DEFAULT_REGION"),
    aws_access_key_id=os.getenv("AWS_ACCESS_KEY_ID"),
    aws_secret_access_key=os.getenv("AWS_SECRET_ACCESS_KEY"),
    aws_session_token=os.getenv("AWS_SESSION_TOKEN"),
)

table = dynamodb.Table("Usuarios")

BUCKET_NAME = "42sp-amonteir-bucket"

# ------------------ Funções ------------------

def load_users(csv_path):
    print(f"Carregando dados de {csv_path}")
    with open(csv_path, newline="") as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            # Salva imagem no S3 e pega a chave
            document_key = decode.save_image_to_s3(BUCKET_NAME, row["document"])
            # Insere no DynamoDB
            table.put_item(Item={
                "id": row["id"],
                "name": row["name"],
                "document_key": document_key
            })
            print(f"Inserido usuário {row['id']} com chave {document_key}")
    print("Dados carregados com sucesso.")

def retrieve_user(user_id):
    response = table.get_item(Key={"id": user_id})
    if "Item" in response:
        print(f"Usuário encontrado: {response['Item']}")
    else:
        print(f"Usuário {user_id} não encontrado.")

def delete_user(user_id):
    table.delete_item(Key={"id": user_id})
    print(f"Usuário {user_id} removido.")

def update_user(user_id, new_name):
    table.update_item(
        Key={"id": user_id},
        UpdateExpression="SET #nm = :val",
        ExpressionAttributeNames={"#nm": "name"},
        ExpressionAttributeValues={":val": new_name},
    )
    print(f"Usuário {user_id} atualizado para nome = '{new_name}'")

# ------------------ Main ------------------

def main():
    if len(sys.argv) < 2:
        print("Uso: python3 dynamo_crud.py <comando> [args]")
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
        print("Comando inválido ou argumentos insuficientes.")

if __name__ == "__main__":
    main()
