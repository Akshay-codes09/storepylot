import sqlite3
from backend.db_config import DATABASE

def add_supplier(name, phone, address):
    connection = sqlite3.connect(DATABASE)
    try:
        connection.execute(
            "INSERT INTO suppliers (name, phone, address) VALUES (?, ?, ?)",
            (name, phone, address)
        )
        connection.commit()
    except sqlite3.Error as e:
        print("Error adding supplier:", e)
    finally:
        connection.close()
    print("Added:", name)

def get_suppliers():
    connection = sqlite3.connect(DATABASE)
    try:
        rows = connection.execute(
            "SELECT id, name, phone, address FROM suppliers WHERE is_active = 1"
        ).fetchall()
    except sqlite3.Error as e:
        print("Error fetching suppliers:", e)
        rows = []
    finally:
        connection.close()      
    return rows


def update_supplier(supplier_id, name, phone, address):
    connection = sqlite3.connect(DATABASE)
    try:
        cursor = connection.execute(
            "UPDATE suppliers SET is_active = 0, name = ?, phone = ?, address = ? WHERE id = ?",
            (name, phone, address, supplier_id)
        )
        connection.commit()
        if cursor.rowcount:
            print("Supplier updated")
        else:
            print("ID not found")
    except sqlite3.Error as e:
        print("Error updating supplier:", e)
    finally:
        connection.close()

def remove_supplier(supplier_id):
    connection = sqlite3.connect(DATABASE)
    try:
        cursor = connection.execute(
            "DELETE FROM suppliers WHERE is_active = 1 AND id = ?",
            (supplier_id,)
        )
        connection.commit()
        if cursor.rowcount:
            print("Supplier removed")
        else:
            print("ID not found")
    except sqlite3.Error as e:
        print("Error removing supplier:", e)
    finally:
        connection.close()
