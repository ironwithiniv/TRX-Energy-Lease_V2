"""Клиент для работы с CatFee API."""

import base64
import hashlib
import hmac
import time
from datetime import datetime, timezone
from typing import Any, Dict, Optional
from urllib.parse import urlencode

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

from .config import settings


class CatFeeAPIError(Exception):
    """Исключение для ошибок CatFee API."""
    
    def __init__(self, message: str, code: Optional[str] = None, data: Optional[Dict] = None):
        super().__init__(message)
        self.code = code
        self.data = data


class CatFeeClient:
    """Клиент для работы с CatFee API."""
    
    def __init__(self):
        self.base_url = settings.catfee_base_url.rstrip('/')
        self.api_key = settings.catfee_api_key
        self.api_secret = settings.catfee_api_secret
        
        # Настройка сессии с ретраями
        self.session = requests.Session()
        retry_strategy = Retry(
            total=1,  # 1 ретрай для GET запросов
            backoff_factor=1,
            status_forcelist=[429, 500, 502, 503, 504],
        )
        adapter = HTTPAdapter(max_retries=retry_strategy)
        self.session.mount("http://", adapter)
        self.session.mount("https://", adapter)
        
        # Таймауты
        self.timeout = 20
    
    def _generate_timestamp(self) -> str:
        """Генерирует timestamp в UTC ISO8601 формате."""
        return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    
    def _generate_signature(self, timestamp: str, method: str, request_path: str) -> str:
        """
        Генерирует подпись для запроса.
        
        Args:
            timestamp: Временная метка
            method: HTTP метод (GET, POST)
            request_path: Путь запроса с query параметрами
            
        Returns:
            Base64-кодированная подпись
        """
        # Строка для подписи: timestamp + method + requestPath
        message = timestamp + method.upper() + request_path
        
        # HMAC-SHA256
        signature = hmac.new(
            self.api_secret.encode('utf-8'),
            message.encode('utf-8'),
            hashlib.sha256
        ).digest()
        
        # Base64 кодирование
        return base64.b64encode(signature).decode('utf-8')
    
    def _get_headers(self, method: str, request_path: str) -> Dict[str, str]:
        """Генерирует заголовки для запроса."""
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
        Выполняет HTTP запрос к CatFee API.
        
        Args:
            method: HTTP метод
            path: Путь API
            params: Query параметры
            data: Тело запроса
            
        Returns:
            Ответ API
            
        Raises:
            CatFeeAPIError: При ошибке API
        """
        # Формируем полный путь с query параметрами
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
            
            # Проверяем код ответа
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
        Получает информацию об аккаунте.
        
        Returns:
            Информация об аккаунте
        """
        return self._make_request('GET', '/v1/account')
    
    def create_order(self, receiver: str, quantity: int = 65000, 
                    duration: str = "1h", client_order_id: Optional[str] = None, 
                    activate: bool = True) -> Dict[str, Any]:
        """
        Создает ордер на покупку энергии.
        
        Args:
            receiver: TRON-адрес получателя
            quantity: Количество энергии (минимум 65000)
            duration: Длительность аренды (только "1h")
            client_order_id: ID ордера клиента (опционально)
            activate: Активировать ордер сразу
            
        Returns:
            Информация о созданном ордере
        """
        if quantity < 65000:
            raise ValueError("Минимальное количество энергии: 65000")
        
        if duration != "1h":
            raise ValueError("Поддерживается только длительность 1h")
        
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
        Получает информацию об ордере.
        
        Args:
            order_id: ID ордера
            
        Returns:
            Информация об ордере
        """
        return self._make_request('GET', f'/v1/order/{order_id}')


# Глобальный экземпляр клиента
catfee_client = CatFeeClient()
