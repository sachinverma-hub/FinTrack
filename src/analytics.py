## Step 25.82 – Create Analytics Module
## Step 25.82.1 – Import Database Module
from src import database
##Step 25.82.2 – Create calculate_total_income()
def calculate_total_income():
    query = """
        SELECT COALESCE(SUM(amount), 0)
        FROM transactions
        WHERE LOWER(transaction_type) = 'income';
    """

    result = database.fetch_query(query)

    return float(result[0][0])
## Step 25.82.3 – Create calculate_total_expenses()
def calculate_total_expenses():
    query = """
        SELECT COALESCE(SUM(amount), 0)
        FROM transactions
        WHERE LOWER(transaction_type) = 'expense';
    """

    result = database.fetch_query(query)

    return float(result[0][0])
## Step 25.82.4 – Create calculate_total_savings()
def calculate_total_savings():
    total_income = calculate_total_income()
    total_expenses = calculate_total_expenses()

    return total_income - total_expenses
## Step 25.82.5 – Create calculate_category_expenses()
def calculate_category_expenses():
    query = """
        SELECT INITCAP(category_name), total_amount
        FROM (
            SELECT LOWER(TRIM(category)) AS category_name,
                   SUM(amount) AS total_amount
            FROM transactions
            WHERE LOWER(transaction_type) = 'expense'
            GROUP BY LOWER(TRIM(category))
        ) AS category_summary
        ORDER BY total_amount DESC;
    """

    return database.fetch_query(query)
    
## Step 25.82.6 – Create show_financial_summary()
def show_financial_summary():
    total_income = calculate_total_income()
    total_expenses = calculate_total_expenses()
    total_savings = calculate_total_savings()

    print("\n===== FINANCIAL SUMMARY =====")
    print(f"Total Income: ₹{total_income:.2f}")
    print(f"Total Expenses: ₹{total_expenses:.2f}")
    print(f"Total Savings: ₹{total_savings:.2f}")