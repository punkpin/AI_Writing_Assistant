from pathlib import Path
from pydantic import Field
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    app_name: str = "AI-Writing-Assistant"
    data_dir: Path = Field(default=Path("./data"))
    openai_api_key: str = Field(default="", env="OPENAI_API_KEY")

    class Config:
        env_file = ".env"
        yaml_file = "settings.yaml"

settings = Settings()