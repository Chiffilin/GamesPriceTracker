from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "GamesPriceTracker"

    database_url: str = "sqlite:///./prices.db"
    debug: bool = False

    model_config = SettingsConfigDict(
        env_file=".env",
        env_prefix="APP_",
    )


settings = Settings()
