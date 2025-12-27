import sqlite3

conn = sqlite3.connect('database.db')
cursor = conn.cursor()

# USERS TABLE
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    email TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL
)
""")

# SHOPS TABLE (1 user = 1 shop)
cursor.execute("""
CREATE TABLE IF NOT EXISTS shops (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER UNIQUE,
    shop_name TEXT,
    area TEXT,
    category TEXT,
    description TEXT,
    phone TEXT
)
""")

# ITEMS TABLE
cursor.execute("""
CREATE TABLE IF NOT EXISTS items (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    shop_id INTEGER,
    item_name TEXT,
    item_price TEXT,
    item_category TEXT,
    item_description TEXT,
    item_image TEXT,
    availability INTEGER,
    quantity TEXT
)
""")

conn.commit()
conn.close()
print("📌 Database ready successfully!")
