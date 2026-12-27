import sqlite3

DATABASE = "instance/storepylot.db"


def run_change(sql, values):
    connection = sqlite3.connect(DATABASE)
    connection.execute("PRAGMA foreign_keys = ON")
    try:
        cursor = connection.execute(sql, values)
        connection.commit()
        print("Done" if cursor.rowcount else "ID not found")
    except sqlite3.IntegrityError as error:
        print("Could not save:", error)
    finally:
        connection.close()


def add_product(name, category_id, sku, purchase_price, selling_price):
    sql = (
        "INSERT INTO products (name, category_id, sku, "
        "purchase_price_paise, selling_price_paise) "
        "VALUES (?, ?, ?, ?, ?)"
    )
    values = (name, category_id, sku,
              round(purchase_price * 100), round(selling_price * 100))
    run_change(sql, values)


def get_products():
    sql = (
        "SELECT products.id, products.name, categories.name, "
        "products.sku, products.selling_price_paise "
        "FROM products "
        "JOIN categories ON products.category_id = categories.id "
        "WHERE products.is_active = 1"
    )
    connection = sqlite3.connect(DATABASE)
    rows = connection.execute(sql).fetchall()
    connection.close()
    return rows


def update_price(product_id, selling_price):
    run_change(
        "UPDATE products SET selling_price_paise = ? WHERE id = ?",
        (round(selling_price * 100), product_id)
    )


def remove_product(product_id):
    run_change(
        "UPDATE products SET is_active = 0 WHERE id = ?",
        (product_id,)
    )