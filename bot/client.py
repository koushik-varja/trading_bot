import hashlib
import hmac
import time
from urllib.parse import urlencode

import requests


class BinanceFuturesClient:
    """
    Small Binance Futures Testnet REST client.

    This class handles:
    - request signing
    - authenticated requests
    - API errors
    - network errors
    """

    def __init__(self, api_key: str, api_secret: str, base_url: str, logger):
        self.api_key = api_key
        self.api_secret = api_secret.encode("utf-8")
        self.base_url = base_url.rstrip("/")
        self.logger = logger

    def _generate_signature(self, params: dict) -> str:
        query_string = urlencode(params)
        return hmac.new(
            self.api_secret,
            query_string.encode("utf-8"),
            hashlib.sha256,
        ).hexdigest()

    def _signed_request(self, method: str, endpoint: str, params: dict):
        request_params = params.copy()
        request_params["timestamp"] = int(time.time() * 1000)
        request_params["recvWindow"] = 5000
        request_params["signature"] = self._generate_signature(request_params)

        url = f"{self.base_url}{endpoint}"
        headers = {
            "X-MBX-APIKEY": self.api_key
        }

        safe_log_params = request_params.copy()
        safe_log_params["signature"] = "***hidden***"

        self.logger.info(
            "API REQUEST | method=%s | endpoint=%s | params=%s",
            method,
            endpoint,
            safe_log_params,
        )

        try:
            response = requests.request(
                method=method,
                url=url,
                headers=headers,
                params=request_params,
                timeout=15,
            )

            self.logger.info(
                "API RESPONSE | status_code=%s | response=%s",
                response.status_code,
                response.text,
            )

            if response.status_code >= 400:
                try:
                    error_payload = response.json()
                except ValueError:
                    error_payload = {"message": response.text}

                raise RuntimeError(f"Binance API error: {error_payload}")

            return response.json()

        except requests.exceptions.Timeout:
            self.logger.error("NETWORK ERROR | Request timed out")
            raise RuntimeError("Network error: request timed out.")

        except requests.exceptions.ConnectionError:
            self.logger.error("NETWORK ERROR | Connection failed")
            raise RuntimeError("Network error: failed to connect to Binance testnet.")

        except requests.exceptions.RequestException as exc:
            self.logger.error("NETWORK ERROR | %s", str(exc))
            raise RuntimeError(f"Network error: {str(exc)}")

    def place_order(self, order_payload: dict):
        return self._signed_request(
            method="POST",
            endpoint="/fapi/v1/order",
            params=order_payload,
        )