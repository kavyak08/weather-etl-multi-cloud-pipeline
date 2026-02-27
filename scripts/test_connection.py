import os
import psycopg2

try:
    conn = psycopg2.connect(
        host=os.getenv("AWS_DB_HOST"),
        database=os.getenv("AWS_DB_NAME"),
        user=os.getenv("AWS_DB_USER"),
        password=os.getenv("AWS_DB_PASSWORD"),
        port=os.getenv("AWS_DB_PORT")
    )

    print("✅ Connected successfully to AWS RDS PostgreSQL!")

    conn.close()

except Exception as e:
    print("❌ Connection failed:")
    print(e)