import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command

BOT_TOKEN = "9085349183:AAHQqjA_mVju74cPXJ_FL8UzWR3aN3RYcJ8"

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def start(message: types.Message):
    await message.answer("Привет! Бот работает. Отправь задачу — решу.")

@dp.message()
async def solve(message: types.Message):
    await message.answer("Я получил твою задачу: " + message.text[:50])

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
