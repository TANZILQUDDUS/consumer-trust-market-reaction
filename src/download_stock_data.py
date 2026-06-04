import pandas as pd
import yfinance as yf
from pathlib import Path

companies = {
    "JPMorgan Chase": "JPM",
    "Bank of America": "BAC",
    "Wells Fargo": "WFC"
}

start_date = "2021-01-01"
end_date = "2025-12-31"

stock_frames = []

for company, ticker in companies.items():
    print(f"Downloading stock data for {company} ({ticker})...")

    stock = yf.download(
        ticker,
        start=start_date,
        end=end_date,
        progress=False,
        auto_adjust=False
    )

    # If yfinance gives multi-level columns, flatten them safely
    if isinstance(stock.columns, pd.MultiIndex):
        stock.columns = stock.columns.get_level_values(0)

    stock = stock.reset_index()

    # Keep only the columns we actually want
    stock = stock[["Date", "Open", "High", "Low", "Close", "Volume"]]

    stock["company"] = company
    stock["ticker"] = ticker

    stock_frames.append(stock)

stock_data = pd.concat(stock_frames, ignore_index=True)

output_path = Path("data/raw/stock_data.csv")
stock_data.to_csv(output_path, index=False)

print("Stock data saved successfully.")
print(f"Saved to: {output_path}")
print(stock_data.head())
print(stock_data.columns)