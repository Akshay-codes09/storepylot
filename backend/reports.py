import sqlite3
from backend.db_config import DATABASE


def get_reports():
    connection = sqlite3.connect(DATABASE)

    try:
        # Total sales revenue
        total_sales = connection.execute(
            "SELECT COALESCE(SUM(total_amount_paise), 0) FROM sales"
        ).fetchone()[0]

        # Total purchases (for reporting only)
        total_purchases = connection.execute(
            "SELECT COALESCE(SUM(total_amount_paise), 0) FROM purchases"
        ).fetchone()[0]

        # Total operating expenses
        total_expenses = connection.execute(
            "SELECT COALESCE(SUM(amount_paise), 0) FROM expenses"
        ).fetchone()[0]

        # Total refunds
        total_refunds = connection.execute(
            "SELECT COALESCE(SUM(refund_amount_paise), 0) FROM returns"
        ).fetchone()[0]

        # Cost of products sold
        total_cogs = connection.execute(
            """
            SELECT COALESCE(
                SUM(quantity * unit_cost_paise), 0
            )
            FROM sale_items
            """
        ).fetchone()[0]

        # Recover cost of returned products that are resellable
        returned_stock_cost = connection.execute(
            """
            SELECT COALESCE(
                SUM(ri.quantity * si.unit_cost_paise), 0
            )
            FROM return_items ri
            JOIN returns r ON ri.return_id = r.id
            JOIN sale_items si
                ON si.sale_id = r.sale_id
                AND si.product_id = ri.product_id
            WHERE ri.condition = 'resellable'
            """
        ).fetchone()[0]

        # Adjust COGS for resellable returned products
        net_cogs = total_cogs - returned_stock_cost

        total_transactions = connection.execute(
            "SELECT COUNT(*) FROM sales"
        ).fetchone()[0]

        total_purchase_records = connection.execute(
            "SELECT COUNT(*) FROM purchases"
        ).fetchone()[0]

        # Estimated profit
        estimated_profit = (
            total_sales
            - total_refunds
            - net_cogs
            - total_expenses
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