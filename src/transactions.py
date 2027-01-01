## Step 25.76.1 – Create Transactions Module
## Step 25.76.2 – Import Database Module
from src import database
## Step 25.76.3 – Create save_transaction()
def save_transaction(category, amount, transaction_type, description):
    query = """
        INSERT INTO transactions
        (category, amount, transaction_type, description)
        VALUES (%s, %s, %s, %s);
    """

    params = (category, amount, transaction_type, description)

    return database.execute_query(query, params)
## Step 25.77 – Create add_transaction()
def add_transaction():
    category = input("Enter category: ").strip()
    amount = input("Enter amount: ").strip()
    transaction_type = input("Enter type (Income/Expense): ").strip().title()
    description = input("Enter description: ").strip()

    if not category or not amount or not transaction_type:
        print("All required fields must be filled!")
        return

    try:
        amount = float(amount)
    except ValueError:
        print("Please enter a valid amount!")
        return

    if amount <= 0:
        print("Amount must be greater than zero!")
        return

    if transaction_type not in ["Income", "Expense"]:
        print("Type must be Income or Expense!")
        return

    try:
        rows = save_transaction(
            category, amount, transaction_type, description
        )
        print("Transaction saved successfully!" if rows == 1 else "Transaction could not be saved.")

    except Exception as error:
        print("Error saving transaction:", error)
## Step 25.78 – Create display_transactions()
def display_transactions():
    query = """
        SELECT id, category, amount, transaction_type,
               transaction_date, description
        FROM transactions
        ORDER BY id;
    """

    try:
        records = database.fetch_query(query)

        if not records:
            print("No transactions found!")
            return

        for record in records:
            print(record)

    except Exception as error:
        print("Error displaying transactions:", error)        