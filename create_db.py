import sqlite3

conn = sqlite3.connect("instance/database.db")

with open("database/schema.sql", "r") as f:
    schema = f.read()

conn.executescript(schema)

conn.commit()

conn.close()

print("Database Created Successfully")