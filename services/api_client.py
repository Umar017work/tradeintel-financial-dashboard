import requests
import time
import logging
from config import Config

# Setup logging to both file and console
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(name)s: %(message)s',
    handlers=[
        logging.FileHandler(Config.LOG_FILE),
        logging.StreamHandler()
    ]
)

class APIClient:
    """
    Base API Client with production-grade features:
    - Shared Retry Logic with Exponential Backoff
    - Rate Limit Detection (429 and provider-specific)
    - Centralized Logging
    """
    
    def __init__(self, service_name):
        self.logger = logging.getLogger(service_name)
        self.max_retries = Config.MAX_RETRIES
        self.backoff_factor = Config.BACKOFF_FACTOR

    def _get(self, url, params=None, timeout=10, simulate_429=False):
        """Internal GET method with retry logic."""
        retry_count = 0
        
        while retry_count <= self.max_retries:
            try:
                # Simulation for testing rate limits
                if simulate_429:
                    self.logger.warning("Simulating 429 Rate Limit for testing.")
                    return type('MockResponse', (), {'status_code': 429, 'headers': {'Retry-After': '5'}, 'json': lambda self: {"message": "Simulated limit"}})()

                self.logger.info(f"GET {url} (Attempt {retry_count + 1})")
                response = requests.get(url, params=params, timeout=timeout)
                
                # 1. Handle HTTP Rate Limiting (429)
                if response.status_code == 429:
                    wait_time = self._calculate_wait(response, retry_count)
                    self.logger.warning(f"HTTP 429 Rate Limit. Waiting {wait_time}s...")
                    time.sleep(wait_time)
                    retry_count += 1
                    continue

                # 2. Handle Server Errors (5xx)
                if 500 <= response.status_code < 600:
                    wait_time = self.backoff_factor * (2 ** retry_count)
                    self.logger.error(f"Server Error {response.status_code}. Retrying in {wait_time}s...")
                    time.sleep(wait_time)
                    retry_count += 1
                    continue

                # 3. Check for Provider-Specific Rate Limits (e.g., Alpha Vantage "Note" or "Information")
                data = response.json() if response.status_code == 200 else {}
                rate_limited = False
                msg = "API request limit reached. Please wait and try again later."

                if isinstance(data, dict):
                    if "Note" in data:
                        self.logger.warning(f"Provider Rate Limit Notification (Note): {data['Note']}")
                        rate_limited = True
                    elif "Information" in data:
                        self.logger.warning(f"Provider Rate Limit Notification (Information): {data['Information']}")
                        rate_limited = True
                
                if rate_limited or response.status_code == 429:
                    if retry_count == self.max_retries:
                        return None # Service will handle the failure

                    # Free tier Alpha Vantage is very strict (5/min or 25/day). Let's wait.
                    wait_time = int(response.headers.get("Retry-After", 15))
                    time.sleep(wait_time) 
                    retry_count += 1
                    continue

                # 4. Return successful response
                return response

            except (requests.ConnectionError, requests.Timeout) as e:
                wait_time = self.backoff_factor * (2 ** retry_count)
                self.logger.error(f"Network error: {str(e)}. Retrying in {wait_time}s...")
                time.sleep(wait_time)
                retry_count += 1

            except Exception as e:
                self.logger.exception(f"Unexpected error: {str(e)}")
                break

        self.logger.error(f"Max retries reached for {url}")
        return None

    def _calculate_wait(self, response, retry_count):
        """Calculates wait time based on headers or exponential backoff."""
        retry_after = response.headers.get("Retry-After")
        if retry_after:
            try:
                return int(retry_after)
            except ValueError:
                return (self.backoff_factor * (2 ** retry_count))
        return (self.backoff_factor * (2 ** retry_count))

    def _handle_error(self, message, status_code=500):
        """Common error return format."""
        return {"success": False, "error": message, "status_code": status_code}
