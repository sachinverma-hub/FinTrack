## Step 25.86.2 – Add Required Imports
from src import transactions
from src import analytics
from src import reports
from src import visualizations
## Step 25.86.3 – Create Main Menu Function
def show_menu():
    print("\n====== FINTRACK PERSONAL FINANCE JOURNAL ======")
    print("1. Add Transaction")
    print("2. Display Transactions")
    print("3. Financial Summary")
    print("4. Transaction Report")
    print("5. Category Expense Report")
    print("6. Category-wise Expense Chart")
    print("7. Income vs Expenses Chart")
    print("8. Savings Chart")
    print("9. Exit")
    print("=============================================")
## Step 25.86.4 – Create Main Application Loop
def run_app():
    while True:
        show_menu()
        choice = input("Enter your choice (1-9): ").strip()

        if choice == "1":
            transactions.add_transaction()

        elif choice == "2":
            transactions.display_transactions()
        elif choice == "3":
            analytics.show_financial_summary()
        elif choice == "4":
            reports.generate_transaction_report()

        elif choice == "5":
            reports.generate_category_expense_report()

        elif choice == "6":
            visualizations.plot_category_expenses()

        elif choice == "7":
            visualizations.plot_income_vs_expenses()

        elif choice == "8":
            visualizations.plot_savings()

        elif choice not in ["1", "2", "3", "4", "5", "6", "7", "8", "9"]:
            print("Invalid choice! Please select a valid option.")    
        elif choice == "9":
            print("Thank you for using FinTrack!")
            break
if __name__ == "__main__":
    run_app()        
