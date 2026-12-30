import sqlite3
from backend.db_config import DATABASE
def get_dashboard():
    connection = sqlite3.connect(DATABASE)

    try:
        total_products = connection.execute(
            "SELECT COUNT(*) FROM products WHERE is_active = 1"
        ).fetchone()[0]

        total_suppliers = connection.execute(
            "SELECT COUNT(*) FROM suppliers"
        ).fetchone()[0]

        total_sales = connection.execute(
            "SELECT COALESCE(SUM(total_amount_paise), 0) FROM sales"
        ).fetchone()[0]

        total_purchases = connection.execute(
            "SELECT COALESCE(SUM(total_amount_paise), 0) FROM purchases"
        ).fetchone()[0]

        total_expenses = connection.execute(
            "SELECT COALESCE(SUM(amount_paise), 0) FROM expenses"
        ).fetchone()[0]

        total_refunds = connection.execute(
            "SELECT COALESCE(SUM(refund_amount_paise), 0) FROM returns"
        ).fetchone()[0]

        inventory_value = connection.execute(
            """SELECT COALESCE(SUM(stock_quantity * purchase_price_paise), 0)
               FROM products WHERE is_active = 1"""
        ).fetchone()[0]

        return (
            total_products,
            total_suppliers,
            total_sales,
            total_purchases,
            total_expenses,
            total_refunds,
            inventory_value
        )

    finally:
        connection.close()

