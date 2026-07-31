from aiogram import Router
from aiogram.filters import Command, CommandStart
from aiogram.types import Message

router = Router(name=__name__)


@router.message(CommandStart())
async def cmd_start(message: Message) -> None:
    user_id = message.from_user.id
    await message.answer(
        "Привет! Я бот на Claude Haiku 👋\n\n"
        "Просто напиши любой вопрос — отвечу через Anthropic API.\n"
        "Команды: /help, /clear (очистить историю диалога)\n\n"
        f"<i>Твой Telegram ID: <code>{user_id}</code>\n"
        "Впиши его в ALLOWED_USER_IDS, чтобы закрыть бот от посторонних.</i>"
    )


@router.message(Command("help"))
async def cmd_help(message: Message) -> None:
    await message.answer(
        "Напиши любое сообщение — я передам его в Claude и верну ответ.\n"
        "/clear — очистить историю диалога (забыть контекст)."
    )


@router.message(Command("clear"))
async def cmd_clear(message: Message) -> None:
    from app.handlers.chat import histories

    histories.pop(message.from_user.id, None)
    await message.answer("История диалога очищена 🧹")
