from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Optional

class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="allow"  # <--- 核心！這會允許所有 .env 的變數，不會再噴 ValidationError
    )

    api_title: str = "十方資源科技後端管理系統"
    api_desc: str = "十方資源科技後端API"
    api_version: str = "1.0.0"
    db_user: str = "dino"
    upload_path: str = "d:/temp/uploads"
    database_url: str = "postgresql://postgres:0936284791@127.0.0.1/unitek"
    db_connect_string: str = "postgresql+asyncpg://postgres:0936284791@127.0.0.1/unitek"
    debug: bool = "False"
    app_port: int = "8000"

settings = Settings()

print(settings.api_title)