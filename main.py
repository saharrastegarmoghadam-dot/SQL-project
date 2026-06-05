import sqlite3

conn = sqlite3.connect("sales.db")
cursor = conn.cursor()

# delete table if it already exists
cursor.execute("DROP TABLE IF EXISTS sales")

# create table
cursor.execute("""
CREATE TABLE sales (
    id INTEGER PRIMARY KEY,
    product TEXT,
    amount INTEGER,
    region TEXT
)
""")

conn.commit()

print("Table created successfully!")
cursor.execute("INSERT INTO sales VALUES (1, 'Apple', 100, 'USA')")
cursor.execute("INSERT INTO sales VALUES (2, 'Banana', 200, 'USA')")
cursor.execute("INSERT INTO sales VALUES (3, 'Orange', 150, 'UK')")
cursor.execute("INSERT INTO sales VALUES (4, 'Apple', 300, 'Canada')")

conn.commit()

print("Data inserted successfully!")
cursor.execute("SELECT * FROM sales")
rows = cursor.fetchall()

for row in rows:
    print(row)
    cursor.execute("SELECT SUM(amount) FROM sales")
print("Total Sales:", cursor.fetchone()[0])
cursor.execute("""
SELECT product, SUM(amount)
FROM sales
GROUP BY product
ORDER BY SUM(amount) DESC
""")

print(cursor.fetchall())
conn = sqlite3.connect("sales.db")
sqlite3.connect("sales.db")
cursor.execute("SELECT * FROM sales")
rows = cursor.fetchall()

for row in rows:
    print(row)
    cursor.execute("SELECT * FROM sales WHERE region = 'USA'")
print(cursor.fetchall())
cursor.execute("SELECT * FROM sales ORDER BY amount DESC")
print(cursor.fetchall())
cursor.execute("SELECT SUM(amount) FROM sales")
print(cursor.fetchone()[0])
cursor.execute("""
SELECT product, SUM(amount)
FROM sales
GROUP BY product
ORDER BY SUM(amount) DESC
""")

print(cursor.fetchall())
cursor.execute("""
SELECT region, SUM(amount)
FROM sales
GROUP BY region
""")

print(cursor.fetchall())