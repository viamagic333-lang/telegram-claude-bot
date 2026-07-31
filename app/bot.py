from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode

from app.config import settings
from app.handlers import chat, start
from app.middlewares.access import AccessControlMiddleware

# Bot — обёртка над Telegram Bot API. DefaultBotProperties задаёт
# значения по умолчанию для всех методов (здесь — HTML-разметка).
bot = Bot(
    token=settings.bot_token,
    default=DefaultBotProperties(parse_mode=ParseMode.HTML),
)

# Dispatcher — маршрутизатор обновлений от Telegram.
# Получает update → прогоняет через routers в порядке include_router.
dp = Dispatcher()
dp.include_router(start.router)
dp.include_router(chat.router)

# Access control — отбрасывает сообщения от пользователей,
# не входящих в ALLOWED_USER_IDS. Если переменная пуста — бот публичный.
dp.message.middleware(AccessControlMiddleware())
