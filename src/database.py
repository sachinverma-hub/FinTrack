## Step 25.72.2 – Imports Added
import os
import pg8000.dbapi

## Step 25.72.3 – Create get_connection()

def get_connection():
    password = os.getenv("FINTRACK_DB_PASSWORD")

    if not password:
        raise RuntimeError("Database password is not configured!")

    connection = pg8000.dbapi.connect(
        host=os.getenv("FINTRACK_DB_HOST", "127.0.0.1"),
        port=int(os.getenv("FINTRACK_DB_PORT", "5432")),
        database=os.getenv("FINTRACK_DB_NAME", "fintrack_db"),
        user=os.getenv("FINTRACK_DB_USER", "postgres"),
        password=password
    )

    return connection
## Step 25.73.1 – Create close_connection()
def close_connection(connection):
    if connection is not None:
        connection.close()

## Step 25.74.1 – Create test_connection()        
def test_connection():
    connection = None

    try:
        connection = get_connection()

        cursor = connection.cursor()
        cursor.execute("SELECT 1;")

        result = cursor.fetchone()

        return result[0] == 1

    except Exception as error:
        print("Database connection test failed:", error)
        return False

    finally:
        close_connection(connection)

## Step 25.75.1 – Create execute_query()
def execute_query(query, params=None):
    connection = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(query, params or ())

        connection.commit()

        return cursor.rowcount

    except Exception as error:
        if connection is not None:
            connection.rollback()

        print("Query execution failed:", error)
        raise

    finally:
        close_connection(connection)

## Step 25.75.2 – Create fetch_query()

def fetch_query(query, params=None):
    connection = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(query, params or ())

        results = cursor.fetchall()

        return results

    except Exception as error:
        print("Data fetching failed:", error)
        raise

    finally:
        close_connection(connection)
