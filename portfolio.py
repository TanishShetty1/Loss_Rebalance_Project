import sqlite3 as sl3

conn = sl3.connect('portfolio.db')
c = conn.cursor()

conn.execute("PRAGMA foreign_keys = ON")

c.execute("""
          CREATE TABLE IF NOT EXISTS stocks(
          id INTEGER PRIMARY KEY,
          ticker TEXT UNIQUE NOT NULL
          )
          """)

c.execute("""
            CREATE TABLE IF NOT EXISTS trades(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            stock_id INTEGER NOT NULL,
            price REAL NOT NULL,
            quantity INTEGER NOT NULL,
            trade_date TEXT NOT NULL,
            FOREIGN KEY (stock_id) REFERENCES stocks(id))
""")

c.execute("""
            CREATE TABLE IF NOT EXISTS sales(id INTEGER PRIMARY KEY AUTOINCREMENT,
          stock_id INTEGER NOT NULL,
          price REAL NOT NULL,
          quantity INTEGER NOT NULL,
          sell_date TEXT NOT NULL,
          FOREIGN KEY(stock_id) REFERENCES stocks(id))
""")
conn.commit()
conn.close()