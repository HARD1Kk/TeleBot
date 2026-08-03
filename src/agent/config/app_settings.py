from pydantic import (
    Field,
)
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    token: str = Field(validation_alias="BOT_TOKEN")

    model_config = SettingsConfigDict(env_file=".env")


settings = Settings()
