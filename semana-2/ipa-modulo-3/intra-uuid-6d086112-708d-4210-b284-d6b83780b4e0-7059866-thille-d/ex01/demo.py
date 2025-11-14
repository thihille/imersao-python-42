from sqlalchemy.orm import sessionmaker
from models import engine, Account, Operation, OperationType

Session = sessionmaker(bind=engine)
session = Session()

def create_demo_data():
    """
        Cria contas e operações de exemplo.
    """
    session.query(Operation).delete()
    session.query(Account).delete()
    session.commit()

    account1 = Account(name="Alice", email="alice@example.com")
    account2 = Account(name="Bob", email="bob@example.com")
    session.add_all([account1, account2])
    session.commit()

    operations = [
        Operation(account_id=account1.id, operation=OperationType.credit, amount=1000),
        Operation(account_id=account1.id, operation=OperationType.debit, amount=300),
        Operation(account_id=account2.id, operation=OperationType.credit, amount=500),
        Operation(account_id=account2.id, operation=OperationType.debit, amount=150),
    ]
    session.add_all(operations)
    session.commit()

def values_balance():
    """
        Exibe o saldo atual das contas.
    """
    print("\n Saldos das contas:")
    accounts = session.query(Account).all()

    for account in accounts:
        credit = sum(op.amount for op in account.operations if op.operation == OperationType.credit)
        debit = sum(op.amount for op in account.operations if op.operation == OperationType.debit)
        balance = credit - debit
        print(f"- {account.name}: saldo = {balance}")

if __name__ == "__main__":
    create_demo_data()
    values_balance()
