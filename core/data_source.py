import yfinance as yf, pandas as pd

def fetch_prices(ticker, period='1y'):
    df=yf.download(ticker, period=period, auto_adjust=True, progress=False)
    return df.sort_index() if df is not None and not df.empty else pd.DataFrame()
