import sqlite3 as sl3
import os

DB_NAME = 'portfolio.db'

def clear_database():
    if not os.path.exists(DB_NAME):
        print(f"Database '{DB_NAME}' does not exist.")
        return

    print("!!! WARNING !!!")
    print(f"This will DELETE ALL DATA from '{DB_NAME}'.")
    confirm = input("Are you sure you want to proceed? (yes/no): ").lower()

    if confirm != 'yes':
        print("Operation cancelled.")
        return

    try:
        conn = sl3.connect(DB_NAME)
        c = conn.cursor()
        
        conn.execute("PRAGMA foreign_keys = ON")

        
        c.execute("DELETE FROM trades")
        deleted_trades = c.rowcount
        print(f"Deleted {deleted_trades} records from 'trades' table.")

       
        c.execute("DELETE FROM stocks")
        deleted_stocks = c.rowcount
        print(f"Deleted {deleted_stocks} records from 'stocks' table.")

        
        try:
            c.execute("DELETE FROM sqlite_sequence WHERE name='trades' OR name='stocks'")
        except:
            pass 

        conn.commit()
        conn.close()
        
        print("-" * 30)
        print("Database cleared successfully.")

    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    clear_database()