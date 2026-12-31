import sqlite3
from datetime import date
from backend.db_config import DATABASE


def add_return(sale_id, product_id, quantity, condition):

    if quantity <= 0:
        print("Quantity must be more than 0")
        return

    condition = condition.lower()

    if condition not in ("resellable", "damaged"):
        print("Invalid condition")
        return

    connection = sqlite3.connect(DATABASE)
    connection.execute("PRAGMA foreign_keys = ON")

    try:
        row = connection.execute(
            """SELECT quantity, unit_price_paise
               FROM sale_items
               WHERE sale_id = ? AND product_id = ?""",
            (sale_id, product_id)
        ).fetchone()

        if row is None:
            print("Sale or product not found")
            return

        sold_quantity, unit_price = row

        returned = connection.execute(
            """SELECT COALESCE(SUM(return_items.quantity), 0)
               FROM return_items
               JOIN returns ON returns.id = return_items.return_id
               WHERE returns.sale_id = ?
               AND return_items.product_id = ?""",
            (sale_id, product_id)
        ).fetchone()[0]

        if quantity > sold_quantity - returned:
            print("Return quantity exceeds remaining sold quantity")
            return

        refund_amount = quantity * unit_price

        cursor = connection.execute(
            """INSERT INTO returns
               (sale_id, return_date, refund_amount_paise)
               VALUES (?, ?, ?)""",
            (sale_id, date.today().isoformat(), refund_amount)
        )

        return_id = cursor.lastrowid

        connection.execute(
            """INSERT INTO return_items
               (return_id, product_id, quantity,
                unit_refund_paise, condition)
               VALUES (?, ?, ?, ?, ?)""",
            (return_id, product_id, quantity, unit_price, condition)
        )

        if condition == "resellable":
            connection.execute(
                """UPDATE products
                   SET stock_quantity = stock_quantity + ?
                   WHERE id = ?""",
                (quantity, product_id)
            )
            connection.execute(
                """INSERT INTO stock_movements
                   (product_id, quantity, reason)
                   VALUES (?, ?, ?)""",
                (product_id, quantity, "Customer Return")
            )

        connection.commit()
        print("Return processed. Refund: Rs.", refund_amount / 100)

    except sqlite3.Error as error:
        connection.rollback()
        print("Could not process return:", error)

    finally:
        connection.close()


def get_return_options():

    connection = sqlite3.connect(DATABASE)

    try:
        rows = connection.execute(
            """SELECT
                   s.id,
                   si.product_id,
                   s.sale_date,
                   p.name,
                   si.quantity,
                   si.quantity - COALESCE((
                       SELECT SUM(ri.quantity)
                       FROM return_items ri
                       JOIN returns r ON r.id = ri.return_id
                       WHERE r.sale_id = s.id
                       AND ri.product_id = si.product_id
                   ), 0),
                   COALESCE(c.name, 'Walk-in')
               FROM sales s
               JOIN sale_items si ON si.sale_id = s.id
               JOIN products p ON p.id = si.product_id
               LEFT JOIN customers c ON c.id = s.customer_id
               WHERE si.quantity > COALESCE((
                   SELECT SUM(ri.quantity)
                   FROM return_items ri
                   JOIN returns r ON r.id = ri.return_id
                   WHERE r.sale_id = s.id
                   AND ri.product_id = si.product_id
               ), 0)
               ORDER BY s.id DESC"""
        ).fetchall()

        return rows

    finally:
        connection.close()


def get_returns():

    connection = sqlite3.connect(DATABASE)

    try:
        rows = connection.execute(
            """SELECT returns.id,
                      returns.sale_id,
                      returns.return_date,
                      products.name,
                      return_items.quantity,
                      return_items.condition,
                      returns.refund_amount_paise
               FROM returns
               JOIN return_items
                   ON returns.id = return_items.return_id
               JOIN products
                   ON return_items.product_id = products.id
               ORDER BY returns.id DESC"""
        ).fetchall()

        return rows

    finally:
        connection.close()