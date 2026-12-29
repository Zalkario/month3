import asyncio
from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart, Command
from aiogram import F
from aiogram.types import Message
from config import BOT_TOKEN




bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()  #обработчик входящих обновление


@dp.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer(
        f"Привет, {message.from_user.full_name}! я твой первый бот."
    )


@dp.message(Command("help"))
async def cmd_help(message: Message):
    await message.answer(
        f"/start - приветсвует\n"
         "/help - список команд\n"
         "/about - о боте"
    )


@dp.message(F.text.lower() == "группа")
async def say_hi(message: Message):
    await message.answer(
        "Твоя группа это 73-1B"
    )


@dp.message(Command("about"))
async def cmd_about(message: Message):
    await message.answer(
        "Я учебный бот Залкара. Меня написали на Python с помощью aiogram. "
        "Я умею здороваться, показывать команды и прощаться."
    )


@dp.message(F.text.lower() == "пока")
async def say_bye(message: Message):
    await message.answer(
        f"Пока, {message.from_user.full_name}! Приходи еще."
    )


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())  #для запуска 

