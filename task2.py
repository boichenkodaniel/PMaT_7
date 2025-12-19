import sqlite3

conn = sqlite3.connect("lab7.db")
cursor = conn.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY,
        name TEXT,
        age INTEGER
    )
""")

cursor.execute("INSERT INTO users (name, age) VALUES ('Анна', 25)")
cursor.execute("INSERT INTO users (name, age) VALUES ('Петр', 30)")
cursor.execute("Select * FROM users")
for note in cursor.fetchall():
    print(note)
conn.commit()

conn.close()
