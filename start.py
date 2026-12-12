from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message

router = Router()

@router.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer(
        "🕵️ Вітаю у клубі «Мафія»!\n\n"
        "Тут ти можеш дізнатися про ролі та правила гри.\n"
        "Команди: /rules, /roles, /help"
    )
