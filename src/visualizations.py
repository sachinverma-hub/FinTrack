## Step 25.85.1 – Create visualizations.py
## Step 25.85.2 – Add Required Imports
import matplotlib.pyplot as plt
from src import analytics
from pathlib import Path
## Step 25.85.3 – Create Category-wise Expense Chart
def plot_category_expenses():
    categories = analytics.calculate_category_expenses()

    if not categories:
        print("No expense data available!")
        return

    category_names = [item[0] for item in categories]
    amounts = [float(item[1]) for item in categories]

    plt.figure(figsize=(10, 5))
    plt.bar(category_names, amounts)

    plt.title("Category-wise Expenses")
    plt.xlabel("Categories")
    plt.ylabel("Amount (₹)")
    plt.tight_layout()
    plt.savefig(output_dir / "category_expenses.png")
    plt.show()
## Step 25.85.5 – Create Income vs Expense Chart
def plot_income_vs_expenses():
    total_income = analytics.calculate_total_income()
    total_expenses = analytics.calculate_total_expenses()

    labels = ["Income", "Expenses"]
    amounts = [total_income, total_expenses]

    plt.figure(figsize=(8, 5))
    plt.bar(labels, amounts)

    plt.title("Income vs Expenses")
    plt.xlabel("Transaction Type")
    plt.ylabel("Amount (₹)")
    plt.tight_layout()
    plt.savefig(output_dir / "income_vs_expenses.png")
    plt.show()
## Step 25.85.7 – Create Savings Visualization
def plot_savings():
    total_savings = analytics.calculate_total_savings()

    plt.figure(figsize=(7, 5))
    plt.bar(["Savings"], [total_savings])

    plt.title("Total Savings")
    plt.xlabel("Financial Metric")
    plt.ylabel("Amount (₹)")
    plt.tight_layout()
    plt.savefig(output_dir / "total_savings.png")
    plt.show()
## Step 25.85.9 – Create Chart Output Directory
output_dir = Path("analytics")
output_dir.mkdir(exist_ok=True)
