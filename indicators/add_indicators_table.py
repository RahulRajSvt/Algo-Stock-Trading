import sqlite3

conn = sqlite3.connect("database/trading.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS indicators (
    symbol TEXT NOT NULL,
    date DATE NOT NULL,

    ema20 REAL,
    ema50 REAL,
    ema200 REAL,

    rsi14 REAL,

    PRIMARY KEY (symbol, date)
)
""")

conn.commit()
conn.close()

print("Indicators table created successfully.")