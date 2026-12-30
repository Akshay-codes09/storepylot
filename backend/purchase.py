from multiprocessing import connection
import sqlite3
from datetime import date
from backend.db_config import DATABASE


def add_purchase(supplier_id, product_id, quantity, unit_cost):
    print("PURCHASES IN DATABASE:", get_purchases())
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
    except Exception as error:
        print("PURCHASE ERROR:", repr(error))
        connection.rollback()
    finally:
        connection.close()


def get_purchases():
    connection = sqlite3.connect(DATABASE)
    rows = connection.execute(
        """SELECT purchases.id, suppliers.name, purchases.purchase_date,
                  products.name, purchase_items.quantity,
                  purchase_items.unit_cost_paise, purchases.total_amount_paise
           FROM purchases
           JOIN suppliers ON purchases.supplier_id = suppliers.id
           JOIN purchase_items ON purchases.id = purchase_items.purchase_id
           JOIN products ON purchase_items.product_id = products.id"""
    ).fetchall()
    connection.close()
    return rows