from models import Base, engine

def create_tables():
    """
        Cria as tabelas no banco se não existirem.
    """
    try:
        Base.metadata.create_all(engine)
        print("Tabelas criadas (ou já existentes) com sucesso!")
    except Exception as e:
        print(f"Erro ao criar tabelas: {e}")

if __name__ == "__main__":
    create_tables()
