import sqlite3

conn = sqlite3.connect("school.db")
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY,
    name TEXT,
    age INTEGER,
    marks INTEGER
)
""")

# Insert data
cursor.execute("INSERT INTO students VALUES (1, 'Angela', 16, 85)")
cursor.execute("INSERT INTO students VALUES (2, 'John', 17, 72)")
cursor.execute("INSERT INTO students VALUES (3, 'Lisa', 16, 90)")

conn.commit()

# Select all
cursor.execute("SELECT * FROM students")

rows = cursor.fetchall()

for row in rows:
    print(row)

conn.close()