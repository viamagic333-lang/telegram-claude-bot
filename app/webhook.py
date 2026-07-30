from aiogram import Bot
from aiogram.types import Update

from app.bot import bot, dp
from app.config import settings

try:
    from fastapi import FastAPI
except ImportError as exc:  # pragma: no cover
    raise SystemExit(
        "FastAPI не установлен. Запустите: pip install fastapi uvicorn[standard]"
    ) from exc

app = FastAPI(title="Telegram Claude Bot", version="0.1.0")


@app.get("/")
async def root() -> dict:
    return {"status": "ok", "mode": "webhook"}


@app.post(f"/webhook/tg")
async def telegram_webhook(update: dict) -> dict:
    """Endpoint, на который Telegram присылает обновления.
    URL должен быть: https://<domain>/webhook/tg
    Токен в путь не кладём — для безопасности используем
    X-Telegram-Bot-Api-Secret-Token (настраивается в setWebhook)."""
    update_obj = Update.model_validate(update, context={"bot": bot})
    await dp.feed_update(bot, update_obj)
    return {"ok": True}


@app.on_event("startup")
async def on_startup() -> None:
    if not settings.webhook_url:
        raise SystemExit(
            "WEBHOOK_URL не задан. Укажите публичный HTTPS URL в .env"
        )
    await bot.set_webhook(
        url=f"{settings.webhook_url}/webhook/tg",
        drop_pending_updates=True,
    )


@app.on_event("shutdown")
async def on_shutdown() -> None:
    await bot.session.close()
