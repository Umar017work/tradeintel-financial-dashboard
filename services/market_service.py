from services.api_client import APIClient
from config import Config

class MarketService(APIClient):
    """Service for Alpha Vantage Market Data."""
    
    def __init__(self):
        super().__init__("MarketService")
        self.url = Config.ALPHA_VANTAGE_URL
        self.api_key = Config.ALPHA_VANTAGE_KEY

    def get_quote(self, symbol, simulate_429=False):
        """Fetches global quote for a symbol (Stock, FX, Crypto)."""
        if not self.api_key:
            return self._handle_error("Alpha Vantage API key missing", 401)

        params = {
            "function": "GLOBAL_QUOTE",
            "symbol": symbol,
            "apikey": self.api_key
        }

        response = self._get(self.url, params=params, simulate_429=simulate_429)
        
        if not response:
            return self._handle_error("Unable to retrieve market data after multiple attempts.", 503)

        data = response.json()
        
        # Alpha Vantage returns an empty {} or error message if symbol is wrong
        quote = data.get("Global Quote", {})
        if not quote:
            # Check for error message
            if "Error Message" in data:
                return {**self._handle_error(f"Invalid symbol: {symbol}", 400), "raw": data}
            return {**self._handle_error(f"No data found for symbol: {symbol}", 404), "raw": data}

        # Mapping Alpha Vantage's strange keys to clean human-readable keys
        return {
            "success": True,
            "symbol": quote.get("01. symbol"),
            "price": quote.get("05. price"),
            "change": quote.get("09. change"),
            "change_percent": quote.get("10. change percent"),
            "last_updated": quote.get("07. latest trading day"),
            "raw": quote
        }
