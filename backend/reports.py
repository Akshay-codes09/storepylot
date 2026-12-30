import sqlite3
from backend.db_config import DATABASE


def get_reports():
    connection = sqlite3.connect(DATABASE)

    try:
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

        total_transactions = connection.execute(
            "SELECT COUNT(*) FROM sales"
        ).fetchone()[0]

        total_purchase_records = connection.execute(
            "SELECT COUNT(*) FROM purchases"
        ).fetchone()[0]

        estimated_profit = (
            total_sales - total_refunds - total_purchases - total_expenses
        )

        return {
            "total_sales": total_sales / 100,
            "total_purchases": total_purchases / 100,
            "total_expenses": total_expenses / 100,
            "total_refunds": total_refunds / 100,
            "total_transactions": total_transactions,
            "total_purchase_records": total_purchase_records,
            "estimated_profit": estimated_profit / 100
        }

    finally:
        connection.close()