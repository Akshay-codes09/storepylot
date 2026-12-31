import sqlite3
from datetime import date
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from backend.db_config import DATABASE


def add_purchase(supplier_id, product_id, quantity, unit_cost):

    try:
        quantity = int(quantity)
        unit_cost = Decimal(str(unit_cost))

        if quantity <= 0:
            print("Quantity must be greater than zero")
            return False

        if not unit_cost.is_finite() or unit_cost < 0:
            print("Invalid purchase price")
            return False

        cost_paise = int(
            (unit_cost * 100).quantize(
                Decimal("1"),
                rounding=ROUND_HALF_UP
            )
        )

    except (ValueError, TypeError, InvalidOperation):
        print("Invalid purchase details")
        return False

    connection = sqlite3.connect(DATABASE)
    connection.execute("PRAGMA foreign_keys = ON")

    try:
        supplier = connection.execute(
            """SELECT id FROM suppliers
               WHERE id = ? AND is_active = 1""",
            (supplier_id,)
        ).fetchone()

        if supplier is None:
            print("Supplier not found or inactive")
            return False

        product = connection.execute(
            """SELECT stock_quantity, purchase_price_paise
               FROM products
               WHERE id = ? AND is_active = 1""",
            (product_id,)
        ).fetchone()

        if product is None:
            print("Product not found or inactive")
            return False

        old_stock, old_cost = product

        new_stock = old_stock + quantity

        total_inventory_cost = (
            old_stock * old_cost
            + quantity * cost_paise
        )

        new_average_cost = (
            total_inventory_cost + new_stock // 2
        ) // new_stock

        total_paise = quantity * cost_paise

        cursor = connection.execute(
            """INSERT INTO purchases
               (supplier_id, purchase_date, total_amount_paise)
               VALUES (?, ?, ?)""",
            (
                supplier_id,
                date.today().isoformat(),
                total_paise
            )
        )

        purchase_id = cursor.lastrowid

        connection.execute(
            """INSERT INTO purchase_items
               (purchase_id, product_id, quantity, unit_cost_paise)
               VALUES (?, ?, ?, ?)""",
            (purchase_id, product_id, quantity, cost_paise)
        )

        connection.execute(
            """UPDATE products
               SET stock_quantity = ?,
                   purchase_price_paise = ?
               WHERE id = ?""",
            (new_stock, new_average_cost, product_id)
        )

        connection.execute(
            """INSERT INTO stock_movements
               (product_id, quantity, reason)
               VALUES (?, ?, ?)""",
            (product_id, quantity, "Purchase")
        )

        connection.commit()

        print("Purchase saved successfully")
        print("New average cost:", new_average_cost / 100)

        return True

    except sqlite3.Error as error:
        connection.rollback()
        print("PURCHASE ERROR:", repr(error))
        return False

    finally:
        connection.close()


def get_purchases():

    connection = sqlite3.connect(DATABASE)

    try:
        rows = connection.execute(
            """SELECT purchases.id,
                      suppliers.name,
                      purchases.purchase_date,
                      products.name,
                      purchase_items.quantity,
                      purchase_items.unit_cost_paise,
                      purchases.total_amount_paise
               FROM purchases
               JOIN suppliers
                   ON purchases.supplier_id = suppliers.id
               JOIN purchase_items
                   ON purchases.id = purchase_items.purchase_id
               JOIN products
                   ON purchase_items.product_id = products.id
               ORDER BY purchases.id DESC"""
        ).fetchall()

        return rows

    finally:
        connection.close()