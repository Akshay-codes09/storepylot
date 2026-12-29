import os
import sqlite3

os.makedirs("instance", exist_ok=True)

connection = sqlite3.connect("instance/storepylot.db")

with open("schema.sql") as file:
    connection.executescript(file.read())

tables = connection.execute(
    "SELECT name FROM sqlite_master WHERE type = 'table'"
).fetchall()
print(tables)

connection.close()