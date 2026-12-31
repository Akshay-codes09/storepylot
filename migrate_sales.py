import sqlite3
from backend.db_config import DATABASE

connection = sqlite3.connect(DATABASE)

try:
    columns = connection.execute(
        "PRAGMA table_info(sales)"
    ).fetchall()

    column_names = [column[1] for column in columns]

    if "customer_id" not in column_names:
        connection.execute(
            """
            ALTER TABLE sales
            ADD COLUMN customer_id INTEGER
            REFERENCES customers(id)
            """
        )
        connection.commit()
        print("customer_id column added successfully!")
    else:
        print("customer_id column already exists.")

finally:
    connection.close()