from src.database import get_source_connection

conn = get_source_connection()
cur = conn.cursor()

cur.execute("""
    SELECT
        table_name,
        column_name,
        data_type
    FROM information_schema.columns
    WHERE table_schema = 'shop'
    ORDER BY table_name, ordinal_position;
""")

for row in cur.fetchall():
    print(f"{row[0]} | {row[1]} | {row[2]}")

cur.close()
conn.close()