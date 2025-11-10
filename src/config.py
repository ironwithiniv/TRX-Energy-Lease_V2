"""Bot configuration implemented with Pydantic Settings."""

from pydantic import Field
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings."""
    
    # Telegram
    bot_token: str = Field(..., env="BOT_TOKEN")
    
    # Payment address
    tron_payment_address: str = Field(..., env="TRON_PAYMENT_ADDRESS")
    
    # CatFee API
    catfee_base_url: str = Field(default="https://api.catfee.io", env="CATFEE_BASE_URL")
    catfee_api_key: str = Field(..., env="CATFEE_API_KEY")
    catfee_api_secret: str = Field(..., env="CATFEE_API_SECRET")
    
    # Business rules
    price_trx: float = Field(default=5, env="PRICE_TRX")
    energy_amount: int = Field(default=65000, env="ENERGY_AMOUNT")
    duration: str = Field(default="1h", env="DURATION")
    brand_name: str = Field(default="CatFee Energy", env="BRAND_NAME")
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = False


# Global settings instance (lazy initialization)
_settings = None

def get_settings() -> Settings:
    """Obtain settings (lazy initialization)."""
    global _settings
    if _settings is None:
        _settings = Settings()
    return _settings

# Backward compatibility alias
settings = get_settings()
