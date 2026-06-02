import sqlite3

conn = sqlite3.connect("database/trading.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS prices (
    symbol TEXT NOT NULL,
    date DATE NOT NULL,

    open REAL,
    high REAL,
    low REAL,
    close REAL,

    volume INTEGER,

    PRIMARY KEY (symbol, date)
)
""")

conn.commit()
conn.close()

print("Database initialized successfully.")