import sqlite3
from pathlib import Path
from backend.db_config import DATABASE

SCHEMA_FILE = Path(__file__).resolve().parent / "schema.sql"

connection = sqlite3.connect(DATABASE)
connection.execute("PRAGMA foreign_keys = ON")

try:
    with open(SCHEMA_FILE, "r", encoding="utf-8") as file:
        connection.executescript(file.read())

    connection.commit()

    tables = connection.execute(
        "SELECT name FROM sqlite_master WHERE type='table' ORDER BY name"
    ).fetchall()

    print("DATABASE:", DATABASE)
    print("SCHEMA:", SCHEMA_FILE)
    print("TABLES:", tables)

except sqlite3.Error as error:
    connection.rollback()
    print("DATABASE ERROR:", error)

finally:
    connection.close()