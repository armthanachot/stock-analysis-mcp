# server.py

from mcp.server.fastmcp import FastMCP
from tools.indicator import calculate_stock_indicators
import json
from dotenv import load_dotenv

load_dotenv()

# This is the shared MCP server instance

@mcp.tool()
def get_stock_indicators(
    symbol: str,
    start: str = "2020-01-01",
    interval: str = "1wk"
) -> str:
    """
    Calculate comprehensive technical indicators for a stock symbol.
    
    Args:
        symbol: Stock ticker symbol (e.g., "NVDA", "AAPL", "TSLA")
        start: Start date in YYYY-MM-DD format (default: "2020-01-01")
        interval: Data interval - "1d", "1wk", "1mo" (default: "1wk")
    
    Returns:
        JSON string containing stock data with calculated technical indicators including:
        - RSI (14 periods)
        - SMA (20, 50, 100, 200 periods)
        - EMA (20, 50, 100, 200 periods)
        - MACD (12, 26, 9)
        - ADX with directional indicators
    """
    try:
        print("call the calculate_stock_indicators fn")
        result = calculate_stock_indicators(symbol, start, interval)
        return result
    except Exception as e:
        return json.dumps({"error": f"Failed to calculate indicators: {str(e)}"})
