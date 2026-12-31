import sqlite3
from datetime import date
from backend.db_config import DATABASE


def add_sale(product_id, quantity, payment_method, customer_id=None):

    try:
        product_id = int(product_id)
        quantity = int(quantity)

        if customer_id is not None:
            customer_id = int(customer_id)

    except (ValueError, TypeError):
        print("Invalid sale details")
        return False

    if product_id <= 0 or quantity <= 0:
        print("Product ID and quantity must be positive")
        return False

    if payment_method not in ("Cash", "UPI"):
        print("Invalid payment method")
        return False

    connection = sqlite3.connect(DATABASE)
    connection.execute("PRAGMA foreign_keys = ON")

    try:
        connection.execute("BEGIN IMMEDIATE")

        row = connection.execute(
            """SELECT stock_quantity, selling_price_paise,
                      purchase_price_paise
               FROM products
               WHERE id = ? AND is_active = 1""",
            (product_id,)
        ).fetchone()

        if row is None:
            print("Product not found")
            connection.rollback()
            return False

        stock, price, cost = row

        if quantity > stock:
            print("Not enough stock. Available:", stock)
            connection.rollback()
            return False

        if customer_id is not None:
            customer = connection.execute(
                "SELECT id FROM customers WHERE id = ?",
                (customer_id,)
            ).fetchone()

            if customer is None:
                print("Customer not found")
                connection.rollback()
                return False

        total = quantity * price

        cursor = connection.execute(
            """INSERT INTO sales
               (sale_date, total_amount_paise, payment_method, customer_id)
               VALUES (?, ?, ?, ?)""",
            (
                date.today().isoformat(),
                total,
                payment_method,
                customer_id
            )
        )

        sale_id = cursor.lastrowid

        connection.execute(
            """INSERT INTO sale_items
               (sale_id, product_id, quantity,
                unit_price_paise, unit_cost_paise)
               VALUES (?, ?, ?, ?, ?)""",
            (sale_id, product_id, quantity, price, cost)
        )

        cursor = connection.execute(
            """UPDATE products
               SET stock_quantity = stock_quantity - ?
               WHERE id = ? AND stock_quantity >= ? AND is_active = 1""",
            (quantity, product_id, quantity)
        )

        if cursor.rowcount != 1:
            raise sqlite3.IntegrityError("Stock update failed")

        connection.execute(
            """INSERT INTO stock_movements
               (product_id, quantity, reason)
               VALUES (?, ?, ?)""",
            (product_id, -quantity, "Sale")
        )

        connection.commit()

        print("Sale saved. Total: Rs", total / 100)
        return True

    except sqlite3.Error as error:
        connection.rollback()
        print("Could not save:", error)
        return False

    finally:
        connection.close()


def get_sales():

    connection = sqlite3.connect(DATABASE)

    try:
        rows = connection.execute(
            """SELECT sales.id, sales.sale_date,
                      products.name, sale_items.quantity,
                      sales.total_amount_paise,
                      sales.payment_method,
                      COALESCE(customers.name, 'Walk-in')
               FROM sales
               JOIN sale_items ON sales.id = sale_items.sale_id
               JOIN products ON sale_items.product_id = products.id
               LEFT JOIN customers ON sales.customer_id = customers.id
               ORDER BY sales.id DESC"""
        ).fetchall()

        return rows

    finally:
        connection.close()