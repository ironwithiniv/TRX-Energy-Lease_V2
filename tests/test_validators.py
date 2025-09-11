"""Тесты для валидаторов."""

import pytest

from src.validators import (
    format_tron_address,
    is_valid_tron_address,
    validate_tron_address,
)


class TestTronAddressValidation:
    """Тесты валидации TRON-адресов."""
    
    def test_valid_tron_addresses(self):
        """Тест валидных TRON-адресов."""
        valid_addresses = [
            "TQn9Y2khEsLJW1ChVWFMSMeRDow5KcbLSE",
            "TLyqzVGLV1xkB4vRQR2vM4iv6yUCqKDZxa",
            "TR7NHqjeKQxGTCi8q8ZY4pL8otSzgjLj6t",
            "TSSMHYeV2uE9qYH95DqyoCuNCzEL1NvU3S",
            "TG3XXyExBkPp9nzdajDZsozEu4BkaSJozs",
        ]
        
        for address in valid_addresses:
            assert is_valid_tron_address(address), f"Address {address} should be valid"
            assert validate_tron_address(address) == address
    
    def test_invalid_tron_addresses(self):
        """Тест невалидных TRON-адресов."""
        invalid_addresses = [
            "",  # Пустая строка
            "TQn9Y2khEsLJW1ChVWFMSMeRDow5KcbLSEX",  # Слишком длинный
            "TQn9Y2khEsLJW1ChVWFMSMeRDow5KcbLS",   # Слишком короткий
            "UQn9Y2khEsLJW1ChVWFMSMeRDow5KcbLSE",   # Не начинается с T
            "TQn9Y2khEsLJW1ChVWFMSMeRDow5KcbLSE0",  # Содержит 0
            "TQn9Y2khEsLJW1ChVWFMSMeRDow5KcbLSEO",  # Содержит O
            "TQn9Y2khEsLJW1ChVWFMSMeRDow5KcbLSEI",  # Содержит I
            "TQn9Y2khEsLJW1ChVWFMSMeRDow5KcbLSEl",  # Содержит l
            "TQn9Y2khEsLJW1ChVWFMSMeRDow5KcbLSE T",  # Содержит пробел в середине
            "TQn9Y2khEsLJW1ChVWFMSMeRDow5KcbLSE\nT", # Содержит перенос строки в середине
            None,  # None
            123,   # Число
            [],    # Список
        ]
        
        for address in invalid_addresses:
            assert not is_valid_tron_address(address), f"Address {address} should be invalid"
            with pytest.raises(ValueError):
                validate_tron_address(address)
    
    def test_format_tron_address(self):
        """Тест форматирования TRON-адресов."""
        # Нормальный адрес
        address = "TQn9Y2khEsLJW1ChVWFMSMeRDow5KcbLSE"
        formatted = format_tron_address(address)
        assert formatted == "TQn9Y2...bLSE"
        
        # Короткий адрес
        short_address = "TQn9Y2khEs"
        formatted = format_tron_address(short_address)
        assert formatted == short_address
        
        # Пустой адрес
        assert format_tron_address("") == ""
        assert format_tron_address(None) == ""
