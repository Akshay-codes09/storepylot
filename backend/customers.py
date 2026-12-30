import sqlite3
from backend.db_config import DATABASE


def add_customer(name, phone, address):
    connection = sqlite3.connect(DATABASE)

    try:
        connection.execute(
            """INSERT INTO customers (name, phone, address)
               VALUES (?, ?, ?)""",
            (name, phone, address)
        )

        connection.commit()
        print("Customer added successfully")

    except sqlite3.Error as error:
        connection.rollback()
        print("Error adding customer:", error)

    finally:
        connection.close()


def get_customers():
    connection = sqlite3.connect(DATABASE)

    rows = connection.execute(
        """SELECT id, name, phone, address
           FROM customers"""
    ).fetchall()

    connection.close()
    return rows