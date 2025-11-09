"""Конфигурация бота с использованием Pydantic Settings."""

import os
from typing import Optional

from pydantic import Field
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Настройки приложения."""
    
    # Telegram
    bot_token: str = Field(..., env="BOT_TOKEN")
    
    # Платёжный адрес
    tron_payment_address: str = Field(..., env="TRON_PAYMENT_ADDRESS")
    
    # CatFee API
    catfee_base_url: str = Field(default="https://api.catfee.io", env="CATFEE_BASE_URL")
    catfee_api_key: str = Field(..., env="CATFEE_API_KEY")
    catfee_api_secret: str = Field(..., env="CATFEE_API_SECRET")
    
    # Бизнес-настройки
    price_trx: float = Field(default=5, env="PRICE_TRX")
    energy_amount: int = Field(default=65000, env="ENERGY_AMOUNT")
    duration: str = Field(default="1h", env="DURATION")
    brand_name: str = Field(default="CatFee Energy", env="BRAND_NAME")
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = False


# Глобальный экземпляр настроек (ленивая инициализация)
_settings = None

def get_settings() -> Settings:
    """Получить настройки (ленивая инициализация)."""
    global _settings
    if _settings is None:
        _settings = Settings()
    return _settings

# Для обратной совместимости
settings = get_settings()
