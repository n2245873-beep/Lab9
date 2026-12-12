from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

router = Router()

@router.message(Command("rules"))
async def cmd_rules(message: Message):
    await message.answer(
        "📜 Правила гри «Мафія»:\n"
        "1. Гравці отримують ролі.\n"
        "2. У грі є мирні жителі та мафія.\n"
        "3. Учасники спілкуються й намагаються визначити ролі.\n"
        "4. Перемагає команда, яка виконає умову перемоги."
    )

@router.message(Command("roles"))
async def cmd_roles(message: Message):
    await message.answer(
        "🎭 Основні ролі:\n"
        "👤 Мирний житель — бере участь в обговоренні.\n"
        "🕵️ Детектив — має спеціальну роль у грі.\n"
        "🎭 Мафія — грає за команду мафії."
    )

@router.message(Command("help"))
async def cmd_help(message: Message):
    await message.answer(
        "Доступні команди:\n"
        "/start — запустити бота\n"
        "/rules — правила гри\n"
        "/roles — список ролей\n"
        "/help — допомога"
    )
