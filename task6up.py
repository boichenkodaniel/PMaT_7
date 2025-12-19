import psycopg2

try:
    conn = psycopg2.connect(
        host="localhost",
        database="postgres",
        user="postgres",
        password="postgres"
    )
    print("✓ Подключение успешно!")

    cur = conn.cursor()

    cur.execute("CREATE TABLE IF NOT EXISTS test (id INT, data TEXT)")
    cur.execute("INSERT INTO test VALUES (1, 'Тест')")
    cur.execute("SELECT * FROM test")

    print("Результат:", cur.fetchall())

    conn.commit()
    cur.close()
    conn.close()

except Exception as e:
    print(f"✗ Ошибка: {e}")
