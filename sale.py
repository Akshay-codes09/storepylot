import sqlite3
from datetime import date

DATABASE = "instance/storepylot.db"


def add_sale(product_id, quantity, payment_method):
    if quantity <= 0:
        print("Quantity must be more than 0")
        return

    connection = sqlite3.connect(DATABASE)
    connection.execute("PRAGMA foreign_keys = ON")

    try:
        
        row = connection.execute(
            """SELECT stock_quantity, selling_price_paise,
                      purchase_price_paise
               FROM products
               WHERE id = ? AND is_active = 1""",
            (product_id,)
        ).fetchone()

        if row is None:
            print("Product not found")
            return

        stock, price, cost = row

      
        if quantity > stock:
            print("Not enough stock. Available:", stock)
            return

        total = quantity * price

       
        cursor = connection.execute(
            """INSERT INTO sales
               (sale_date, total_amount_paise, payment_method)
               VALUES (?, ?, ?)""",
            (date.today().isoformat(), total, payment_method)
        )
        sale_id = cursor.lastrowid

        connection.execute(
            """INSERT INTO sale_items
               (sale_id, product_id, quantity,
                unit_price_paise, unit_cost_paise)
               VALUES (?, ?, ?, ?, ?)""",
            (sale_id, product_id, quantity, price, cost)
        )

     
        connection.execute(
            """UPDATE products
               SET stock_quantity = stock_quantity - ?
               WHERE id = ?""",
            (quantity, product_id)
        )

        connection.execute(
            """INSERT INTO stock_movements (product_id, quantity, reason)
               VALUES (?, ?, ?)""",
            (product_id, -quantity, "Sale")
        )

        connection.commit()
        print("Sale saved. Total: Rs", total / 100)
    except sqlite3.IntegrityError as error:
        print("Could not save:", error)
    finally:
        connection.close()


if __name__ == "__main__":
    add_sale(1, 2, "Cash")