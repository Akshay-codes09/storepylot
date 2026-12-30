import sqlite3
from backend.db_config import DATABASE

connection = sqlite3.connect(DATABASE)

with open("backend/schema.sql", "r") as file:
    connection.executescript(file.read())

connection.commit()

tables = connection.execute(
    "SELECT name FROM sqlite_master WHERE type='table'"
).fetchall()

print("DATABASE:", DATABASE)
print("TABLES:", tables)

connection.close()

print("Database initialized successfully!")