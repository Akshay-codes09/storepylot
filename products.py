import sqlite3

DATABASE = "instance/storepylot.db"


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
                  products.sku, products.selling_price_paise
           FROM products
           JOIN categories ON products.category_id = categories.id"""
    ).fetchall()
    connection.close()
    return rows