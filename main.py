import os
import csv
import psycopg2

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Читаем SQL для создания таблиц из отдельного файла create_tables.sql
with open(os.path.join(BASE_DIR, "create_tables.sql"), encoding="utf-8") as f:
    create_tables_sql = f.read()

conn = psycopg2.connect(
    dbname=os.environ.get("PGDATABASE", "north"),
    user=os.environ.get("PGUSER", "postgres"),
    password=os.environ["PGPASSWORD"],
    host=os.environ.get("PGHOST", "localhost"),
    port=os.environ.get("PGPORT", "5432")
)


def fill_table(cursor, table_name, csv_path):
    with open(os.path.join(BASE_DIR, csv_path), newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        columns = reader.fieldnames
        sql = "INSERT INTO {} ({}) VALUES ({})".format(
            table_name,
            ", ".join(columns),
            ", ".join(["%s"] * len(columns))
        )
        for row in reader:
            values = [v if v != "" else None for v in row.values()]
            cursor.execute(sql, values)


try:
    with conn.cursor() as cur:
        cur.execute(create_tables_sql)

        # Очищаем таблицы перед загрузкой, чтобы скрипт можно было запускать повторно
        cur.execute("TRUNCATE TABLE orders, employees, customers RESTART IDENTITY CASCADE;")

        fill_table(cur, "employees", os.path.join("north_data", "employees.csv"))
        fill_table(cur, "customers", os.path.join("north_data", "customers.csv"))
        fill_table(cur, "orders", os.path.join("north_data", "orders.csv"))
    conn.commit()
    print("Данные загружены!")
except Exception:
    conn.rollback()
    raise
finally:
    conn.close()
