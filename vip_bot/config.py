"""
Bot konfiguratsiyasi - .env faylidan o'qiladi
"""

from pydantic_settings import BaseSettings
from pydantic import Field
from typing import Optional


class Settings(BaseSettings):
    # Telegram
    BOT_TOKEN: str = Field(..., description="Telegram Bot Token (@BotFather dan)")
    ADMIN_IDS: str = Field(..., description="Admin Telegram ID'lari, vergul bilan")
    VIP_CHANNEL_ID: str = Field(..., description="VIP kanal ID (-100xxxxxxx)")
    CHANNEL_INVITE_LINK: Optional[str] = Field(None, description="Standart taklif havolasi")

    # Ma'lumotlar bazasi
    DATABASE_URL: str = Field("sqlite+aiosqlite:///./vip_bot.db", description="DB URL")

    # To'lov tizimlari
    CLICK_MERCHANT_ID: Optional[str] = Field(None)
    CLICK_SECRET_KEY: Optional[str] = Field(None)
    CLICK_SERVICE_ID: Optional[str] = Field(None)

    PAYME_MERCHANT_ID: Optional[str] = Field(None)
    PAYME_SECRET_KEY: Optional[str] = Field(None)
    PAYME_TEST_MODE: bool = Field(True)

    UZUM_MERCHANT_ID: Optional[str] = Field(None)
    UZUM_SECRET_KEY: Optional[str] = Field(None)

    CRYPTO_WALLET_BTC: Optional[str] = Field(None)
    CRYPTO_WALLET_USDT: Optional[str] = Field(None)
    CRYPTO_WALLET_ETH: Optional[str] = Field(None)

    # Obuna narxlari (so'm)
    PRICE_1_MONTH: int = Field(50000, description="1 oylik narx")
    PRICE_3_MONTH: int = Field(130000, description="3 oylik narx")
    PRICE_12_MONTH: int = Field(450000, description="12 oylik narx")

    # Referral tizimi
    REFERRAL_BONUS_DAYS: int = Field(7, description="Referral uchun bonus kunlar")

    # Tillar
    DEFAULT_LANGUAGE: str = Field("uz", description="Standart til (uz/ru/en)")

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

    @property
    def admin_ids_list(self) -> list[int]:
        """Admin ID'larni list formatida qaytaradi"""
        return [int(x.strip()) for x in self.ADMIN_IDS.split(",") if x.strip()]


settings = Settings()
