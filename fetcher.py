import sqlite3 as sl3
import pandas as pd
from datetime import datetime
import os

DB_NAME = 'portfolio.db'
EXCEL_FILE = 'buys.xlsx'
EXCEL_FILE_SALES = 'sales.xlsx'

def format_ticker_for_india(ticker):

    ticker = str(ticker).upper().strip()
    if ticker.endswith('.NS') or ticker.endswith('.BO'):
        return ticker
    return f"{ticker}.NS"

def populate_from_excel(file_path):

    if not os.path.exists(file_path):
        print(f"Error: Could not find the file '{file_path}'")
        return

    try:
        df = pd.read_excel(file_path)
    except Exception as e:
        print(f"Error reading Excel file: {e}")
        return

    conn = sl3.connect(DB_NAME)
    conn.execute("PRAGMA foreign_keys = ON")
    c = conn.cursor()

    rows_added = 0
    print(f"Processing {len(df)} rows from {file_path}...")

    for index, row in df.iterrows():
        try:

            raw_ticker = row['Ticker']
            ticker = format_ticker_for_india(raw_ticker)
            
            price = float(row['Price'])
            quantity = int(row['Quantity'])


            try:
                trade_date = pd.to_datetime(
                    row['Date'], dayfirst=True, errors='coerce'
                )
                if pd.isna(trade_date):
                    trade_date = datetime.now()
                trade_date = trade_date.strftime('%Y-%m-%d')
            except:
                trade_date = datetime.now().strftime('%Y-%m-%d')


            c.execute(
                "INSERT OR IGNORE INTO stocks (ticker) VALUES (?)",
                (ticker,)
            )


            c.execute("SELECT id FROM stocks WHERE ticker = ?", (ticker,))
            result = c.fetchone()

            if not result:
                print(f"Error: Could not retrieve ID for {ticker}")
                continue

            stock_id = result[0]


            c.execute(
                """INSERT INTO trades 
                   (stock_id, price, quantity, trade_date)
                   VALUES (?, ?, ?, ?)""",
                (stock_id, price, quantity, trade_date)
            )


            conn.commit()
            
            rows_added += 1
            print(f"  [OK] Added: {quantity} of {ticker}")

        except Exception as e:
            print(f"  [ERROR] Row {index}: {e}")

    conn.close()
    print("-" * 30)
    print(f"Success: Added {rows_added} trades total.")

def populate_sales(file_path):
    if not os.path.exists(file_path):
        print("Error could not find '{file path}'") 
        return
    
    df = pd.read_excel(file_path)
    conn = sl3.connect(DB_NAME)
    c = conn.cursor()

    for _,row in df.iterrows():
        raw_ticker = row['ticker']
        ticker = format_ticker_for_india(raw_ticker)

        c.execute("INSERT OR IGNORE INTO stocks (ticker) VALUES (?)", (ticker,))
        c.execute("SELECT id FROM stocks WHERE ticker = ?",(ticker))
        stock_id = c.fetchone()[0]
        c.execute ("""INSET INTO sales (stock_id,sell_price,quantity,sell_date) VALUES(?,?,?,?)""",
                   (stock_id,row['Price'],row['Quantity'],str(row['Date'])))
    
    conn.commit()
    conn.close()


if __name__ == "__main__":
    populate_from_excel(EXCEL_FILE)