import sqlite3

conn = sqlite3.connect("lab7.db")
cursor = conn.cursor()


cursor.execute("""
    CREATE TABLE IF NOT EXISTS departments (
        id INTEGER PRIMARY KEY,
        name TEXT
    )
""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS employees (
        id INTEGER PRIMARY KEY,
        name TEXT,
        dept_id INTEGER,
        FOREIGN KEY (dept_id) REFERENCES departments(id)
    )
""")

cursor.execute("INSERT INTO departments (name) VALUES ('IT')")
cursor.execute("INSERT INTO employees (name, dept_id) VALUES ('Мария', 1)")
cursor.execute("SELECT * FROM departments")
print(cursor.fetchone())
cursor.execute("SELECT * FROM employees")
print(cursor.fetchone())
conn.commit()

conn.close()