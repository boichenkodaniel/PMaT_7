import sqlite3

conn = sqlite3.connect("lab7.db")
cursor = conn.cursor()

cursor.execute("UPDATE users SET age = 26 WHERE name = 'Анна'")
conn.commit()

cursor.execute("SELECT * FROM users WHERE name = 'Анна'")
print(cursor.fetchone())

conn.close()