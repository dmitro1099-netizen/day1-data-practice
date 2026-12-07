import sqlite3

conn = sqlite3.connect("sql/demo.db")
conn.execute("CREATE TABLE IF NOT EXISTS orders(id INTEGER PRIMARY KEY, user_id INTEGER, status TEXT)")
conn.execute("DELETE FROM orders")
conn.executemany(
    "INSERT INTO orders(id, user_id, status) VALUES(?,?,?)",
    [(i, i % 20 + 1, "paid") for i in range(1, 101)],
)
conn.commit()

print("=== Без индекса ===")
for row in conn.execute("EXPLAIN QUERY PLAN SELECT * FROM orders WHERE user_id = 15"):
    print(row)

conn.execute("CREATE INDEX IF NOT EXISTS idx_orders_user_id ON orders(user_id)")
print("\n=== С индексом ===")
for row in conn.execute("EXPLAIN QUERY PLAN SELECT * FROM orders WHERE user_id = 15"):
    print(row)

conn.close()