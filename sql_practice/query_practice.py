import sqlite3

connection = sqlite3.connect("practice.db")
cursor = connection.cursor()

sql = """
SELECT
    c.city,
    COUNT(o.id) AS order_count,
    AVG(o.quantity * o.unit_price) AS avg_order_amount
FROM customers AS c
JOIN orders AS o
    ON c.id = o.customer_id
GROUP BY c.city
ORDER BY avg_order_amount DESC;
"""

rows = cursor.execute(sql).fetchall()

for row in rows:
    print(row)

connection.close()
