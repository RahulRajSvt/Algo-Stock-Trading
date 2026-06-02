import sqlite3
import yfinance as yf

symbol = "RELIANCE.NS"

df = yf.download(
    symbol,
    period="5y",
    auto_adjust=True,
    progress=False
)
print(df.columns)

df.columns = df.columns.get_level_values(0)

df.reset_index(inplace=True)


conn = sqlite3.connect("database/trading.db")

for _, row in df.iterrows():
    conn.execute(
        """
        INSERT OR REPLACE INTO prices
        (
            symbol,
            date,
            open,
            high,
            low,
            close,
            volume
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
        (
            symbol,
            str(row["Date"]).split(" ")[0],
            float(row["Open"]),
            float(row["High"]),
            float(row["Low"]),
            float(row["Close"]),
            int(row["Volume"])
        )
    )

conn.commit()
conn.close()

print(f"Loaded {len(df)} rows for {symbol}")