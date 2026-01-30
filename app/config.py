from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Optional

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=['.env', '.env.local'], extra="ignore")

    DATABASE_URL: str
    DB_CONNECT_STRING: str
    HF_API_KEY: str
    API_DESC: str = "十方資源科技後端API"
    API_TITLE: str = "十方資源科技後端管理系統"
    API_VERSION: str = "1.0.0"
    APP_PORT: int = "8000"
    DB_USER: str = "dino"
    DEBUG: bool = "False"
    UPLOAD_PATH: str = "d:/temp/uploads"

settings = Settings()