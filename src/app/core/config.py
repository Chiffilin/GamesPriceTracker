from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

# Project root (where pyproject.toml is located)
BASE_DIR = Path(__file__).resolve().parent.parent.parent.parent
DATA_DIR = BASE_DIR / "data"


class Settings(BaseSettings):
    app_name: str = "GamesPriceTracker"

    database_url: str = f"sqlite:///{DATA_DIR}/prices.db"
    debug: bool = False

    # Security settings
    secret_key: str = "change-me-in-production-use-openssl-rand-hex-32"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30

    # Telegram settings
    telegram_bot_token: str | None = None

    model_config = SettingsConfigDict(
        env_file=".env",
        env_prefix="APP_",
    )


settings = Settings()
