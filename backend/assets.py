import sqlite3
from backend.db_config import DATABASE


def add_asset(name, category, purchase_price, purchase_date, condition):
    connection = sqlite3.connect(DATABASE)

    try:
        price_paise = round(float(purchase_price) * 100)

        connection.execute(
            """INSERT INTO assets
               (name, category, purchase_price_paise, purchase_date, condition)
               VALUES (?, ?, ?, ?, ?)""",
            (name, category, price_paise, purchase_date, condition)
        )

        connection.commit()
        print("Asset added successfully")

    except sqlite3.Error as error:
        connection.rollback()
        print("Error adding asset:", error)

    finally:
        connection.close()


def get_assets():
    connection = sqlite3.connect(DATABASE)

    try:
        rows = connection.execute(
            """SELECT id, name, category, purchase_price_paise,
                      purchase_date, condition
               FROM assets
               WHERE is_active = 1
               ORDER BY id DESC"""
        ).fetchall()

        return rows

    finally:
        connection.close()


def update_asset(asset_id, name, category, purchase_price, purchase_date, condition):
    connection = sqlite3.connect(DATABASE)

    try:
        price_paise = round(float(purchase_price) * 100)

        cursor = connection.execute(
            """UPDATE assets
               SET name = ?, category = ?, purchase_price_paise = ?,
                   purchase_date = ?, condition = ?
               WHERE id = ? AND is_active = 1""",
            (name, category, price_paise, purchase_date, condition, asset_id)
        )

        connection.commit()
        return cursor.rowcount > 0

    except sqlite3.Error as error:
        connection.rollback()
        print("Error updating asset:", error)
        return False

    finally:
        connection.close()


def remove_asset(asset_id):
    connection = sqlite3.connect(DATABASE)

    try:
        cursor = connection.execute(
            """UPDATE assets
               SET is_active = 0
               WHERE id = ? AND is_active = 1""",
            (asset_id,)
        )

        connection.commit()
        return cursor.rowcount > 0

    except sqlite3.Error as error:
        connection.rollback()
        print("Error removing asset:", error)
        return False

    finally:
        connection.close()