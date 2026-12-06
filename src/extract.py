import logging
import os
os.makedirs("logs", exist_ok=True)

logging.basicConfig(
    filename="logs/extraction.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
from psycopg2 import sql
from src.database import get_source_connection, get_warehouse_connection

TABLES = [
    "addresses",
    "categories",
    "customers",
    "order_items",
    "orders",
    "payments",
    "products"
]
FULL_REFRESH_TABLES = [
    "addresses",
    "categories",
    "customers",
    "products"
]

INCREMENTAL_TABLES = [
    "orders",
    "order_items",
    "payments"
]

PRIMARY_KEYS = {
    "addresses": "address_id",
    "categories": "category_id",
    "customers": "customer_id",
    "order_items": "order_item_id",
    "orders": "order_id",
    "payments": "payment_id",
    "products": "product_id"
}

CHUNK_SIZE = 500
MAX_RETRIES = 3

def extract_table(source_cur, warehouse_cur, table_name):
    logging.info(f"Starting extraction for {table_name}")

    # Get source table structure
    source_cur.execute(
        "SELECT column_name, data_type FROM information_schema.columns WHERE table_schema = 'shop' AND table_name = %s ORDER BY ordinal_position",
        (table_name,)
    )

    columns = source_cur.fetchall()
    column_names = [column[0] for column in columns]
    if table_name == "order_items":
        data_cur = source_cur.connection.cursor(name="order_items_stream")
        data_cur.itersize = CHUNK_SIZE
    else:
        data_cur = source_cur


    if not columns:
        raise ValueError(f"No columns found for table: {table_name}")
    # Convert source data types to PostgreSQL types
    type_mapping = {
        "bigint": "BIGINT",
        "integer": "INTEGER",
        "text": "TEXT",
        "boolean": "BOOLEAN",
        "numeric": "NUMERIC",
        "date": "DATE",
        "timestamp with time zone": "TIMESTAMPTZ"
    }

    column_definitions = []

    for column_name, data_type in columns:
        postgres_type = type_mapping.get(data_type)

        if postgres_type is None:
            raise ValueError(f"Unsupported data type: {data_type}")

        column_definitions.append(
            sql.SQL("{} {}").format(
                sql.Identifier(column_name),
                sql.SQL(postgres_type)
            )
        )

    # Create the warehouse table if it does not exist
    warehouse_cur.execute(
        sql.SQL("CREATE TABLE IF NOT EXISTS raw.{} ({})").format(
            sql.Identifier(table_name),
            sql.SQL(", ").join(column_definitions)
        )
    )
        # Decide whether this is a full refresh or incremental load
    if table_name in FULL_REFRESH_TABLES:
        warehouse_cur.execute(
            sql.SQL("TRUNCATE TABLE raw.{}").format(
                sql.Identifier(table_name)
            )
        )

        data_cur.execute(
            sql.SQL("SELECT * FROM shop.{}").format(
                sql.Identifier(table_name)
            )
        )

    else:
        warehouse_cur.execute(
            "SELECT last_updated_at FROM raw.etl_watermarks WHERE table_name = %s",
            (table_name,)
        )

        watermark = warehouse_cur.fetchone()

        if watermark is None or watermark[0] is None:
            data_cur.execute(
                sql.SQL("SELECT * FROM shop.{} ORDER BY updated_at").format(
                    sql.Identifier(table_name)
                )
            )
        else:
            data_cur.execute(
                sql.SQL("SELECT * FROM shop.{} WHERE updated_at >= %s ORDER BY updated_at").format(
                    sql.Identifier(table_name)
                ),
                (watermark[0],)
            )
                # Prepare the insert statement
    primary_key = PRIMARY_KEYS[table_name]

    insert_query = sql.SQL(
        "INSERT INTO raw.{} ({}) VALUES ({})"
    ).format(
        sql.Identifier(table_name),
        sql.SQL(", ").join(
            sql.Identifier(name) for name in column_names
        ),
        sql.SQL(", ").join(
            sql.Placeholder() for _ in column_names
        )
    )

    # Use upsert for incremental tables
    if table_name in INCREMENTAL_TABLES:
        update_columns = [
            name for name in column_names if name != primary_key
        ]

        insert_query += sql.SQL(" ON CONFLICT ({}) DO UPDATE SET {}").format(
            sql.Identifier(primary_key),
            sql.SQL(", ").join(
                sql.SQL("{} = EXCLUDED.{}").format(
                    sql.Identifier(name),
                    sql.Identifier(name)
                )
                for name in update_columns
            )
        )

    # Read and load records in batches
    rows_read = 0
    rows_loaded = 0
    max_updated_at = None
    updated_at_index = column_names.index("updated_at")

    while True:
        rows = data_cur.fetchmany(CHUNK_SIZE)

        if not rows:
            break

        rows_read += len(rows)
       

        if table_name in INCREMENTAL_TABLES:
            for row in rows:
                if max_updated_at is None or row[updated_at_index] > max_updated_at:
                    max_updated_at = row[updated_at_index]

        warehouse_cur.executemany(insert_query, rows)
        rows_loaded += len(rows)

    if table_name == "order_items":
        data_cur.close() 
    logging.info(
        f"{table_name}: rows_read={rows_read}, rows_loaded={rows_loaded}"
    )
         # Save the latest successful watermark
    if table_name in INCREMENTAL_TABLES and max_updated_at is not None:
        warehouse_cur.execute(
            "INSERT INTO raw.etl_watermarks (table_name, last_updated_at) VALUES (%s, %s) ON CONFLICT (table_name) DO UPDATE SET last_updated_at = GREATEST(raw.etl_watermarks.last_updated_at, EXCLUDED.last_updated_at)",
            (table_name, max_updated_at)
        )

    logging.info(
        f"Finished extracting {table_name}: {rows_loaded} rows loaded."
    )

def main():
    for attempt in range(1, MAX_RETRIES + 1):
        source_conn = None
        warehouse_conn = None

        try:
            logging.info(f"Extraction attempt {attempt} started")

            source_conn = get_source_connection()
            warehouse_conn = get_warehouse_connection()

            source_cur = source_conn.cursor()
            warehouse_cur = warehouse_conn.cursor()

            for table in TABLES:
                extract_table(source_cur, warehouse_cur, table)

            warehouse_conn.commit()

            logging.info("All seven tables extracted successfully")
            print("\nAll seven tables extracted successfully!")
            return

        except Exception as error:
            if warehouse_conn:
                warehouse_conn.rollback()

            logging.exception(
                f"Extraction attempt {attempt} failed: {error}"
            )

            print(f"\nExtraction attempt {attempt} failed: {error}")

            if attempt == MAX_RETRIES:
                print("\nExtraction failed after three attempts.")
                logging.error("Maximum extraction attempts reached.")
                raise
        finally:
            if source_conn:
                source_conn.close()

            if warehouse_conn:
                warehouse_conn.close()


if __name__ == "__main__":
    main()