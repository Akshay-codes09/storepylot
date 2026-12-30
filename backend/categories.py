import sqlite3
from backend.db_config import DATABASE


def add_category(name):
    connection = sqlite3.connect(DATABASE)
    try:
        connection.execute(
            "INSERT INTO categories (name) VALUES (?)",
            (name,)
        )
        connection.commit()
        print("Added:", name)
    except sqlite3.IntegrityError:
        print("Category already exists:", name)
    finally:
        connection.close()


def get_categories():
    connection = sqlite3.connect(DATABASE)
    rows = connection.execute(
        "SELECT id, name FROM categories"
    ).fetchall()
    connection.close()
    return rows


def rename_category(category_id, new_name):
    connection = sqlite3.connect(DATABASE)
    try:
        cursor = connection.execute(
            "UPDATE categories SET name = ? WHERE id = ?",
            (new_name, category_id)
        )
        connection.commit()
        print("Renamed" if cursor.rowcount else "ID not found")
    except sqlite3.IntegrityError:
        print("That name already exists")
    finally:
        connection.close()


def delete_category(category_id):
    connection = sqlite3.connect(DATABASE)
    connection.execute("PRAGMA foreign_keys = ON")
    try:
        cursor = connection.execute(
            "DELETE FROM categories WHERE id = ?",
            (category_id,)
        )
        connection.commit()
        print("Deleted" if cursor.rowcount else "ID not found")
    except sqlite3.IntegrityError:
        print("Cannot delete: products use this category")
    finally:
        connection.close()