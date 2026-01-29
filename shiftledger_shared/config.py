from pathlib import Path

from pydantic import ValidationError
from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = Path(__file__).resolve().parent.parent.parent.parent.parent.parent
ENV_FILE_PATH = BASE_DIR / ".env"


class Settings(BaseSettings):
    TELEGRAM_API_KEY: str
    DATABASE_URL: str
    model_config = SettingsConfigDict(env_file=(".env"), env_file_encoding="utf-8")


try:
    settings = Settings()  # type: ignore
except ValidationError as exc:
    raise ValueError("Not found env file") from exc
