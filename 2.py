@bot.on_message()
async def echo (bot, message):
if message.text.lower() == 'привет":
    await message.reply ('Привет)')
elif message.text.lower() == 'пока':
    await message.reply('Пока (')
else:
    await message. reply (f'Ты написал: {message.text}')

bot.run()