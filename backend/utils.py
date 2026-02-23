import yfinance as yf
import pandas as pd
import os


def fetch_data(symbol='BTC-USD', period='1y', interval='1d'):
    """
    Fetches historical data for a given symbol.
    """
    print(f"Fetching data for {symbol}...")
    data = yf.download(symbol, period=period, interval=interval)

    if data.empty:
        print("No data found.")
        return None

    # Flatten MultiIndex columns if present (newer yfinance versions)
    if isinstance(data.columns, pd.MultiIndex):
        data.columns = data.columns.get_level_values(0)

    # Reset index so Date becomes a regular column
    data = data.reset_index()

    # Ensure the date column is named 'Date'
    if 'Date' not in data.columns:
        # Try to find and rename the date column
        for col in data.columns:
            if 'date' in str(col).lower() or 'Date' in str(col):
                data = data.rename(columns={col: 'Date'})
                break

    # Save to CSV
    file_path = os.path.join(os.path.dirname(__file__), 'bitcoin_data.csv')
    data.to_csv(file_path, index=False)
    print(f"Data saved to {file_path}")
    return file_path


if __name__ == "__main__":
    fetch_data()
