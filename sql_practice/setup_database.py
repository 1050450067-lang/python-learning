import sqlite3

connection = sqlite3.connect("practice.db")
cursor = connection.cursor()

cursor.execute(
    """
    CREATE TABLE IF NOT EXISTS customers (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        city TEXT NOT NULL,
        signup_date TEXT NOT NULL
    )
    """
)

cursor.execute(
    """
    CREATE TABLE IF NOT EXISTS orders (
        id INTEGER PRIMARY KEY,
        customer_id INTEGER NOT NULL,
        product TEXT NOT NULL,
        quantity INTEGER NOT NULL,
        unit_price REAL NOT NULL,
        order_date TEXT NOT NULL,
        FOREIGN KEY (customer_id) REFERENCES customers(id)
    )
    """
)

customers = [
    (1, "程上涛", "南宁", "2026-11-01"),
    (2, "客户A", "深圳", "2026-11-05"),
    (3, "客户B", "广州", "2026-11-08"),
    (4, "客户C", "深圳", "2026-11-10"),
    (5, "客户D", "南宁", "2026-11-12"),
    (6, "客户E", "广州", "2026-11-15"),
    (7, "客户F", "深圳", "2026-11-18"),
    (8, "客户G", "南宁", "2026-11-20"),
]

orders = [
    (1001, 1, "键盘", 2, 199, "2026-12-01"),
    (1002, 2, "鼠标", 3, 99, "2026-12-01"),
    (1003, 3, "显示器", 1, 899, "2026-12-02"),
    (1004, 4, "键盘", 5, 199, "2026-12-03"),
    (1005, 5, "耳机", 2, 299, "2026-12-04"),
    (1006, 6, "鼠标", 10, 99, "2026-12-05"),
    (1007, 7, "显示器", 2, 899, "2026-12-06"),
    (1008, 8, "耳机", 4, 299, "2026-12-07"),
]

cursor.executemany(
    """
    INSERT OR IGNORE INTO customers (id, name, city, signup_date)
    VALUES (?, ?, ?, ?)
    """,
    customers,
)

cursor.executemany(
    """
    INSERT OR IGNORE INTO orders
    (id, customer_id, product, quantity, unit_price, order_date)
    VALUES (?, ?, ?, ?, ?, ?)
    """,
    orders,
)
connection.commit()
connection.close()

print("数据库创建完成：practice.db")
