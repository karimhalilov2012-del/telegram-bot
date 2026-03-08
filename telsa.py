import telebot
from telebot import types

TOKEN = "8695564213:AAHLPLQjTFyOEYV4hgv-LF-Q5fQq41W5wlo"
ADMIN_ID = 6589369295
CARD = "2202206719647740"

bot = telebot.TeleBot(TOKEN)

donates = {
    "aqua": "Aqua — 30 рублей",
    "rybron": "Rybron — 79 рублей",
    "shark": "Shark — 110 рублей",
    "straj": "Straj — 180 рублей",
    "poseidon": "Poseidon — 250 рублей",
    "leviathan": "Leviathan — 500 рублей",

    "token1000": "1000 токенов — 100 рублей",
    "token5000": "5000 токенов — 500 рублей",
    "token10000": "10000 токенов — 1000 рублей"
}


def donate_menu(chat_id):

    markup = types.InlineKeyboardMarkup()

    markup.add(types.InlineKeyboardButton("🌊 Aqua — 30₽", callback_data="aqua"))
    markup.add(types.InlineKeyboardButton("🐟 Rybron — 79₽", callback_data="rybron"))
    markup.add(types.InlineKeyboardButton("🦈 Shark — 110₽", callback_data="shark"))
    markup.add(types.InlineKeyboardButton("⚔️ Straj — 180₽", callback_data="straj"))
    markup.add(types.InlineKeyboardButton("🔱 Poseidon — 250₽", callback_data="poseidon"))
    markup.add(types.InlineKeyboardButton("🐋 Leviathan — 500₽", callback_data="leviathan"))

    markup.add(types.InlineKeyboardButton("💎 1000 токенов — 100₽", callback_data="token1000"))
    markup.add(types.InlineKeyboardButton("💎 5000 токенов — 500₽", callback_data="token5000"))
    markup.add(types.InlineKeyboardButton("💎 10000 токенов — 1000₽", callback_data="token10000"))

    bot.send_message(
        chat_id,
        "💰 Список донатов\n\n"
        "Aqua — 30 рублей\n"
        "Rybron — 79 рублей\n"
        "Shark — 110 рублей\n"
        "Straj — 180 рублей\n"
        "Poseidon — 250 рублей\n"
        "Leviathan — 500 рублей\n\n"
        "💎 Токены:\n"
        "1000 токенов — 100 рублей\n"
        "5000 токенов — 500 рублей\n"
        "10000 токенов — 1000 рублей\n\n"
        "Выбери донат:",
        reply_markup=markup
    )


@bot.message_handler(commands=['start'])
def start(message):
    donate_menu(message.chat.id)


@bot.callback_query_handler(func=lambda call: call.data in donates)
def donate(call):

    donate_name = donates[call.data]

    bot.send_message(
        call.message.chat.id,
        f"💰 Донат: {donate_name}\n\n"
        f"Переведи деньги на карту:\n"
        f"{CARD}\n\n"
        f"После перевода отправь СКРИН оплаты в лс @SMERTNIK_Sol либо @F_litor не отвечаюь ждите!."
    )


@bot.message_handler(content_types=['photo'])
def screenshot(message):

    user = message.from_user

    bot.send_message(
        message.chat.id,
        "✅ Скрин отправлен на проверку!"
    )

    bot.send_photo(
        ADMIN_ID,
        message.photo[-1].file_id,
        caption=f"💰 Новый донат\n\n"
                f"👤 Пользователь: {user.first_name}\n"
                f"🆔 ID: {user.id}"
    )


print("Бот запущен")

bot.infinity_polling()