# FinTrack – Personal Finance & Investment Journal

**FinTrack** is a Python-based personal finance management application designed to help users record, manage, track and analyse their financial transactions.

The application helps users monitor their income, expenses and savings through financial summaries, transaction reports, category-wise expense analysis and data visualizations.

---

## 1. Project Objective

To develop a Python-based application that simplifies personal financial management by providing an organized way to record transactions, analyse spending patterns and understand financial performance.

## FinTrack Dashboard

The following dashboard provides a visual overview of financial performance, including income, expenses, savings and key financial metrics.

![FinTrack Analytics Dashboard](analytics/fintrack_final_analytics_dashboard.png)

---
## 2. Features

- Add income and expense transactions.
- Display stored transactions.
- Generate financial summary reports.
- Generate transaction reports.
- Generate category-wise expense reports.
- Visualize category-wise expenses.
- Visualize income vs. expenses.
- Visualize savings.
- Store and retrieve financial records using PostgreSQL.
- Validate transaction inputs.

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| PostgreSQL | Database management |
| pg8000 | PostgreSQL connectivity |
| Pandas | Data analysis |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Jupyter Notebook | Development and experimentation |

## 4. Project Workflow

1. **Application Start:** The user launches FinTrack through the main Python application.
2. **Menu Display:** The application displays a menu with nine available options.
3. **User Selection:** The user selects an operation.
4. **Transaction Processing:** Transaction details are validated and processed.
5. **Database Interaction:** PostgreSQL stores and retrieves transaction records through pg8000.
6. **Financial Analysis:** The analytics module calculates income, expenses, savings and category-wise spending.
7. **Report Generation:** The reports module generates financial and transaction reports.
8. **Data Visualization:** Matplotlib generates charts to represent financial information.
9. **Application Exit:** The user selects the exit option to close the application.

## 5. Project Structure

```text
FinTrack/
│
├── src/
│   ├── __init__.py
│   ├── main.py
│   ├── database.py
│   ├── transactions.py
│   ├── analytics.py
│   ├── reports.py
│   └── visualizations.py
│
├── analytics/
│   ├── README.md
│   └── Generated Reports and Charts
│
├── data/
├── screenshots/
│
├── Personal_Finance_Journal.ipynb
├── Personal_Finance_Journal_backup.ipynb
├── requirements.txt
├── .gitignore
└── README.md
```

## 6. Installation and Setup

### Prerequisites

- Python 3.13 or compatible version
- PostgreSQL
- pip
- Git (optional)

### Step 1: Clone the Repository

```bash
git clone https://github.com/sachinverma-hub/FinTrack.git
cd FinTrack
```

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure PostgreSQL

1. Install and start PostgreSQL.
2. Create a database named `fintrack_db`.
3. Connect to the `fintrack_db` database.
4. Execute the SQL statement provided in the Database Schema section to create the `transactions` table.

### Step 5: Configure Database Password

Set the `FINTRACK_DB_PASSWORD` environment variable in your system before running the application.

Do not hardcode database passwords in the source code or upload credentials to GitHub.

## 7. Running the Application

From the project root directory, execute:

```bash
python -m src.main
```

The application displays the main menu:

```text
====== FINTRACK PERSONAL FINANCE JOURNAL ======
1. Add Transaction
2. Display Transactions
3. Financial Summary
4. Transaction Report
5. Category Expense Report
6. Category-wise Expense Chart
7. Income vs Expenses Chart
8. Savings Chart
9. Exit
=============================================
```

Select the desired option to perform an operation.

## 8. Database Configuration

FinTrack uses PostgreSQL to store and retrieve financial transaction records.

**Default Database Settings**

| Parameter | Default Value |
|---|---|
| Database Name | `fintrack_db` |
| Host | `127.0.0.1` |
| Port | `5432` |
| Username | `postgres` |
| Password | `FINTRACK_DB_PASSWORD` environment variable |

The application uses the `pg8000` library to establish database connections.

The database connection settings can be customized using environment variables:

- `FINTRACK_DB_HOST`
- `FINTRACK_DB_PORT`
- `FINTRACK_DB_NAME`
- `FINTRACK_DB_USER`
- `FINTRACK_DB_PASSWORD`

The database password is read securely from the system environment and is not hardcoded into the application.

The database must be created and its required tables configured before running the application.


### Database Schema

Create a PostgreSQL database named `fintrack_db`.

Connect to the database and execute the following SQL statement to create the required transaction table:

```sql
CREATE TABLE IF NOT EXISTS public.transactions
(
    id SERIAL PRIMARY KEY,
    category VARCHAR(100) NOT NULL,
    amount NUMERIC(12,2) NOT NULL,
    transaction_type VARCHAR(10) NOT NULL,
    transaction_date DATE DEFAULT CURRENT_DATE,
    description TEXT
);
```

The `transactions` table stores income and expense records along with their categories, amounts, dates and descriptions.


## 9. Future Enhancements

- Interactive web-based financial dashboard.
- Investment portfolio tracking.
- Advanced financial analytics.
- Budget planning and expense alerts.
- Application deployment.

## 10. Author

Developed as a personal portfolio project to demonstrate Python programming, database management, financial data analysis and visualization.

---

**FinTrack – Track Your Money, Understand Your Finances.**
