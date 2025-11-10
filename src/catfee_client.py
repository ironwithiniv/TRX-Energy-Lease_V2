"""Client for interacting with the CatFee API."""

import base64
import hashlib
import hmac
from datetime import datetime, timezone
from typing import Any, Dict, Optional
from urllib.parse import urlencode

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

from .config import settings


class CatFeeAPIError(Exception):
    """Custom exception for CatFee API errors."""
    
    def __init__(self, message: str, code: Optional[str] = None, data: Optional[Dict] = None):
        super().__init__(message)
        self.code = code
        self.data = data


class CatFeeClient:
    """HTTP client that encapsulates CatFee API calls."""
    
    def __init__(self):
        self.base_url = settings.catfee_base_url.rstrip('/')
        self.api_key = settings.catfee_api_key
        self.api_secret = settings.catfee_api_secret
        
        # Configure a session with basic retry logic
        self.session = requests.Session()
        retry_strategy = Retry(
            total=1,  # Retry GET requests once
            backoff_factor=1,
            status_forcelist=[429, 500, 502, 503, 504],
        )
        adapter = HTTPAdapter(max_retries=retry_strategy)
        self.session.mount("http://", adapter)
        self.session.mount("https://", adapter)
        
        # Default request timeout (seconds)
        self.timeout = 20
    
    def _generate_timestamp(self) -> str:
        """Generate a timestamp in UTC ISO8601 format."""
        return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    
    def _generate_signature(self, timestamp: str, method: str, request_path: str) -> str:
        """
        Generate a request signature.
        
        Args:
            timestamp: Current timestamp string
            method: HTTP method (GET, POST, etc.)
            request_path: Request path including query parameters
            
        Returns:
            Base64-encoded signature
        """
        # Message format: timestamp + method + requestPath
        message = timestamp + method.upper() + request_path
        
        # HMAC-SHA256
        signature = hmac.new(
            self.api_secret.encode('utf-8'),
            message.encode('utf-8'),
            hashlib.sha256
        ).digest()
        
        # Base64 encoding
        return base64.b64encode(signature).decode('utf-8')
    
    def _get_headers(self, method: str, request_path: str) -> Dict[str, str]:
        """Generate headers for the outgoing request."""
        timestamp = self._generate_timestamp()
        signature = self._generate_signature(timestamp, method, request_path)
        
        return {
            'CF-ACCESS-KEY': self.api_key,
            'CF-ACCESS-SIGN': signature,
            'CF-ACCESS-TIMESTAMP': timestamp,
            'Content-Type': 'application/json',
        }
    
    def _make_request(self, method: str, path: str, params: Optional[Dict] = None, 
                     data: Optional[Dict] = None) -> Dict[str, Any]:
        """
        Perform an HTTP request to the CatFee API.
        
        Args:
            method: HTTP method
            path: API path
            params: Query parameters
            data: Request body
            
        Returns:
            Parsed JSON response
            
        Raises:
            CatFeeAPIError: On API or HTTP errors
        """
        # Build request path with query parameters
        if params:
            query_string = urlencode(params)
            request_path = f"{path}?{query_string}"
        else:
            request_path = path
        
        url = f"{self.base_url}{request_path}"
        headers = self._get_headers(method, request_path)
        
        try:
            response = self.session.request(
                method=method,
                url=url,
                headers=headers,
                json=data,
                timeout=self.timeout
            )
            response.raise_for_status()
            
            result = response.json()
            
            # Check API-level status code
            if result.get('code') != '0':
                raise CatFeeAPIError(
                    message=result.get('msg', 'Unknown error'),
                    code=result.get('code'),
                    data=result
                )
            
            return result
            
        except requests.exceptions.RequestException as e:
            raise CatFeeAPIError(f"HTTP error: {str(e)}")
        except ValueError as e:
            raise CatFeeAPIError(f"Invalid JSON response: {str(e)}")
    
    def get_account(self) -> Dict[str, Any]:
        """
        Retrieve CatFee account information.
        
        Returns:
            Account payload
        """
        return self._make_request('GET', '/v1/account')
    
    def create_order(self, receiver: str, quantity: int = 65000, 
                    duration: str = "1h", client_order_id: Optional[str] = None, 
                    activate: bool = True) -> Dict[str, Any]:
        """
        Create a new energy rental order.
        
        Args:
            receiver: TRON address of the recipient
            quantity: Energy amount (minimum 65000)
            duration: Rental period ("1h" only)
            client_order_id: Optional client-provided ID
            activate: Whether to activate immediately
            
        Returns:
            Order payload
        """
        if quantity < 65000:
            raise ValueError("Minimum energy amount is 65000")
        
        if duration != "1h":
            raise ValueError("Only the 1h duration is supported")
        
        data = {
            'receiver': receiver,
            'quantity': quantity,
            'duration': duration,
            'activate': activate
        }
        
        if client_order_id:
            data['client_order_id'] = client_order_id
        
        return self._make_request('POST', '/v1/order', data=data)
    
    def get_order(self, order_id: str) -> Dict[str, Any]:
        """
        Retrieve information about a specific order.
        
        Args:
            order_id: Unique order identifier
            
        Returns:
            Order payload
        """
        return self._make_request('GET', f'/v1/order/{order_id}')


# Global CatFee client instance
catfee_client = CatFeeClient()
