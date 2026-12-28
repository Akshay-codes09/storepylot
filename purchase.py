import sqlite3
from datetime import date

DATABASE = "instance/storepylot.db"


def add_purchase(supplier_id, product_id, quantity, unit_cost):
    cost_paise = round(unit_cost * 100)
    total_paise = quantity * cost_paise

    connection = sqlite3.connect(DATABASE)
    connection.execute("PRAGMA foreign_keys = ON")

    try:
        cursor = connection.execute(
            """INSERT INTO purchases
               (supplier_id, purchase_date, total_amount_paise)
               VALUES (?, ?, ?)""",
            (supplier_id, date.today().isoformat(), total_paise)
        )
        purchase_id = cursor.lastrowid   # ID of the new purchase

        
        connection.execute(
            """INSERT INTO purchase_items
               (purchase_id, product_id, quantity, unit_cost_paise)
               VALUES (?, ?, ?, ?)""",
            (purchase_id, product_id, quantity, cost_paise)
        )

        connection.execute(
            """UPDATE products
               SET stock_quantity = stock_quantity + ?
               WHERE id = ?""",
            (quantity, product_id)
        )

        connection.execute(
            """INSERT INTO stock_movements (product_id, quantity, reason)
               VALUES (?, ?, ?)""",
            (product_id, quantity, "Purchase")
        )

        connection.commit() 
        print("Purchase saved")
    except sqlite3.IntegrityError as error:
        print("Could not save:", error)
    finally:
        connection.close()


if __name__ == "__main__":
    add_purchase(1, 1, 10, 800)