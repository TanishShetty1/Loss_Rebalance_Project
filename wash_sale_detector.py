import sqlite3 as sql3
import pandas as pd
from datetime import timedelta

DB_NAME = 'portfolio.db'

def detect_wash_sale():
    