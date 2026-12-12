from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

router = Router()

# Тимчасовий список учасників. Після перезапуску бота він очиститься.
players = []

@router.message(Command("join"))
async def join_game(message: Message):
    user = message.from_user
    if user.id in [player["id"] for player in players]:
        await message.answer("Ти вже записаний до гри.")
        return

    players.append({"id": user.id, "name": user.full_name})
    await message.answer(f"✅ {user.full_name} приєднався до гри!")

@router.message(Command("leave"))
async def leave_game(message: Message):
    global players
    players = [player for player in players if player["id"] != message.from_user.id]
    await message.answer("Тебе прибрано зі списку учасників.")

@router.message(Command("players"))
async def show_players(message: Message):
    if not players:
        await message.answer("Поки що гравців немає. Напиши /join, щоб приєднатися.")
        return

    names = "\n".join(
        f"{index}. {player['name']}"
        for index, player in enumerate(players, start=1)
    )
    await message.answer("👥 Список гравців:\n" + names)
