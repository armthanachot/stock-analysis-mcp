import yfinance as yf
import pandas as pd
from stock_indicators import Quote, indicators
import matplotlib.pyplot as plt
from datetime import datetime

def calculate_stock_indicators(symbol, start="2020-01-01", interval="1wk"):
    """
    Calculate stock technical indicators for a given symbol
    
    Parameters:
    symbol (str): Stock symbol (e.g., "NVDA", "AAPL")
    start (str): Start date in YYYY-MM-DD format, default "2020-01-01"
    end (str): End date in YYYY-MM-DD format, default is current date
    interval (str): Data interval, default "1wk"
    
    Returns:
    str: JSON string containing stock data with calculated indicators
    """
    
    # Set end date to current date if not provided
    end = datetime.now().strftime("%Y-%m-%d")
    
    # Get stock data
    ticker = yf.Ticker(symbol)
    data = ticker.history(start=start, end=end, interval=interval)
    
    # Prepare DataFrame
    df = data.reset_index()
    df = df.rename(columns={
        "Date": "date",
        "Open": "open",
        "High": "high",
        "Low": "low",
        "Close": "close",
        "Volume": "volume"
    })
    
    # Create quotes for indicators
    quotes = [
        Quote(d, o, h, l, c, v)
        for d, o, h, l, c, v in zip(
            df["date"], df["open"], df["high"], df["low"], df["close"], df["volume"]
        )
    ]
    
    # -----------------------------
    # คำนวณ Indicator
    # -----------------------------
    rsi_results = indicators.get_rsi(quotes, 14)   # RSI 14 periods
    sma_20 = indicators.get_sma(quotes, 20)   # SMA 20 periods
    sma_50 = indicators.get_sma(quotes, 50)   # SMA 50 periods
    sma_100 = indicators.get_sma(quotes, 100)   # SMA 100 periods
    sma_200 = indicators.get_sma(quotes, 200)   # SMA 200 periods
    
    ema_20 = indicators.get_ema(quotes, 20)
    ema_50 = indicators.get_ema(quotes, 50)
    ema_100 = indicators.get_ema(quotes, 100)
    ema_200 = indicators.get_ema(quotes, 200)
    
    macd_results = indicators.get_macd(quotes, 12, 26, 9)
    adx_results = indicators.get_adx(quotes, lookback_periods=14)
    
    # -----------------------------
    # รวมผลลัพธ์กลับเข้า DataFrame
    # -----------------------------
    df["rsi"] = [r.rsi for r in rsi_results]
    df["sma_20"] = [s.sma for s in sma_20]
    df["sma_50"] = [s.sma for s in sma_50]
    df["sma_100"] = [s.sma for s in sma_100]
    df["sma_200"] = [s.sma for s in sma_200]
    df["ema_20"] = [e.ema for e in ema_20]
    df["ema_50"] = [e.ema for e in ema_50]
    df["ema_100"] = [e.ema for e in ema_100]
    df["ema_200"] = [e.ema for e in ema_200]
    df["macd"] = [m.macd for m in macd_results]
    df["macd_signal"] = [m.signal for m in macd_results]
    df["macd_hist"] = [m.histogram for m in macd_results]
    df["adx"] = [a.adx for a in adx_results]
    df["adx_r"] = [a.adxr for a in adx_results]
    df["plus_di"] = [a.pdi for a in adx_results]
    df["minus_di"] = [a.mdi for a in adx_results]
    df["adx_date"] = [a.date for a in adx_results]
    
    # Convert to JSON and return
    json_data = df.to_json(orient="records")
    return json_data

# Example usage
if __name__ == "__main__":
    # Test with default parameters
    result = calculate_stock_indicators("NVDA")
    print(result)