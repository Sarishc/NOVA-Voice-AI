from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    OPENAI_API_KEY: str
    GOOGLE_CREDENTIALS_PATH: str | None = None
    OFFLINE_MODE: bool = True
    GMAIL_TOKEN_PATH: str = "gmail_token.json"
    CALENDAR_TOKEN_PATH: str = "calendar_token.json"
    DEFAULT_LANGUAGE: str = "en"

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"  # Ignore extra environment variables
    )

settings = Settings()
