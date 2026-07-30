from anthropic import AsyncAnthropic

from app.config import settings

# AsyncAnthropic — асинхронный клиент, не блокирует event loop
# пока ждём ответ от API Claude. Важно для aiogram, который весь на async.
client = AsyncAnthropic(api_key=settings.anthropic_api_key)


async def ask_claude(history: list[dict]) -> str:
    """Принимает историю диалога в формате Anthropic messages API
    и возвращает текстовый ответ ассистента.

    history = [
        {"role": "user", "content": "Привет"},
        {"role": "assistant", "content": "Здравствуйте!"},
        {"role": "user", "content": "Как дела?"},
    ]
    """
    response = await client.messages.create(
        model=settings.anthropic_model,
        max_tokens=settings.max_tokens,
        temperature=settings.temperature,
        system=settings.system_prompt,
        messages=history,
    )
    # У Claude ответ — это список блоков. Для текстового ответа
    # всегда берём первый текстовый блок.
    return response.content[0].text
