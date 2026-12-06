from src.database import get_source_connection

conn = get_source_connection()
cur = conn.cursor()

cur.execute("""
    SELECT table_name
    FROM information_schema.tables
    WHERE table_schema = 'shop'
    AND table_type = 'BASE TABLE'
    ORDER BY table_name;
""")

tables = cur.fetchall()

print("\nSUPABASE TABLES:")
for table in tables:
    print(table[0])

cur.close()
conn.close()