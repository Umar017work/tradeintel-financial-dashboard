import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
env_path = Path(__file__).parent / '.env'
load_dotenv(dotenv_path=env_path)

class Config:
    """Consolidated configuration for TradeIntel."""
    
    # API Keys
    ALPHA_VANTAGE_KEY = os.getenv('ALPHA_VANTAGE_KEY') or os.getenv('ALPHA_VANTAGE_API_KEY')
    NEWS_API_KEY = os.getenv('NEWS_API_KEY')
    
    # API Base URLs
    ALPHA_VANTAGE_URL = "https://www.alphavantage.co/query"
    NEWS_API_URL = "https://newsapi.org/v2"
    
    # Flask Settings
    DEBUG = os.getenv('DEBUG', 'True').lower() == 'true'
    PORT = int(os.getenv('PORT', 5000))
    SECRET_KEY = os.getenv('SECRET_KEY', 'trade-intel-secret-key')
    
    # Resilience Settings
    MAX_RETRIES = 3
    BACKOFF_FACTOR = 2
    PAGE_SIZE = 12
    
    # Logging
    LOG_DIR = Path('logs')
    LOG_DIR.mkdir(exist_ok=True)
    LOG_FILE = LOG_DIR / 'app.log'

    @classmethod
    def validate(cls):
        """Checks if critical environment variables are set."""
        missing = []
        if not cls.ALPHA_VANTAGE_KEY: missing.append("ALPHA_VANTAGE_KEY")
        if not cls.NEWS_API_KEY: missing.append("NEWS_API_KEY")
        
        if missing:
            print(f"WARNING: Critical environment variables missing: {', '.join(missing)}")
            return False
        return True

# Validate on load
Config.validate()
