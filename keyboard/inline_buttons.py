import copy

from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.filters.callback_data import CallbackData

from sources.ships import ships, FIELD_SIZE
from lexicon.lexicon import LEXICON


class GoodsCallbackFactory(CallbackData, prefix="user_field"):
    x: int
    y: int

def reset_keyboard(users : dict[int, dict[str, list]], user_id : int) -> dict[str, list]:
    users[user_id]["ships"] = copy.deepcopy(ships)
    users[user_id]["field"] = [
        [0 for _ in range(FIELD_SIZE)] for _ in range(FIELD_SIZE)
    ]
    return users[user_id]

def set_inline_keyboard(users : dict[int, dict[str, list]], user_id : int) -> InlineKeyboardMarkup:
    array_buttons: list[list[InlineKeyboardButton]] = []

    for i in range(FIELD_SIZE):
        array_buttons.append([])
        for j in range(FIELD_SIZE):
            array_buttons[i].append(
                InlineKeyboardButton(
                    text=LEXICON[users[user_id]["field"][i][j]],
                    callback_data=GoodsCallbackFactory(x=i,y=j).pack()
                )
            )
    markup = InlineKeyboardMarkup(inline_keyboard= array_buttons)

    return markup