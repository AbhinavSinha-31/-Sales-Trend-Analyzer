import sqlite3

conn = sqlite3.connect("sales.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS sales (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    date TEXT NOT NULL,
    product TEXT NOT NULL,
    quantity INTEGER NOT NULL,
    price REAL NOT NULL
)
""")

cursor.execute("DELETE FROM sales")

data = [
    ("2024-01-01", "Product A", 10, 20),
    ("2024-01-06", "Product A", 25, 20),
    ("2024-01-07", "Product A", 30, 20),
    ("2024-01-02", "Product B", 8, 15),
    ("2024-01-06", "Product B", 20, 15),
    ("2024-01-07", "Product B", 22, 15),
    ("2024-01-03", "Product C", 5, 30),
    ("2024-01-06", "Product C", 12, 30),
    ("2024-01-07", "Product C", 18, 30),
]

cursor.executemany(
    "INSERT INTO sales (date, product, quantity, price) VALUES (?, ?, ?, ?)",
    data
)

conn.commit()
conn.close()

print("✅ Database created successfully (sales.db)")
