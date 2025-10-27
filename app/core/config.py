from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    APP_AUTHOR: str = "Unknown"
    APP_TITLE: str = "Note App"
    DESCRIPTION: str = "Simple CRUD app with FastAPI"

    POSTGRES_DB: str
    POSTGRES_USER: str
    POSTGRES_PASSWORD: str
    DATABASE_URL: str

    PRODUCTION: bool = False

    SECRET_WORD: str = "SECRET"

    REDIS_LINK: str
    CHAT_HISTORY_KEY: str
    MAX_HISTORY: int

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore",
    )


settings = Settings()
