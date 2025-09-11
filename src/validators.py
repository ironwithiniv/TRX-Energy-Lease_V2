"""Валидаторы для различных типов данных."""

import re
from typing import Optional


def is_valid_tron_address(address: str) -> bool:
    """
    Проверяет валидность TRON-адреса.
    
    TRON-адрес должен:
    - Начинаться с 'T'
    - Содержать 34 символа всего
    - Использовать Base58Check алфавит (без 0, O, I, l)
    
    Args:
        address: Строка для проверки
        
    Returns:
        True если адрес валидный, False иначе
    """
    if not address or not isinstance(address, str):
        return False
    
    # Убираем пробелы и переносы строк
    address = address.strip()
    
    # Паттерн для TRON-адреса: T + 33 символа Base58Check
    pattern = r'^T[1-9A-HJ-NP-Za-km-z]{33}$'
    
    return bool(re.match(pattern, address))


def validate_tron_address(address: str) -> str:
    """
    Валидирует TRON-адрес и возвращает его, если валидный.
    
    Args:
        address: TRON-адрес для валидации
        
    Returns:
        Валидный TRON-адрес
        
    Raises:
        ValueError: Если адрес невалидный
    """
    if not is_valid_tron_address(address):
        raise ValueError(f"Невалидный TRON-адрес: {address}")
    
    return address


def format_tron_address(address: str) -> str:
    """
    Форматирует TRON-адрес для отображения.
    
    Args:
        address: TRON-адрес
        
    Returns:
        Отформатированный адрес
    """
    if not address:
        return ""
    
    # Показываем первые 6 и последние 4 символа
    if len(address) > 10:
        return f"{address[:6]}...{address[-4:]}"
    
    return address
