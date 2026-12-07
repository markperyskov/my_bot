import asyncio
import logging
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup

TOKEN = 'MY TOKEN'

logging.basicConfig(level=logging.INFO)

bot = Bot(token=TOKEN)
dp = Dispatcher()

class Form(StatesGroup):
    waiting_name = State()

@dp.message(Command("start"))
async def start(message: types.Message, state: FSMContext):
    await state.set_state(Form.waiting_name)
    await message.answer(
        f"Привет, {message.from_user.first_name}! \n\n"
        "Введите ваше имя:"
    )

@dp.message(Form.waiting_name)
async def get_name(message: types.Message, state: FSMContext):
    name = (message.text or "").strip()

    if not name:
        await message.answer("Пожалуйста, введите имя текстом")
        return
    
    if len(name) > 50:
        await message.answer("Слишком длинное имя, попробуй короче")
        return

    await state.clear()
    await message.answer(
    f"{name} - это самое красивое имя! \n\n"
    f"Приятно познакомиться, {name}!\n\n"
    "Хотите попробовать еще раз? Напишите /start"
        )
    
@dp.message()
async def fallback(message: types.Message):
    await message.answer("Напишите /start, чтобы начать")

async def main():
    print("Бот запущен. Остановить -Ctrl+C")
    await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Бот остановлен.")