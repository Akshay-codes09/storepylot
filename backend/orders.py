import sqlite3
from datetime import date
from backend.db_config import DATABASE


def add_order(customer_id, product_id, quantity):

    if quantity <= 0:
        print("Quantity must be greater than zero")
        return False

    connection = sqlite3.connect(DATABASE)
    connection.execute("PRAGMA foreign_keys = ON")

    try:
        product = connection.execute(
            """SELECT selling_price_paise
               FROM products
               WHERE id = ? AND is_active = 1""",
            (product_id,)
        ).fetchone()

        if product is None:
            print("Product not found")
            return False

        customer = connection.execute(
            "SELECT id FROM customers WHERE id = ?",
            (customer_id,)
        ).fetchone()

        if customer is None:
            print("Customer not found")
            return False

        unit_price = product[0]
        total_amount = unit_price * quantity

        cursor = connection.execute(
            """INSERT INTO orders
               (customer_id, order_date, status, total_amount_paise)
               VALUES (?, ?, ?, ?)""",
            (customer_id, date.today().isoformat(), "Pending", total_amount)
        )

        order_id = cursor.lastrowid

        connection.execute(
            """INSERT INTO order_items
               (order_id, product_id, quantity, unit_price_paise)
               VALUES (?, ?, ?, ?)""",
            (order_id, product_id, quantity, unit_price)
        )

        connection.commit()
        print("Order created successfully")
        return True

    except sqlite3.Error as error:
        connection.rollback()
        print("Order error:", error)
        return False

    finally:
        connection.close()


def get_orders():

    connection = sqlite3.connect(DATABASE)

    try:
        rows = connection.execute(
            """SELECT orders.id, customers.name, orders.order_date,
                      products.name, order_items.quantity,
                      orders.total_amount_paise, orders.status
               FROM orders
               JOIN customers ON orders.customer_id = customers.id
               JOIN order_items ON orders.id = order_items.order_id
               JOIN products ON order_items.product_id = products.id
               ORDER BY orders.id DESC"""
        ).fetchall()

        return rows

    finally:
        connection.close()


def update_order_status(order_id, status):

    allowed_statuses = (
        "Pending",
        "Processing",
        "Completed",
        "Cancelled"
    )

    if status not in allowed_statuses:
        return False

    connection = sqlite3.connect(DATABASE)

    try:
        cursor = connection.execute(
            """UPDATE orders
               SET status = ?
               WHERE id = ?""",
            (status, order_id)
        )

        connection.commit()
        return cursor.rowcount > 0

    except sqlite3.Error as error:
        connection.rollback()
        print("Status update error:", error)
        return False

    finally:
        connection.close()