import sqlite3
from datetime import date
from backend.db_config import DATABASE


def add_expense(title, category, amount, description=""):
    connection = sqlite3.connect(DATABASE)

    try:
        amount_paise = round(amount * 100)

        connection.execute(
            """INSERT INTO expenses
               (title, category, amount_paise, expense_date, description)
               VALUES (?, ?, ?, ?, ?)""",
            (title, category, amount_paise, date.today().isoformat(), description)
        )

        connection.commit()
        print("Expense added successfully")

    except sqlite3.Error as error:
        connection.rollback()
        print("Error:", error)

    finally:
        connection.close()
def get_expenses():
    connection = sqlite3.connect(DATABASE)
    rows = connection.execute(
        """SELECT id, title, category, amount_paise, expense_date, description
           FROM expenses"""
    ).fetchall()
    connection.close()
    return rows
def delete_expense(expense_id):
    connection = sqlite3.connect(DATABASE)
    try:
        cursor = connection.execute(
            "DELETE FROM expenses WHERE id = ?",
            (expense_id,)
        )
        connection.commit()
        if cursor.rowcount > 0:
            print("Expense deleted successfully")
        else:
            print("Expense ID not found")
    except sqlite3.Error as error:
        connection.rollback()
        print("Error:", error)
    finally:
        connection.close()

   