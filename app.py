from flask import Flask, render_template, request, jsonify
from config import Config
from services.market_service import MarketService
from services.news_service import NewsService
from services.watchlist_service import WatchlistService
import logging

# Configuration logging is already handled in APIClient
logger = logging.getLogger("TradeIntelApp")

app = Flask(__name__)
app.config.from_object(Config)

# Initialize Services
market_service = MarketService()
news_service = NewsService()
watchlist_service = WatchlistService()

@app.route('/')
def index():
    """Main dashboard entry point."""
    return render_template('index.html')

@app.route('/api/market/<symbol>')
def get_market_data(symbol):
    """Endpoint for symbol price data."""
    simulate = request.args.get('simulate_429', 'false').lower() == 'true'
    logger.info(f"Market request for symbol: {symbol} (Simulate: {simulate})")
    result = market_service.get_quote(symbol, simulate_429=simulate)
    return jsonify(result), result.get("status_code", 200) if not result.get("success") else 200

@app.route('/api/news')
def get_news_data():
    """Endpoint for paginated news."""
    query = request.args.get('q', 'trading')
    page = int(request.args.get('page', 1))
    simulate = request.args.get('simulate_429', 'false').lower() == 'true'
    
    logger.info(f"News request: q={query}, page={page} (Simulate: {simulate})")
    result = news_service.fetch_news(query, page, simulate_429=simulate)
    return jsonify(result), result.get("status_code", 200) if not result.get("success") else 200

@app.route('/api/watchlist', methods=['GET'])
def get_watchlist():
    """Returns the user's watchlist."""
    return jsonify(watchlist_service.get_watchlist())

@app.route('/api/watchlist/<symbol>', methods=['POST'])
def add_to_watchlist(symbol):
    """Adds a symbol to the watchlist."""
    return jsonify(watchlist_service.add_symbol(symbol))

@app.route('/api/watchlist/<symbol>', methods=['DELETE'])
def remove_from_watchlist(symbol):
    """Removes a symbol from the watchlist."""
    return jsonify(watchlist_service.remove_symbol(symbol))

@app.errorhandler(404)
def handle_404(e):
    return jsonify({"success": False, "error": "Not Found"}), 404

@app.errorhandler(500)
def handle_500(e):
    return jsonify({"success": False, "error": "Internal Server Error"}), 500

if __name__ == '__main__':
    # Validate keys on startup
    if not Config.validate():
        print("-" * 60)
        print("CRITICAL: APP STARTING IN LIMITED MODE (MISSING API KEYS)")
        print("-" * 60)
    
    app.run(host='0.0.0.0', port=Config.PORT, debug=Config.DEBUG)
