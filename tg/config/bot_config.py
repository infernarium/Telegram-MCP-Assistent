from pydantic_settings import BaseSettings, SettingsConfigDict


class TelegramBotConfig(BaseSettings):
    BOT_TOKEN: str
    ADMIN_ID: int

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
    )


TG_BOT_CONFIG = TelegramBotConfig()
