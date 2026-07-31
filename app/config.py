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

    # Access control — comma-separated Telegram user IDs allowed to use the bot.
    # Empty = bot is OPEN to everyone. Set your own user_id to keep it private.
    allowed_user_ids: str = ""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()  # type: ignore[call-arg]


def allowed_user_set() -> set[int]:
    """Parse ALLOWED_USER_IDS env into a set of ints. Empty = no restriction."""
    if not settings.allowed_user_ids.strip():
        return set()
    ids = set()
    for part in settings.allowed_user_ids.split(","):
        part = part.strip()
        if part.isdigit():
            ids.add(int(part))
    return ids
