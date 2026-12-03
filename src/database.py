import os
import psycopg2
from dotenv import load_dotenv

# Load database credentials from the .env file
load_dotenv()
def get_source_connection():
    """Connect to the read-only Supabase source database."""
    return psycopg2.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        sslmode=os.getenv("DB_SSLMODE", "require")
    )
def get_warehouse_connection():
    """Connect to the local PostgreSQL warehouse database."""
    return psycopg2.connect(
        host=os.getenv("LOCAL_DB_HOST"),
        port=os.getenv("LOCAL_DB_PORT"),
        dbname=os.getenv("LOCAL_DB_NAME"),
        user=os.getenv("LOCAL_DB_USER"),
        password=os.getenv("LOCAL_DB_PASSWORD")
    )
def test_connections():
    """Test the database connections."""
    try:
        source_conn = get_source_connection()
        warehouse_conn = get_warehouse_connection()
        print("Successfully connected to both databases.")
    except Exception as e:
        print(f"Error connecting to databases: {e}")
    finally:
        if 'source_conn' in locals():
            source_conn.close()
        if 'warehouse_conn' in locals():
            warehouse_conn.close()

