import yfinance as yf
import pandas as pd
from stock_indicators import Quote, indicators
import matplotlib.pyplot as plt
from datetime import datetime

symbol = yf.Ticker("NVDA")
symbol.info
symbol.calendar
symbol.analyst_price_targets
symbol.quarterly_income_stmt
data = symbol.history(start="2020-01-01", end="2025-10-03", interval='1wk') # return dataFrame

df = data.reset_index()
df = df.rename(columns={
    "Date": "date",
    "Open": "open",
    "High": "high",
    "Low": "low",
    "Close": "close",
    "Volume": "volume"
})

quotes = [
    Quote(d, o, h, l, c, v)
    for d, o, h, l, c, v in zip(
        df["date"], df["open"], df["high"], df["low"], df["close"], df["volume"]
    )
]

# -----------------------------
# คำนวณ Indicator
# -----------------------------
rsi_results = indicators.get_rsi(quotes, 14)   # RSI 14 week
sma_20 = indicators.get_sma(quotes, 20)   # SMA 20 week
sma_50 = indicators.get_sma(quotes, 50)   # SMA 50 week
sma_100 = indicators.get_sma(quotes, 100)   # SMA 100 week
sma_200 = indicators.get_sma(quotes, 200)   # SMA 200 week

ema_20 = indicators.get_ema(quotes, 20)
ema_50 = indicators.get_ema(quotes, 50)
ema_100 = indicators.get_ema(quotes, 100)
ema_200 = indicators.get_ema(quotes, 200)

macd_results = indicators.get_macd(quotes, 12, 26, 9)
df["macd"] = [m.macd for m in macd_results]
df["macd_signal"] = [m.signal for m in macd_results]
df["macd_hist"] = [m.histogram for m in macd_results]

adx_results = indicators.get_adx(quotes, lookback_periods=14)
df["adx"] = [a.adx for a in adx_results]
df["adx_r"] = [a.adxr for a in adx_results]
df["plus_di"] = [a.pdi for a in adx_results]
df["minus_di"] = [a.mdi for a in adx_results]
df["adx_date"] = [a.date for a in adx_results]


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

# -----------------------------
# แสดงผลลัพธ์ตัวอย่าง
# -----------------------------
# print(df.tail(10))
# df = df.dropna().reset_index(drop=True)
json_data = df.to_json(orient="records") 
print(json_data)