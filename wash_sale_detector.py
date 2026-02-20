import sqlite3 as sql3
import pandas as pd
from datetime import timedelta

DB_NAME = 'portfolio.db'

def detect_wash_sales():
    conn = sql3.connect(DB_NAME)
    
    buys_df = pd.read_sql_query("""
        SELECT s.ticker,t.price,t.quantity, t.trade_date
        FROM trades t JOIN stocks s ON t.stocks_id = s.id 
                                """,conn)
    
    sales_df = pd.read_sql_query("""
        SELECT s.ticker,sa.sell_price,sa.quantity,sa.sell_date FROM sales sa JOIN stocks s ON sa.stock_id = s.stock_id

    """,conn)
    conn.close()

    buys_df['trade_date'] = pd.to_datetime(buys_df['trade_date'])
    sales_df['sell_date'] = pd.to_datetime(sales_df['sell_date'])

    wash_sales_alerts = []

    for _,sale in sales_df.iterrows():
        ticker = sale['ticker']
        sell_date = sale['sell_date']

        window_start = sell_date - timedelta(days=30)
        window_end = sell_date + timedelta(days=30)

        conflicting_buys = buys_df[
            (buys_df['ticker']==ticker) & 
            (buys_df['ticker']>=window_start) & 
            (buys_df['trade_date']<=window_end)
        ]

        for _, buy in conflicting_buys.iterrows():
            wash_sales_alerts.append(
                {
                    'Ticker ' : ticker,
                    'Sale Date' : sell_date.strftime('%Y-%m-%d'),
                    'Buy Date '  : buy['trade_date'].strftime('%Y-%m-%d'),
                    'Days Difference ' : (buy['trade_date'] - sell_date).days,
                    'Status' : 'WASH SALE DETECTED'
                }
            )
    
    if wash_sales_alerts:
        report = pd.DataFrame(wash_sales_alerts)
        print("\n--- COMPLIANCE REPORT: WASH SALES ---")
        print(report.to_string(index=False))
    else:
        print("\nNo wash sales detected. All trades compliant.")

if __name__ == "__main__":
    detect_wash_sales()
