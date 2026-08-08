import os
import json
import random
import datetime
import base64
from pyrogram import Client, filters
from pyrogram.types import (
    ReplyKeyboardMarkup,
    KeyboardButton,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
    ForceReply
)
bot = Client(
    name="rocket_rts_bot"
)

USERS_FILE = "users.json"
os.makedirs("images", exist_ok=True)

btn_games = KeyboardButton("🎮 Играть")
btn_quest = KeyboardButton("🗺️ Квест")
btn_image = KeyboardButton("🖼️ Картинка")
btn_back = KeyboardButton("🔙 Назад")
btn_rps = KeyboardButton("▶️ Камень-Ножницы-Бумага")

btn_rock = KeyboardButton("🪨 Камень")
btn_paper = KeyboardButton("📄 Бумага")
btn_scissors = KeyboardButton("✂️ Ножницы")

kb_main = ReplyKeyboardMarkup(
    [[btn_games, btn_quest], [btn_image]], resize_keyboard=True
)

kb_games = ReplyKeyboardMarkup(
    [[btn_rps], [btn_back]], resize_keyboard=True
)

kb_rps = ReplyKeyboardMarkup(
    [[btn_rock, btn_paper, btn_scissors], [btn_back]], resize_keyboard=True
)

inline_kb_start_quest = InlineKeyboardMarkup([
    [InlineKeyboardButton("Начать приключение", callback_data="start_quest")]
])

inline_kb_choice_door = InlineKeyboardMarkup([
    [InlineKeyboardButton("🟡 Жёлтая дверь", callback_data="yellou_door")],
    [InlineKeyboardButton("🔴 Красная дверь", callback_data="red_door")]
])

inline_kb_yellou_door = InlineKeyboardMarkup([
    [InlineKeyboardButton("⚔️ Сразиться", callback_data="monster")],
    [InlineKeyboardButton("🏃 Убежать", callback_data="run")]
])

inline_kb_red_door = InlineKeyboardMarkup([
    [InlineKeyboardButton("💰 Деньги", callback_data="money")],
    [InlineKeyboardButton("❤️ Любовь", callback_data="love")],
    [InlineKeyboardButton("📚 Знания", callback_data="knowledge")]
])


def load_users():
    if not os.path.exists(USERS_FILE):
        with open(USERS_FILE, "w") as f:
            json.dump({}, f)
    with open(USERS_FILE, "r") as f:
        return json.load(f)


def save_users(users):
    with open(USERS_FILE, "w") as f:
        json.dump(users, f)


def ensure_user_exists(user_id):
    users = load_users()
    if user_id not in users:
        users[user_id] = 100
        save_users(users)
    return users



async def generate(query):
    return None



def button_filter(button):
    async def func(_, __, msg):
        return msg.text == button.text
    return filters.create(func, "ButtonFilter", button=button)



@bot.on_message(filters.command("start"))
async def start(bot, message):
    user_id = str(message.from_user.id)
    ensure_user_exists(user_id)
    await message.reply("Добро пожаловать!", reply_markup=kb_main)


@bot.on_message(filters.command("info") | button_filter(btn_back))
async def info(bot, message):
    commands_info = (
        "/start - Начать\n"
        "/info - Команды\n"
        "/time - Время\n"
        "/game - Играть\n"
        "/quest - Квест\n"
        "/image - Генерация изображения"
    )
    await message.reply(commands_info, reply_markup=kb_main)


@bot.on_message(filters.command("time"))
async def time(bot, message):
    await message.reply(f"Текущие дата и время: {datetime.datetime.now()}")


@bot.on_message(filters.command("games") | button_filter(btn_games))
async def games(bot, message):
    user_id = str(message.from_user.id)
    users = ensure_user_exists(user_id)

    if users[user_id] >= 10:
        await message.reply("Твой ход", reply_markup=kb_rps)
    else:
        await message.reply(
            f"Недостаточно средств. У тебя {users[user_id]}, нужно минимум 10.",
            reply_markup=kb_main
        )


@bot.on_message(filters.command("game") | button_filter(btn_rps))
async def game(bot, message):
    await message.reply("Выбери ход", reply_markup=kb_rps)


@bot.on_message(button_filter(btn_rock) | button_filter(btn_paper) | button_filter(btn_scissors))
async def choice_rps(bot, message):
    rock = btn_rock.text
    scissors = btn_scissors.text
    paper = btn_paper.text

    user_choice = message.text
    pc_choice = random.choice([rock, scissors, paper])
    user_id = str(message.from_user.id)

    users = ensure_user_exists(user_id)

    if user_choice == pc_choice:
        result = "Ничья"
    elif (
        (user_choice == rock and pc_choice == scissors) or
        (user_choice == scissors and pc_choice == paper) or
        (user_choice == paper and pc_choice == rock)
    ):
        users[user_id] += 10
        result = f"Ты выиграл! Бот выбрал {pc_choice}"
    else:
        users[user_id] -= 10
        result = f"Ты проиграл! Бот выбрал {pc_choice}"

    save_users(users)
    await message.reply(result, reply_markup=kb_games)


@bot.on_message(filters.command("quest") | button_filter(btn_quest))
async def kvest(bot, message):
    await message.reply(
        "Хочешь отправиться в приключение?",
        reply_markup=inline_kb_start_quest
    )


@bot.on_callback_query()
async def handle_query(bot, query):
    data = query.data

    if data == 'start_quest':
        await bot.answer_callback_query(query.id)
        await query.message.edit_text("Выберите дверь", reply_markup=inline_kb_choice_door)

    elif data == 'yellou_door':
        await query.message.reply("Ты встретил Монстра!", reply_markup=inline_kb_yellou_door)

    elif data == 'red_door':
        await query.message.reply("Ты попал в сокровищницу", reply_markup=inline_kb_red_door)

    elif data == 'monster':
        await bot.answer_callback_query(query.id, text="Монстр убил тебя", show_alert=True)

    elif data == 'run':
        await bot.answer_callback_query(query.id, text="Монстр догнал тебя", show_alert=True)

    elif data == 'money':
        await bot.answer_callback_query(query.id, text="Ты выиграл! 💰", show_alert=True)

    elif data == 'love':
        await bot.answer_callback_query(query.id, text="Любовь ничего не стоит 😢", show_alert=True)

    elif data == 'knowledge':
        await bot.answer_callback_query(query.id, text="Ты исчез с Знанием 📚✨", show_alert=True)


@bot.on_message(filters.command("image"))
async def image(bot, message):
    if len(message.text.split()) > 1:
        query = message.text.replace('/image', '').strip()
        await message.reply(f"Генерирую изображение по запросу: '{query}'")

        images = await generate(query)
        if images:
            image_data = base64.b64decode(images[0])
            img_path = f"images/image_{random.randint(1000, 9999)}.jpg"
            with open(img_path, 'wb') as f:
                f.write(image_data)

            await bot.send_photo(message.chat.id, img_path, reply_to_message_id=message.id)
        else:
            await message.reply("Ошибка генерации изображения.")
    else:
        await message.reply("Введите запрос, например: `/image горы`")


@bot.on_message(button_filter(btn_image))
async def image_command(bot, message):
    await message.reply("Введи запрос для генерации изображения", reply_markup=ForceReply())


@bot.on_message(filters.reply)
async def reply(bot, message):
    if message.reply_to_message and isinstance(message.reply_to_message.reply_markup, ForceReply):
        query = message.text
        await message.reply(f"Генерирую изображение по запросу: '{query}'")

        images = await generate(query)
        if images:
            image_data = base64.b64decode(images[0])
            img_path = f"images/image_{random.randint(1000, 9999)}.jpg"
            with open(img_path, 'wb') as f:
                f.write(image_data)

            await bot.send_photo(message.chat.id, img_path, reply_to_message_id=message.id)
        else:
            await message.reply("Ошибка генерации изображения.")


bot.run()
