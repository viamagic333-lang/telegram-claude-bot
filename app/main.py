import asyncio
import logging
import sys

from app.bot import bot, dp
from app.config import settings

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)
log = logging.getLogger(__name__)


async def run_polling() -> None:
    """Локальный режим. Бот сам опрашивает Telegram через long polling.
    Не требует публичного URL — удобно для разработки."""
    log.info("Starting in POLLING mode")
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)
    await bot.session.close()


def run_webhook() -> None:
    """Продакшн режим. Telegram сам присылает обновления на твой URL.
    Нужно домен + HTTPS. Запускает FastAPI через uvicorn."""
    log.info("Starting in WEBHOOK mode")
    import uvicorn

    from app.webhook import app

    uvicorn.run(app, host="0.0.0.0", port=settings.webhook_port)


if __name__ == "__main__":
    mode = settings.mode if len(sys.argv) < 2 else sys.argv[1]

    if mode == "webhook":
        run_webhook()
    else:
        asyncio.run(run_polling())
