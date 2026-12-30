import sqlite3
from backend.db_config import DATABASE

def add_product(name, category_id, sku, purchase_price, selling_price):
    connection = sqlite3.connect(DATABASE)
    connection.execute("PRAGMA foreign_keys = ON")
    try:
        connection.execute(
            """INSERT INTO products
               (name, category_id, sku,
                purchase_price_paise, selling_price_paise)
               VALUES (?, ?, ?, ?, ?)""",
            (name, category_id, sku,
             round(purchase_price * 100), round(selling_price * 100))
        )
        connection.commit()
        print("Added:", name)
    except sqlite3.IntegrityError as error:
        print("Could not add:", error)
    finally:
        connection.close()


def get_products():
    connection = sqlite3.connect(DATABASE)
    rows = connection.execute(
        """SELECT products.id, products.name, categories.name,
                  products.sku, products.selling_price_paise,
                  products.stock_quantity 
           FROM products
           JOIN categories ON products.category_id = categories.id
           WHERE products.is_active = 1"""
    ).fetchall()
    connection.close()
    return rows


def update_price(product_id, selling_price):
    connection = sqlite3.connect(DATABASE)
    try:
        cursor = connection.execute(
            "UPDATE products SET selling_price_paise = ? WHERE id = ?",
            (round(selling_price * 100), product_id)
        )
        connection.commit()
        if cursor.rowcount:
            print("Price updated")
        else:
            print("ID not found")
    except sqlite3.IntegrityError:
        print("Price cannot be negative")
    finally:
        connection.close()


def remove_product(product_id):
    connection = sqlite3.connect(DATABASE)
    cursor = connection.execute(
        "UPDATE products SET is_active = 0 WHERE id = ?",
        (product_id,)
    )
    connection.commit()
    connection.close()
    if cursor.rowcount:
        print("Removed")
    else:
        print("ID not found")

def get_inventory():
    connection = sqlite3.connect(DATABASE)
    rows = connection.execute(
        """SELECT products.id, products.name, categories.name,
                  products.sku, products.selling_price_paise,
                  products.stock_quantity, products.purchase_price_paise
           FROM products
           JOIN categories ON products.category_id = categories.id
           WHERE products.is_active = 1"""
    ).fetchall()
    connection.close()
    return rows

def get_low_stock():
    connection = sqlite3.connect(DATABASE)
    rows = connection.execute(
        """SELECT products.id,
                products.name, 
                  products.sku,
                  products.stock_quantity
           FROM products
           JOIN categories ON products.category_id = categories.id
           WHERE products.is_active = 1 AND products.stock_quantity <= 5"""
    ).fetchall()
    connection.close()
    return rows