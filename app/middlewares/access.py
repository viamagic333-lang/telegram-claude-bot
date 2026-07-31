from typing import Any, Awaitable, Callable

from aiogram import BaseMiddleware
from aiogram.types import Message, TelegramObject

from app.config import allowed_user_set


class AccessControlMiddleware(BaseMiddleware):
    """Rejects messages from users not in ALLOWED_USER_IDS.

    If ALLOWED_USER_IDS is empty, the bot is open to everyone (public mode).
    Otherwise only the listed Telegram user IDs can use it; everyone else
    gets a single short reply and the update is swallowed.
    """

    async def __call__(
        self,
        handler: Callable[[TelegramObject, dict[str, Any]], Awaitable[Any]],
        event: TelegramObject,
        data: dict[str, Any],
    ) -> Any:
        if not isinstance(event, Message):
            return await handler(event, data)

        allow = allowed_user_set()
        if not allow:
            # Public mode — no restriction.
            return await handler(event, data)

        user = data.get("event_from_user") or event.from_user
        if user is None:
            return  # ignore anonymous channel posts

        if user.id in allow:
            return await handler(event, data)

        # One polite reply per user; do not log their messages or call Claude.
        # Avoid spamming: only answer text messages, skip commands already
        # answered by other handlers.
        if event.text and not event.text.startswith("/"):
            try:
                await event.answer(
                    "🔒 Бот в закрытом тестировании и пока недоступен.\n\n"
                    "Если хотите заказать похожего бота — напишите владельцу."
                )
            except Exception:
                pass
        return
