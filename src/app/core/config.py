from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "GamesPriceTracker"
    debug: bool = True
    db_url: str = "sqlite:///./games.db"

    class Config:
        env_file = ".env"
