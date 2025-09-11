"""Тесты для подписи CatFee API."""

import base64
import hashlib
import hmac
from datetime import datetime, timezone

import os
import pytest

# Устанавливаем тестовые переменные окружения
os.environ.update({
    'BOT_TOKEN': '123456:ABCDEF',
    'TRON_PAYMENT_ADDRESS': 'TQn9Y2khEsLJW1ChVWFMSMeRDow5KcbLSE',
    'CATFEE_BASE_URL': 'https://nile.catfee.io',
    'CATFEE_API_KEY': 'test_key',
    'CATFEE_API_SECRET': 'test_secret',
    'PRICE_TRX': '5',
    'ENERGY_AMOUNT': '65000',
    'DURATION': '1h',
    'BRAND_NAME': 'TestBot'
})

from src.catfee_client import CatFeeClient


class TestCatFeeSigning:
    """Тесты подписи запросов CatFee API."""
    
    def setup_method(self):
        """Настройка для каждого теста."""
        self.client = CatFeeClient()
        self.client.api_key = "test_key"
        self.client.api_secret = "test_secret"
    
    def test_timestamp_generation(self):
        """Тест генерации timestamp."""
        timestamp = self.client._generate_timestamp()
        
        # Проверяем формат ISO8601
        assert timestamp.endswith('Z')
        assert len(timestamp) == 20  # 2025-09-11T14:00:00Z
        
        # Проверяем, что можно распарсить
        parsed = datetime.fromisoformat(timestamp.replace('Z', '+00:00'))
        assert parsed.tzinfo == timezone.utc
    
    def test_signature_generation(self):
        """Тест генерации подписи."""
        timestamp = "2025-09-11T14:00:00Z"
        method = "GET"
        request_path = "/v1/account"
        
        signature = self.client._generate_signature(timestamp, method, request_path)
        
        # Проверяем, что подпись - это Base64 строка
        assert isinstance(signature, str)
        assert len(signature) > 0
        
        # Проверяем, что это валидный Base64
        try:
            base64.b64decode(signature)
        except Exception:
            pytest.fail("Signature is not valid Base64")
    
    def test_signature_consistency(self):
        """Тест консистентности подписи."""
        timestamp = "2025-09-11T14:00:00Z"
        method = "GET"
        request_path = "/v1/account"
        
        # Одинаковые параметры должны давать одинаковую подпись
        sig1 = self.client._generate_signature(timestamp, method, request_path)
        sig2 = self.client._generate_signature(timestamp, method, request_path)
        
        assert sig1 == sig2
    
    def test_signature_different_parameters(self):
        """Тест изменения подписи при разных параметрах."""
        base_timestamp = "2025-09-11T14:00:00Z"
        base_method = "GET"
        base_path = "/v1/account"
        
        base_signature = self.client._generate_signature(
            base_timestamp, base_method, base_path
        )
        
        # Разный timestamp
        different_timestamp = "2025-09-11T15:00:00Z"
        sig_timestamp = self.client._generate_signature(
            different_timestamp, base_method, base_path
        )
        assert sig_timestamp != base_signature
        
        # Разный метод
        different_method = "POST"
        sig_method = self.client._generate_signature(
            base_timestamp, different_method, base_path
        )
        assert sig_method != base_signature
        
        # Разный путь
        different_path = "/v1/order"
        sig_path = self.client._generate_signature(
            base_timestamp, base_method, different_path
        )
        assert sig_path != base_signature
    
    def test_signature_manual_calculation(self):
        """Тест ручного расчета подписи."""
        timestamp = "2025-09-11T14:00:00Z"
        method = "GET"
        request_path = "/v1/account"
        
        # Ручной расчет
        message = timestamp + method.upper() + request_path
        expected_signature = base64.b64encode(
            hmac.new(
                self.client.api_secret.encode('utf-8'),
                message.encode('utf-8'),
                hashlib.sha256
            ).digest()
        ).decode('utf-8')
        
        # Сравниваем с методом клиента
        actual_signature = self.client._generate_signature(timestamp, method, request_path)
        
        assert actual_signature == expected_signature
    
    def test_headers_generation(self):
        """Тест генерации заголовков."""
        method = "GET"
        request_path = "/v1/account"
        
        headers = self.client._get_headers(method, request_path)
        
        # Проверяем наличие всех необходимых заголовков
        required_headers = ['CF-ACCESS-KEY', 'CF-ACCESS-SIGN', 'CF-ACCESS-TIMESTAMP', 'Content-Type']
        for header in required_headers:
            assert header in headers
        
        # Проверяем значения
        assert headers['CF-ACCESS-KEY'] == self.client.api_key
        assert headers['Content-Type'] == 'application/json'
        
        # Проверяем формат timestamp
        timestamp = headers['CF-ACCESS-TIMESTAMP']
        assert timestamp.endswith('Z')
        
        # Проверяем, что подпись не пустая
        assert headers['CF-ACCESS-SIGN'] != ""
