import unittest
from unittest.mock import patch, MagicMock
import sys
import os

# Add parent directory to path so we can import services
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

class TestAPIClientRetry(unittest.TestCase):
    """Tests for the APIClient retry and rate-limit logic."""

    @patch('services.api_client.requests.get')
    def test_retries_on_500(self, mock_get):
        """Should retry 3 times on server errors (5xx)."""
        mock_response = MagicMock()
        mock_response.status_code = 500
        mock_get.return_value = mock_response

        from services.api_client import APIClient
        client = APIClient("TestClient")

        with patch('services.api_client.time.sleep') as mock_sleep:
            result = client._get("http://test.example.com")

        self.assertIsNone(result)
        self.assertEqual(mock_get.call_count, 4)  # 1 initial + 3 retries

    @patch('services.api_client.requests.get')
    def test_no_retry_on_401(self, mock_get):
        """Should NOT retry on authentication failures (4xx)."""
        mock_response = MagicMock()
        mock_response.status_code = 401
        mock_response.json.return_value = {}
        mock_get.return_value = mock_response

        from services.api_client import APIClient
        client = APIClient("TestClient")

        result = client._get("http://test.example.com")

        # 401 returns immediately without retry
        self.assertEqual(mock_get.call_count, 1)
        self.assertEqual(result.status_code, 401)

    @patch('services.api_client.requests.get')
    def test_handles_rate_limit_429(self, mock_get):
        """Should detect 429 and wait before retrying."""
        mock_response_429 = MagicMock()
        mock_response_429.status_code = 429
        mock_response_429.headers = {'Retry-After': '1'}
        mock_response_429.json.return_value = {}

        mock_response_ok = MagicMock()
        mock_response_ok.status_code = 200
        mock_response_ok.json.return_value = {"articles": [], "totalResults": 0}

        mock_get.side_effect = [mock_response_429, mock_response_ok]

        from services.api_client import APIClient
        client = APIClient("TestClient")

        with patch('services.api_client.time.sleep') as mock_sleep:
            result = client._get("http://test.example.com")

        self.assertIsNotNone(result)
        self.assertEqual(result.status_code, 200)
        mock_sleep.assert_called_once_with(1)

    @patch('services.api_client.requests.get')
    def test_simulate_429_flag(self, mock_get):
        """simulate_429=True should return a mock 429 without hitting the network."""
        from services.api_client import APIClient
        client = APIClient("TestClient")

        result = client._get("http://test.example.com", simulate_429=True)

        # When simulating, we should NOT have made any real network call
        mock_get.assert_not_called()
        self.assertEqual(result.status_code, 429)

    def test_handle_error_format(self):
        """_handle_error should return consistent dict format."""
        from services.api_client import APIClient
        client = APIClient("TestClient")
        error = client._handle_error("Test error", 503)

        self.assertFalse(error['success'])
        self.assertEqual(error['error'], "Test error")
        self.assertEqual(error['status_code'], 503)


if __name__ == '__main__':
    unittest.main()
