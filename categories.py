import sqlite3

DATABASE = "instance/storepylot.db"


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


if __name__ == "__main__":
    add_category("Keyboards")
    print(get_categories())