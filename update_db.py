import sqlite3

conn = sqlite3.connect("instance/database.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS evaluations(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    exam_id INTEGER,
    student_name TEXT,
    total_score REAL,
    percentage REAL,
    feedback TEXT
)
""")

conn.commit()
conn.close()

print("Evaluations Table Created")