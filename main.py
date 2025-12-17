from environs import Env

from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import CallbackQuery, Message
from aiogram.exceptions import TelegramBadRequest

from keyboard.inline_buttons import GoodsCallbackFactory, reset_keyboard, set_inline_keyboard
from sources.ships import users as data
from lexicon.lexicon import LEXICON

env = Env()
env.read_env()

bot = Bot(token=env("BOT_TOKEN"))
dp = Dispatcher()


# Этот хэндлер будет срабатывать на команду /start
# и отправлять пользователю сообщение с клавиатурой
@dp.message(CommandStart())
async def process_start_command(message: Message):
    if message.from_user.id not in data:
        data[message.from_user.id] = {}
    data[message.from_user.id] = reset_keyboard(data, message.from_user.id)
    await message.answer(
        text=LEXICON["/start"],
        reply_markup=set_inline_keyboard(data, message.from_user.id)
    )

@dp.callback_query(GoodsCallbackFactory.filter())
async def Process_Shot(call : CallbackQuery, callback_data = GoodsCallbackFactory):
    field = data[call.from_user.id]["field"]
    ships = data[call.from_user.id]["ships"]
    answer = ''

    print(ships[callback_data.x][callback_data.y], field[callback_data.x][callback_data.y], type(ships[callback_data.x][callback_data.y]), type(field[callback_data.x][callback_data.y]))
    if(ships[callback_data.x][callback_data.y] == 1 and field[callback_data.x][callback_data.y] == 0):
        data[call.from_user.id]["field"][callback_data.x][callback_data.y] = 2
        answer = LEXICON['hit']
    elif(ships[callback_data.x][callback_data.y] == 0 and field[callback_data.x][callback_data.y] == 0):
        data[call.from_user.id]["field"][callback_data.x][callback_data.y] = 1
        answer = LEXICON['miss']
    else:
        answer = LEXICON['used']

    try:
        await call.message.edit_text(
            text=LEXICON["next_move"],
            reply_markup=set_inline_keyboard(data, call.from_user.id),
        )
    except TelegramBadRequest:
        pass

    await call.answer(text= answer)


if __name__ == "__main__":
    dp.run_polling(bot)