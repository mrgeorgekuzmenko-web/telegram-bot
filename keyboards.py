from pyrogram.types import KeyboardButton, ReplyKeyboardMarkup,InlineKeyboardButton, InlineKeyboardMarkup

from pyrogram import emoji

btn_info = KeyboardButton(f"{emoji.INFORMATION} Инфо")
btn_games = KeyboardButton(f"{emoji.VIDEO_GAME} Игры")
btn_profile = KeyboardButton(f"{emoji.PERSON} Профиль")

btn_rps = KeyboardButton(f"{emoji.PLAY_BUTTON} Камень ножницы бумага")
btn_quest = KeyboardButton(f"{emoji.CITYSCAPE_AT_DUSK} Квест")
btn_back = KeyboardButton(f"{emoji.BACK_ARROW} Назад")
kb_main = ReplyKeyboardMarkup(
    keyboard=[
        [btn_info, btn_games, btn_profile]
    ],
    resize_keyboard=True
)
kb_games = ReplyKeyboardMarkup(
    keyboard=[
        [btn_rps],
            [btn_quest, btn_back]
    ],
    resize_keyboard=True
)

btn_rock = KeyboardButton(f"{emoji.ROCK} Камень")
btn_scissors = KeyboardButton(f"{emoji.SCISSORS} Ножницы")
btn_paper = KeyboardButton(f"{emoji.NOTEBOOK} Бумага")

kb_rps = ReplyKeyboardMarkup(
    keyboard=[
        [btn_rock, btn_paper, btn_scissors],
        [btn_back]
    ],
    resize_keyboard=True
)







inline_kb_start_quest = InlineKeyboardMarkup([
     [InlineKeyboardButton ('Пройти квест',
                             callback_data='start_quest')]
     ])
inline_kb_choice_door= InlineKeyboardMarkup([
[InlineKeyboardButton(" Жолтая дверь", callback_data='yellou_door')],
[InlineKeyboardButton(" Красноя дверь", callback_data='red_door')]
    ])
inline_kb_yellou_door= InlineKeyboardMarkup([
[InlineKeyboardButton("Сражаться с монстром", callback_data='monster')],
[InlineKeyboardButton("Я Попытаться убежать", callback_data='run')]
    ])
inline_kb_red_door= InlineKeyboardMarkup([
[InlineKeyboardButton("Деньги", callback_data='money')],
[InlineKeyboardButton("Любовь", callback_data='love')],
[InlineKeyboardButton("знания", callback_data='knowledge')]
    ])

btn_image = KeyboardButton(f'{emoji.FRAMED_PICTURE} Сгенерировать изображение')


kb_main = ReplyKeyboardMarkup(
    keyboard=[
                [btn_info, btn_games, btn_profile],
                [btn_image]
            ],
    resize_keyboard=True
)