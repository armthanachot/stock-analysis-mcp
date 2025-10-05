# main.py
from mcp.server.fastmcp import FastMCP
from tools.indicator import calculate_stock_indicators
import json
from pydantic import BaseModel


mcp = FastMCP("stock_indicator_sv", port=3002)

# Define the request structure using TypedDict
class StockRequest(BaseModel):
    symbol: str
    start: str
    interval: str

# Alternative using dataclass (more features but requires conversion)
class StockRequestData:
    symbol: str
    start: str = "2020-01-01"
    interval: str = "1wk"

@mcp.tool()
def get_stock_indicators(request: StockRequest) -> str:
    """
    Calculate comprehensive technical indicators for a stock symbol.
    
    Args:
        request: StockRequest object containing:
            - symbol: Stock ticker symbol (e.g., "NVDA", "AAPL", "TSLA")
            - start: Start date in YYYY-MM-DD format
            - interval: Data interval - "1d", "1wk", "1mo"
    
    Returns:
        JSON string containing stock data with calculated technical indicators including:
        - RSI (14 periods)
        - SMA (20, 50, 100, 200 periods)
        - EMA (20, 50, 100, 200 periods)
        - MACD (12, 26, 9)
        - ADX with directional indicators
    """
    try:
        # Extract parameters from the request object with defaults
        symbol = request.symbol
        start = request.start
        interval = request.interval
        
        # Validate required parameter
        if not symbol:
            return json.dumps({"error": "Symbol is required"})
        
        print(f"Calculating indicators for {symbol} ({interval} from {start})")
        result = calculate_stock_indicators(symbol, start, interval)
        return result
    except Exception as e:
        return json.dumps({"error": f"Failed to calculate indicators: {str(e)}"})
    

# Entry point to run the server
if __name__ == "__main__":
    mcp.run(transport="sse") # ถ้าประกาศ sse ตอน connect ก็ต้อง /sse แทน /mcp