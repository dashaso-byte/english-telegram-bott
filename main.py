import asyncio
import os
from aiogram import Bot, Dispatcher
from aiogram.types import Message
from aiogram.filters import Command

BOT_TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def start(message: Message):
    await message.answer(
        "👋 Привет!\n\n"
        "Я твой персональный бот для английского 🇬🇧✨\n\n"
        "📚 Каждый день:\n"
        "• современная грамматика\n"
        "• примеры из фильмов и сериалов\n"
        "• живая лексика\n\n"
        "Напиши /lesson — и начнём первый урок 🔥"
    )

@dp.message(Command("lesson"))
async def lesson(message: Message):
    await message.answer(
