##Step 25.84.2 – Import Required Modules
from src import database
from src import analytics
##Step 25.84.3 – Create generate_transaction_report()
def generate_transaction_report():
    query = """
        SELECT id, category, amount, transaction_type,
               transaction_date, description
        FROM transactions
        ORDER BY transaction_date DESC, id DESC;
    """

    records = database.fetch_query(query)

    if not records:
        print("No transactions available for report.")
        return

    print("\n========== TRANSACTION REPORT ==========")

    for record in records:
        print(
            f"ID: {record[0]} | "
            f"Category: {record[1]} | "
            f"Amount: ₹{record[2]:.2f} | "
            f"Type: {record[3]} | "
            f"Date: {record[4]} | "
            f"Description: {record[5]}"
        )

    print("========================================")
## Step 25.84.4 – Create generate_financial_summary_report()
def generate_financial_summary_report():
    total_income = analytics.calculate_total_income()
    total_expenses = analytics.calculate_total_expenses()
    total_savings = analytics.calculate_total_savings()

    print("\n====== FINANCIAL SUMMARY REPORT ======")
    print(f"Total Income   : ₹{total_income:.2f}")
    print(f"Total Expenses : ₹{total_expenses:.2f}")
    print(f"Total Savings  : ₹{total_savings:.2f}")
    print("=====================================")
## Step 25.84.5 – Create generate_category_expense_report()
def generate_category_expense_report():
    categories = analytics.calculate_category_expenses()

    if not categories:
        print("No expense data available.")
        return

    print("\n====== CATEGORY-WISE EXPENSE REPORT ======")

    for category, amount in categories:
        print(f"{category}: ₹{float(amount):.2f}")

    print("========================================")