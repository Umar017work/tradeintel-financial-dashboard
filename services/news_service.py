from services.api_client import APIClient
from config import Config

class NewsService(APIClient):
    """Service for NewsAPI Financial News."""
    
    def __init__(self):
        super().__init__("NewsService")
        self.url = f"{Config.NEWS_API_URL}/everything"
        self.api_key = Config.NEWS_API_KEY

    def fetch_news(self, query="trading", page=1, simulate_429=False):
        """Fetches searchable news feed with pagination."""
        if not self.api_key:
            return self._handle_error("NewsAPI key missing", 401)

        params = {
            "q": query,
            "page": page,
            "pageSize": Config.PAGE_SIZE,
            "apiKey": self.api_key,
            "language": "en",
            "sortBy": "publishedAt"
        }

        response = self._get(self.url, params=params, simulate_429=simulate_429)
        
        if not response:
            return self._handle_error("Unable to retrieve news feed after multiple attempts.", 503)

        data = response.json()
        
        if response.status_code != 200:
            return self._handle_error(data.get("message", "API Error"), response.status_code)

        return {
            "success": True,
            "articles": data.get("articles", []),
            "totalResults": data.get("totalResults", 0),
            "page": page,
            "pageSize": Config.PAGE_SIZE
        }
