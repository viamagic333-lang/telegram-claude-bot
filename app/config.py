from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # Telegram
    bot_token: str

    # Anthropic
    anthropic_api_key: str
    anthropic_model: str = "claude-3-5-haiku-latest"
    max_tokens: int = 1024
    temperature: float = 0.7
    system_prompt: str = (
        "Ты дружелюбный помощник в Telegram-боте. "
        "Отвечай кратко, по делу, на русском языке."
    )

    # Runtime
    mode: str = "polling"
    webhook_url: str = ""
    webhook_port: int = 8000

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()  # type: ignore[call-arg]
