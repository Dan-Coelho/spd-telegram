from typing import Literal

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    telegram_bot_token: str = Field(...)
    telegram_chat_id: str = Field(...)
    openai_api_key: str | None = None
    google_api_key: str | None = None
    news_api_key: str = Field(...)
    tickers: list[str] = Field(...)
    cron_schedule: str = "0 7 * * 1-5"
    lookback_days: int = 90
    news_lookback_hours: int = 48
    calendar_days_ahead: int = 5
    llm_provider: Literal["openai", "gemini", "groq"] = "openai"
    log_level: str = "INFO"

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    @field_validator("tickers", mode="before")
    @classmethod
    def parse_tickers(cls, value: str | list[str]) -> list[str]:
        if isinstance(value, str):
            return [ticker.strip() for ticker in value.split(",") if ticker.strip()]
        return value


settings = Settings()
