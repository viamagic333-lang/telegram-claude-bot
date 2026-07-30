from aiogram import F, Router
from aiogram.types import Message

from app.llm import ask_claude

router = Router(name=__name__)

# In-memory хранилище истории диалогов по user_id.
# Для прода — заменить на Redis/PostgreSQL, иначе при перезапуске
# история пропадает, а в многопоточной среде будет течь память.
histories: dict[int, list[dict]] = {}

# Сколько последних сообщений держим в контексте.
# Больше = лучше понимает контекст, но дороже (токены платные).
MAX_HISTORY = 10


@router.message(F.text)
async def handle_text(message: Message) -> None:
    user_id = message.from_user.id
    history = histories.setdefault(user_id, [])

    history.append({"role": "user", "content": message.text})
    # Оставляем только последние N сообщений, чтобы не раздуть prompt.
    history = history[-MAX_HISTORY:]
    histories[user_id] = history

    # Показываем "печатает..." пока ждём ответ от Claude.
    await message.chat.do("typing")

    try:
        reply = await ask_claude(history)
    except Exception as e:
        await message.answer(f"⚠️ Ошибка при обращении к Claude: {e}")
        # Откатываем последнее сообщение пользователя из истории,
        # чтобы при ретрае не было дубля.
        histories[user_id] = histories[user_id][:-1]
        return

    history.append({"role": "assistant", "content": reply})
    histories[user_id] = history

    # Telegram ограничивает одно сообщение 4096 символами.
    if len(reply) <= 4096:
        await message.answer(reply)
    else:
        for i in range(0, len(reply), 4096):
            await message.answer(reply[i : i + 4096])
